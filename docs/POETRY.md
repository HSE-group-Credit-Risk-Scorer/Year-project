## Настройка окружения

1. Установите зависимости (виртуальное окружение создастся в локальной папке `.venv`):
   ```bash
   poetry config virtualenvs.in-project true --local
   poetry install
   ```

2. Активируйте виртуальное окружение в терминале:
   * **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```
   * **Windows (PowerShell):**
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   *(Альтернативно можно запускать команды без активации через префикс `poetry run <команда>`).*

3. Подключите окружение к Jupyter-ноутбукам:
   * **В VS Code / Cursor:**
     1. Если папка `.venv` только что создалась, перезагрузите окно редактора (`Cmd + Shift + P` → `Developer: Reload Window`), чтобы он увидел новое окружение.
     2. В правом верхнем углу ноутбука нажмите на текущее ядро → **Select Another Kernel...** → **Python Environments...** → выберите **`.venv`** из папки проекта.
   * **В браузере (Jupyter Lab / Notebook):**
     Зарегистрируйте ядро один раз и запустите Jupyter:
     ```bash
     python -m ipykernel install --user --name=gp-venv --display-name="Python (GP)"
     jupyter lab
     ```
     После открытия ноутбука выберите ядро **Python (GP)** в меню **Kernel → Change Kernel**.
