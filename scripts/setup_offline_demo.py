"""Seed local fictional FRAME articles and attach user-supplied JPEG covers.

Called only from demo.sh, against the dedicated localhost demonstration database.
No requests, image downloads, translation services or external APIs are used.
"""

from __future__ import annotations

import hashlib
import shutil
import sys
from html import escape
from pathlib import Path

from sqlalchemy import select

from app.core.config import get_settings
from app.core.security import hasher
from app.db.demo import seed_demo
from app.db.models import ArticleAsset, Category, NewsEvent, NewsTranslation, Source, SourceArticle, User, utcnow
from app.db.seed import seed
from app.db.session import SessionLocal
from app.routers.public import display_cover
from app.services.article_html import content_text
from app.services.editorial import set_publication
from app.services.moderation import readiness_errors
from scripts.offline_stories import STORIES

ROOT = Path(__file__).resolve().parents[1]

# Slug, category, format, event type, published by default.
EXTRA = (
    ("animation", "animation-studio", "animation", "announcement", True),
    ("dramas", "drama-poster", "series", "announcement", True),
    ("industry", "film-festival", "film", "announcement", True),
    ("anime", "anime-preview", "series", "trailer", False),
    ("movies", "film-interview", "film", "interview", False),
    ("series", "series-premiere", "series", "announcement", False),
)

COVERS = {slug: story["cover"] for slug, story in STORIES.items()}

STORY_VERSION = 2


def story_html(paragraphs):
    return "".join("<p>" + escape(paragraph) + "</p>" for paragraph in paragraphs)


def apply_story(event):
    """Upgrade old placeholders once, preserving moderator edits on later starts."""
    if (event.facts or {}).get("offline_story_version", 0) >= STORY_VERSION:
        return False
    story = STORIES[event.slug]
    en_title, en_summary, en_paragraphs = story["en"]
    event.canonical_title = en_title
    event.editorial_note = "САТИРА: вымышленный сюжет по мотивам изображения."
    article = event.articles[0]
    article.title = en_title
    article.excerpt = en_summary
    article.original_html = story_html(en_paragraphs)
    article.sanitized_html = article.original_html
    article.plain_text = content_text(article.original_html)
    for lang in ("en", "ru", "ky"):
        title, summary, paragraphs = story[lang]
        translation = next((t for t in event.translations if t.language == lang), None)
        if translation is None:
            raise RuntimeError(f"Missing {lang} translation for {event.slug}")
        translation.title = title
        translation.summary = summary
        translation.content_html = story_html(paragraphs)
        translation.body = content_text(translation.content_html)
        translation.status = "ready"
        translation.engine = "offline-satire"
        translation.manual_edit = True
    event.facts = {**(event.facts or {}), "offline_story_version": STORY_VERSION}
    return True


def add_extra(db, admin):
    added = 0
    for category_slug, slug, fmt, event_type, publish in EXTRA:
        canonical = f"https://example.com/frame-news-demo/extra-{slug}"
        if db.scalar(select(SourceArticle.id).where(SourceArticle.canonical_url == canonical)):
            continue
        category = db.scalar(select(Category).where(Category.slug == category_slug))
        if category is None:
            raise RuntimeError(f"Missing category: {category_slug}")
        source = db.scalar(select(Source).where(Source.key == "frame_demo"))
        story = STORIES["demo-extra-" + slug]
        en = story["en"]
        event = NewsEvent(
            slug="demo-extra-" + slug,
            canonical_title=en[0],
            event_type=event_type,
            formats=[fmt],
            status="READY_FOR_REVIEW",
            categories=[category],
            editorial_note="САТИРА: вымышленный сюжет по мотивам изображения.",
        )
        db.add(event)
        body = story_html(en[2])
        db.add(SourceArticle(
            event=event, source=source, guid="extra-" + slug, canonical_url=canonical,
            title=en[0], excerpt=en[1], language="en", original_html=body,
            sanitized_html=body, plain_text=content_text(body), scrape_status="ready", scraped_at=utcnow(),
            rights_snapshot={"publication_mode": "full", "allow_media": False, "allow_embeds": False, "excerpt_limit": 0},
        ))
        for language in ("en", "ru", "ky"):
            data = story[language]
            html = story_html(data[2])
            db.add(NewsTranslation(
                event=event, language=language, title=data[0], summary=data[1],
                content_html=html, body=content_text(html), status="ready",
                engine="offline-satire", manual_edit=True,
            ))
        db.flush()
        if publish:
            set_publication(db, event.id, True, admin.id)
        added += 1
    return added


def main(assets: Path, password_file: Path):
    settings = get_settings()
    if (
        settings.environment != "development"
        or not settings.offline_demo
        or "@127.0.0.1:55433/frame" not in settings.database_url
    ):
        raise SystemExit("Offline fixture setup requires the isolated localhost demo database")
    missing = [name for name in COVERS.values() if not (assets / name).is_file()]
    if missing:
        raise SystemExit(f"Missing local images in {assets}: {', '.join(missing)}")

    target = ROOT / "app/static/demo-covers"
    with SessionLocal() as db:
        seed(db)
        admin = db.scalar(select(User).where(User.username == "admin"))
        if not admin:
            password = password_file.read_text().strip()
            if len(password) < 12:
                raise SystemExit("Admin password is too short")
            admin = User(username="admin", password_hash=hasher.hash(password), role="admin")
            db.add(admin)
            db.flush()
        elif not admin.active or admin.role != "admin":
            raise SystemExit("The existing demo administrator is inactive or has another role")

        created = seed_demo(db, admin) + add_extra(db, admin)
        source = db.scalar(select(Source).where(Source.key == "frame_demo"))
        if not source or source.enabled or source.access_status != "local_fixture":
            raise SystemExit("Unexpected fixture source state")
        source.allow_media = True
        source.name = "FRAME · Отдел невероятных новостей"
        source.policy_note = "Полностью вымышленные сатирические новости; локальные изображения предоставлены для показа."
        events = {
            e.slug: e for e in db.scalars(select(NewsEvent).where(NewsEvent.slug.in_(COVERS)))
        }
        if set(events) != set(COVERS):
            raise SystemExit("Not all nine synthetic examples exist")
        target.mkdir(parents=True, exist_ok=True)
        upgraded = 0
        for slug, name in COVERS.items():
            event = events[slug]
            if len(event.articles) != 1 or event.articles[0].source_id != source.id:
                raise SystemExit(f"Unexpected article linked to {slug}")
            if apply_story(event):
                upgraded += 1
            original = assets / name
            contents = original.read_bytes()
            if not contents.startswith(b"\xff\xd8\xff"):
                raise SystemExit(f"Expected JPEG: {name}")
            digest = hashlib.sha256(contents).hexdigest()
            destination = target / f"{digest[:16]}.jpeg"
            if not destination.exists() or hashlib.sha256(destination.read_bytes()).hexdigest() != digest:
                shutil.copyfile(original, destination)
            url = f"/static/demo-covers/{destination.name}"
            article = event.articles[0]
            # Preserve user-selected illustrations if the editor changed them.
            if not event.image_url or event.image_url.startswith("/static/demo-covers/"):
                credit = "Мем или фан-арт из локальной подборки; описанное событие вымышлено."
                event.image_url, event.image_credit = url, credit
                article.featured_image = url
                article.rights_snapshot = {**article.rights_snapshot, "allow_media": True}
                if not any(asset.kind == "img" and asset.url == url and asset.permitted for asset in article.assets):
                    article.assets.append(ArticleAsset(position=0, kind="img", url=url, permitted=True, credit=credit))
        db.flush()
        for event in events.values():
            if readiness_errors(event):
                raise SystemExit(f"Fixture {event.slug} is not ready: {readiness_errors(event)}")
            if not display_cover(event):
                raise SystemExit(f"Cover missing in {event.slug}")
        db.commit()
        published = sum(e.status == "PUBLISHED" for e in events.values())
        print(f"[FRAME] Создано {created}, обновлено {upgraded} сатирических новостей; "
              f"всего {len(events)}, опубликовано {published}.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: setup_offline_demo.py <assets-folder> <admin-password-file>")
    main(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
