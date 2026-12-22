"""Запуск лабораторной из терминала в активном окружении Python."""
from pathlib import Path
import os
import nbformat
from nbclient import NotebookClient


def main():
    root = Path(__file__).resolve().parent
    os.chdir(root)
    path = root / "lab3.ipynb"
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=300, kernel_name="python3").execute()
    nbformat.validate(notebook)
    nbformat.write(notebook, path)
    print("Готово. Выводы сохранены в lab3.ipynb, таблицы — в results/.")


if __name__ == "__main__":
    main()
