"""
==========================================================
Arquivo: run.py

Ponto de entrada da API do Moderna ERP.
==========================================================
"""

from app import create_app


app = create_app()


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
    )