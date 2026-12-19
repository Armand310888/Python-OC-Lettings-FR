"""Configure Sphinx and initialize Django to document the application views."""

# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
from pathlib import Path

import django

# Add the project root to Python's module search path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

# Configure Django for documentation generation
os.environ['DJANGO_SETTINGS_MODULE'] = 'oc_lettings_site.settings'
os.environ['PYTHON_DOTENV_DISABLED'] = '1'
os.environ['SECRET_KEY'] = 'docs-secret-key'
os.environ['SENTRY_DSN'] = ''

# Initialize Django before importing application modules
django.setup()

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Orange County Lettings'
copyright = '2026, Armand de la Porte des Vaux'
author = 'Armand de la Porte des Vaux'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    # Generate documentation from Python docstrings
    'sphinx.ext.autodoc',

    # Support Google-style and NumPy-style docstrings
    'sphinx.ext.napoleon',
]

templates_path = ['_templates']
exclude_patterns = []

language = 'fr'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

# Use the Read the Docs theme with sidebar navigation
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
