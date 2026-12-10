# dq-checker

Package Python et interface en ligne de commande (`dq-check`) pour vérifier la qualité de données tabulaires (`pandas.DataFrame` et fichiers CSV).

## Installation

Cloner le dépôt, créer un environnement virtuel puis installer le package :

```bash
git clone <url-du-repo>
cd dq-checker
python -m venv .venv
source .venv/bin/activate  # Sous Windows : .venv\Scripts\activate
pip install -e ".[dev]"
