"""Создать локальный .env, сохранив существующий файл без изменений."""

from pathlib import Path
from secrets import token_hex


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    template = (root / ".env.example").read_text(encoding="utf-8")
    empty_keys = {"POSTGRES_PASSWORD=", "JWT_SECRET=", "API_PASSWORD="}
    lines = [
        line + token_hex(32) if line in empty_keys else line
        for line in template.splitlines()
    ]
    path = root / ".env"
    try:
        path.touch(mode=0o600, exist_ok=False)
    except FileExistsError:
        print("Файл .env уже существует. Оставляем его без изменений.")
        return
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
