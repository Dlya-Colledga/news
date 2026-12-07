#!/usr/bin/env bash
# Run FRAME's regular (RSS-enabled) stack with Docker Compose.
set -Eeuo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

usage() {
    cat <<'HELP'
FRAME — обычный запуск через Docker Compose

  ./start.sh            Собрать и запустить PostgreSQL, сайт и RSS-воркер
  ./start.sh stop       Остановить сервисы, сохранив базу и Docker volumes
  ./start.sh status     Показать состояние контейнеров
  ./start.sh logs       Смотреть логи сервисов (Ctrl+C — выйти)
  ./start.sh password   Показать пароль созданного администратора
  ./start.sh help       Показать справку

Для включения реального сбора настройте и разрешите RSS-источники в редакции.
HELP
}

command_name="${1:-up}"
if (( $# > 1 )); then
    usage >&2
    exit 2
fi
case "$command_name" in
    help|-h|--help) usage; exit 0 ;;
    up|start|stop|status|logs|password) ;;
    *) printf '[FRAME] Неизвестная команда: %s\n' "$command_name" >&2; usage >&2; exit 2 ;;
esac

command -v docker >/dev/null 2>&1 || { echo '[FRAME] Docker не установлен' >&2; exit 1; }
docker compose version >/dev/null 2>&1 || { echo '[FRAME] Docker Compose недоступен' >&2; exit 1; }
[[ -f .env.local ]] || {
    echo '[FRAME] Создайте .env.local на основе .env.example и настройте окружение.' >&2
    exit 1
}

# Read specific values without executing the contents of .env.local.
# Compose itself parses the complete env file and expands its variables.
env_value() {
    local key="$1" line value=""
    while IFS= read -r line || [[ -n "$line" ]]; do
        if [[ "$line" == "$key="* ]]; then
            value="${line#*=}"
        fi
    done < .env.local
    if [[ ${#value} -ge 2 ]]; then
        if [[ "$value" == \"*\" || "$value" == \'*\' ]]; then
            value="${value:1:${#value}-2}"
        fi
    fi
    printf '%s' "$value"
}

# A separate localhost port avoids the existing PostgreSQL on 5432.
# All Compose services continue connecting to db:5432 internally.
if [[ -z "${POSTGRES_PORT:-}" && -z "$(env_value POSTGRES_PORT)" ]]; then
    export POSTGRES_PORT=55434
fi
web_port="${WEB_PORT:-$(env_value WEB_PORT)}"
web_port="${web_port:-8000}"
base_url="${BASE_URL:-$(env_value BASE_URL)}"
base_url="${base_url:-http://127.0.0.1:${web_port}}"

compose() { docker compose --env-file .env.local "$@"; }

case "$command_name" in
    up|start)
        docker info >/dev/null 2>&1 || { echo '[FRAME] Docker Engine не запущен' >&2; exit 1; }
        if [[ "${ENVIRONMENT:-$(env_value ENVIRONMENT)}" == production ]]; then
            [[ "$base_url" == https://* ]] || { echo '[FRAME] Для production нужен HTTPS BASE_URL' >&2; exit 1; }
            [[ "${COOKIE_SECURE:-$(env_value COOKIE_SECURE)}" == true ]] || { echo '[FRAME] Для production требуется COOKIE_SECURE=true' >&2; exit 1; }
            db_password="${POSTGRES_PASSWORD:-$(env_value POSTGRES_PASSWORD)}"
            [[ ${#db_password} -ge 16 ]] || { echo '[FRAME] Для production задайте POSTGRES_PASSWORD длиной не менее 16 символов' >&2; exit 1; }
        fi
        echo '[FRAME] Сборка и запуск сервисов через Docker Compose...'
        compose up --build -d
        compose ps
        printf '\n[FRAME] Сайт: %s\n' "$base_url"
        echo '[FRAME] Редакция: /admin/'
        echo '[FRAME] Проверка: ./start.sh status'
        echo '[FRAME] Логи: ./start.sh logs'
        echo '[FRAME] Остановка: ./start.sh stop'
        ;;
    stop)
        compose stop
        echo '[FRAME] Сервисы остановлены. Docker volumes сохранены.'
        ;;
    status)
        compose ps -a
        ;;
    logs)
        compose logs -f --tail 100
        ;;
    password)
        compose exec -T web cat /run/frame/admin-password
        ;;
esac
