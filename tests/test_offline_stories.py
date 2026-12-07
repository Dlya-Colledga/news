"""Satirical offline news must have distinct, readable, translated articles."""

from sqlalchemy import select

from app.db.demo import seed_demo
from app.db.models import NewsEvent
from app.db.seed import seed
from app.services.article_html import content_text, validate_html
from app.services.moderation import readiness_errors
from scripts.offline_stories import STORIES
from scripts.setup_offline_demo import COVERS, add_extra, apply_story, story_html


def test_offline_headlines_match_nine_distinct_illustrations():
    assert len(STORIES) == 9
    assert set(STORIES) == set(COVERS)
    assert len(set(COVERS.values())) == 9
    for slug, story in STORIES.items():
        assert story["cover"] == COVERS[slug]
        for language in ("ru", "en", "ky"):
            title, summary, paragraphs = story[language]
            assert title.strip() and len(title) > 30
            assert len(summary) > 50
            assert "демо" not in title.casefold()
            assert "demo" not in title.casefold()
            assert len(paragraphs) == 3
            assert all(len(paragraph) >= 75 for paragraph in paragraphs)
            html = story_html(paragraphs)
            assert validate_html(html)
            assert content_text(html)


def test_old_fixtures_upgrade_once_and_preserve_future_editor_changes(db, admin):
    assert seed_demo(db, admin) == 3
    event = db.scalar(select(NewsEvent).where(NewsEvent.slug == "demo-film-trailer"))
    assert event is not None
    old_status = event.status
    assert apply_story(event) is True
    assert event.status == old_status
    assert event.canonical_title == STORIES[event.slug]["en"][0]
    assert len(event.translations) == 3
    assert not readiness_errors(event)
    russian = next(t for t in event.translations if t.language == "ru")
    assert russian.title == STORIES[event.slug]["ru"][0]
    assert russian.content_html.count("<p>") == 3
    assert russian.body == content_text(russian.content_html)
    russian.title = "Заголовок, исправленный редактором"
    assert apply_story(event) is False
    assert russian.title == "Заголовок, исправленный редактором"


def test_fresh_offline_database_seeds_six_extra_stories_without_placeholders(db, admin):
    seed(db)
    seed_demo(db, admin)
    assert add_extra(db, admin) == 6
    assert add_extra(db, admin) == 0
    events = db.scalars(select(NewsEvent).where(NewsEvent.slug.in_(STORIES))).all()
    assert len(events) == 9
    for event in events:
        apply_story(event)
        assert not readiness_errors(event)
        assert all(not t.title.casefold().startswith(("demo:", "демо:")) for t in event.translations)
