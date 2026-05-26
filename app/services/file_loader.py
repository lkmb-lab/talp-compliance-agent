"""
Serviço: File Loader
"""

import csv
from pathlib import Path


class FileLoader:
    """Carregar arquivos de dados."""

    @staticmethod
    def load_csv(file_path: str) -> list:
        """Carregar arquivo CSV."""
        data = []
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                data = list(reader)
        except Exception as e:
            print(f"Erro ao carregar CSV: {e}")
        return data

    @staticmethod
    def load_json(file_path: str) -> dict:
        """Carregar arquivo JSON."""
        import json

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Erro ao carregar JSON: {e}")
            return {}
