import os
import sys

# --- AJOUT CRUCIAL (Début du fichier) ---
# Indique à Sphinx où trouver ton code source (remonte de 3 niveaux vers src/)
sys.path.insert(0, os.path.abspath('../../src'))

# --- INFORMATIONS PROJET ---
project = 'Smart Fuzzer IoT'
copyright = '2025, Lyam RYLEWSKI'
author = 'Lyam RYLEWSKI'
release = '1.0'

# --- EXTENSIONS (Vérifie que cette liste est complète) ---
extensions = [
    'sphinx.ext.autodoc',      # Indispensable pour automodule
    'sphinx.ext.viewcode',     # Ajoute le lien "Source"
    'sphinx.ext.napoleon'      # Supporte les docstrings Google/NumPy
]

# --- THÈME ---
html_theme = 'sphinx_rtd_theme'

# --- LANGUE ---
language = 'fr'

templates_path = ['_templates']
exclude_patterns = []
language = 'fr'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_static_path = ['_static']
