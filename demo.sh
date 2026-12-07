#!/usr/bin/env bash
# Offline classroom demonstration: local PostgreSQL, local images, no RSS worker.
set -Eeuo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
umask 077

DB_CONTAINER=frame-news-offline-pg
DB_VOLUME=frame_news_offline_pgdata
DB_PORT=55433
WEB_PORT="${FRAME_DEMO_PORT:-8000}"
STATE_DIR="$PWD/.offline-demo"
DB_STARTED=0
WEB_PID=""
RESET=0
YES=0

usage() {
    cat <<'HELP'
FRAME — автономная демонстрация

  ./demo.sh              Продолжить демонстрацию с сохранёнными изменениями
  ./demo.sh --reset      Сбросить ТОЛЬКО демонстрационную БД и запустить заново
  ./demo.sh --reset --yes  То же, без интерактивного подтверждения
  ./demo.sh --help       Эта справка

Перед сбросом завершите работающую демонстрацию через Ctrl+C.
После сброса вернутся исходные 9 сатирических новостей и очередь модерации;
пароль администратора и фотографии останутся прежними.
HELP
}

while (( $# )); do
    case "$1" in
        --reset) RESET=1 ;;
        --yes) YES=1 ;;
        -h|--help) usage; exit 0 ;;
        *) printf '[FRAME] Неизвестный аргумент: %s\n' "$1" >&2; usage >&2; exit 2 ;;
    esac
    shift
done
if (( YES && ! RESET )); then
    printf '[FRAME] --yes используется только вместе с --reset\n' >&2
    exit 2
fi

fail() { printf '[FRAME] Ошибка: %s\n' "$*" >&2; exit 1; }

cleanup() {
    trap - EXIT INT TERM
    local stopped=0
    if [[ -n "$WEB_PID" ]]; then
        kill "$WEB_PID" 2>/dev/null || true
        wait "$WEB_PID" 2>/dev/null || true
        stopped=1
    fi
    if [[ "$DB_STARTED" == 1 ]]; then
        docker stop --time 10 "$DB_CONTAINER" >/dev/null 2>&1 || true
        stopped=1
    fi
    if (( stopped )); then
        printf '\n[FRAME] Демонстрация остановлена. Данные сохранены.\n'
    fi
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

[[ "$WEB_PORT" =~ ^[0-9]+$ ]] && (( WEB_PORT > 0 && WEB_PORT < 65536 )) || fail 'Неверный FRAME_DEMO_PORT'
command -v docker >/dev/null || fail 'Docker не найден'
docker info --format '{{.ServerVersion}}' >/dev/null 2>&1 || fail 'Docker Engine не запущен'
docker image inspect postgres:17-alpine >/dev/null 2>&1 || fail 'Локальный postgres:17-alpine отсутствует; демонстрация ничего не скачивает'

if [[ -d "$PWD/assets" ]]; then
    ASSETS_DIR="$PWD/assets"
elif [[ -d "$PWD/../news_def/assets" ]]; then
    ASSETS_DIR="$PWD/../news_def/assets"
else
    fail 'Не найдены изображения: добавьте assets/ или сохраните ../news_def/assets/'
fi

mkdir -p "$STATE_DIR"
chmod 700 "$STATE_DIR"
command -v flock >/dev/null || fail 'Нужна утилита flock (пакет util-linux)'
exec 9> "$STATE_DIR/run.lock"
flock -n 9 || fail 'Другая демонстрация FRAME уже работает. Сначала остановите её через Ctrl+C.'

if (( RESET )); then
    if docker container inspect "$DB_CONTAINER" >/dev/null 2>&1; then
        label="$(docker inspect -f '{{index .Config.Labels "frame.offline-demo"}}' "$DB_CONTAINER")"
        [[ "$label" == 'news' ]] || fail "Контейнер $DB_CONTAINER принадлежит другому проекту"
        data_volume="$(docker inspect -f '{{range .Mounts}}{{if eq .Destination "/var/lib/postgresql/data"}}{{.Name}}{{end}}{{end}}' "$DB_CONTAINER")"
        [[ "$data_volume" == "$DB_VOLUME" ]] || fail "Контейнер $DB_CONTAINER использует неожиданный том $data_volume"
        state="$(docker inspect -f '{{.State.Running}}' "$DB_CONTAINER")"
        [[ "$state" != true ]] || fail "Сначала завершите работающую демонстрацию (Ctrl+C), чтобы остановить $DB_CONTAINER"
    fi
    printf '[FRAME] Будет очищена только база %s (порт %s).\n' "$DB_CONTAINER" "$DB_PORT"
    printf '[FRAME] Исчезнут публикации, правки, очереди, дополнительные пользователи и журнал этой демо-БД.\n'
    if (( ! YES )); then
        [[ -t 0 ]] || fail 'Для автоматического сброса используйте ./demo.sh --reset --yes'
        read -r -p 'Для подтверждения напишите СБРОС: ' answer
        [[ "$answer" == 'СБРОС' ]] || fail 'Сброс отменён'
    fi
fi

make_secret() {
    local path="$1"
    if [[ ! -s "$path" ]]; then
        command -v python3 >/dev/null || fail 'Для генерации локальных секретов нужен python3'
        python3 -c 'import secrets; print(secrets.token_hex(32))' > "$path"
    fi
    chmod 600 "$path"
}
make_secret "$STATE_DIR/db-password"
make_secret "$STATE_DIR/secret-key"
make_secret "$STATE_DIR/admin-password"
DB_PASSWORD="$(<"$STATE_DIR/db-password")"
export SECRET_KEY="$(<"$STATE_DIR/secret-key")"
export DATABASE_URL="postgresql+psycopg://frame:${DB_PASSWORD}@127.0.0.1:${DB_PORT}/frame"
export BASE_URL="http://127.0.0.1:${WEB_PORT}"
export ENVIRONMENT=development
export COOKIE_SECURE=false
export FRAME_OFFLINE_DEMO=true
export TMDB_API_KEY=
export SEMANTIC_ENABLED=false
export UV_OFFLINE=1
export PIP_NO_INDEX=1
# A further precaution for libraries that respect proxy variables.
export HTTP_PROXY=http://127.0.0.1:1
export HTTPS_PROXY=http://127.0.0.1:1
export ALL_PROXY=http://127.0.0.1:1
export NO_PROXY=127.0.0.1,localhost
export PYTHONPATH="$PWD"

has_dependencies() {
    [[ -x "$1" ]] && "$1" -c 'import fastapi, sqlalchemy, psycopg, uvicorn, alembic, argon2, nh3' >/dev/null 2>&1
}

if has_dependencies "$PWD/.venv/bin/python"; then
    PYTHON="$PWD/.venv/bin/python"
elif has_dependencies "$PWD/../news_def/workspace/news/.venv/bin/python"; then
    PYTHON="$PWD/../news_def/workspace/news/.venv/bin/python"
else
    command -v uv >/dev/null || fail 'Нужен uv или заранее установленное окружение .venv'
    echo '[FRAME] Проверка локального кэша Python-пакетов...'
    uv sync --offline --frozen --no-dev --no-progress || fail 'В кэше отсутствуют зависимости. Установите их заранее при доступном Интернете.'
    PYTHON="$PWD/.venv/bin/python"
    has_dependencies "$PYTHON" || fail 'Не все необходимые зависимости установлены'
fi

if docker container inspect "$DB_CONTAINER" >/dev/null 2>&1; then
    label="$(docker inspect -f '{{index .Config.Labels "frame.offline-demo"}}' "$DB_CONTAINER")"
    [[ "$label" == 'news' ]] || fail "Контейнер $DB_CONTAINER существует, но принадлежит другому проекту"
    if [[ "$(docker inspect -f '{{.State.Running}}' "$DB_CONTAINER")" != true ]]; then
        docker start "$DB_CONTAINER" >/dev/null
        DB_STARTED=1
    fi
else
    echo '[FRAME] Создание отдельной локальной базы...'
    docker run --pull never -d --name "$DB_CONTAINER" \
        --label frame.offline-demo=news \
        -e POSTGRES_USER=frame -e POSTGRES_DB=frame -e "POSTGRES_PASSWORD=$DB_PASSWORD" \
        -p "127.0.0.1:${DB_PORT}:5432" \
        -v "${DB_VOLUME}:/var/lib/postgresql/data" \
        postgres:17-alpine >/dev/null
    DB_STARTED=1
fi

ready=0
for (( attempt=1; attempt<=40; attempt++ )); do
    if docker exec "$DB_CONTAINER" pg_isready -U frame -d frame >/dev/null 2>&1; then
        ready=1
        break
    fi
    sleep 0.5
done
[[ "$ready" == 1 ]] || fail 'PostgreSQL не готов. Смотрите docker logs frame-news-offline-pg'

if (( RESET )); then
    echo '[FRAME] Очистка только схемы public отдельной демо-БД...'
    docker exec "$DB_CONTAINER" psql -X -q -v ON_ERROR_STOP=1 -U frame -d frame \
        -c 'DROP SCHEMA IF EXISTS public CASCADE; CREATE SCHEMA public;' >/dev/null
    python3 -c 'import secrets; print(secrets.token_hex(32))' > "$STATE_DIR/secret-key"
    chmod 600 "$STATE_DIR/secret-key"
    export SECRET_KEY="$(<"$STATE_DIR/secret-key")"
    echo '[FRAME] База очищена, предыдущие сеансы входа недействительны.'
fi

echo '[FRAME] Миграции и локальные материалы...'
"$PYTHON" -m alembic upgrade head
"$PYTHON" scripts/setup_offline_demo.py "$ASSETS_DIR" "$STATE_DIR/admin-password"

echo '[FRAME] Запуск веб-сервера без RSS-воркера...'
"$PYTHON" -m uvicorn app.main:app --host 127.0.0.1 --port "$WEB_PORT" &
WEB_PID=$!
ready=0
for (( attempt=1; attempt<=30; attempt++ )); do
    if curl --fail --silent --noproxy '*' "http://127.0.0.1:${WEB_PORT}/healthz" >/dev/null 2>&1; then
        ready=1
        break
    fi
    kill -0 "$WEB_PID" 2>/dev/null || fail 'Веб-сервер неожиданно завершился'
    sleep 0.5
done
[[ "$ready" == 1 ]] || fail 'Веб-сервер не ответил на /healthz'

printf '\n[FRAME] Сайт:      http://127.0.0.1:%s/ru/\n' "$WEB_PORT"
printf '[FRAME] Редакция:  http://127.0.0.1:%s/admin/\n' "$WEB_PORT"
printf '[FRAME] Логин:     admin\n'
printf '[FRAME] Пароль:    %s/admin-password (cat для просмотра)\n' "$STATE_DIR"
printf '[FRAME] Фото:      %s\n' "$ASSETS_DIR"
echo '[FRAME] Ctrl+C — завершить; PostgreSQL и новости сохраняются.'
wait "$WEB_PID"
