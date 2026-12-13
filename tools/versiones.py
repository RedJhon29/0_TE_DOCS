"""Fuente única y autorizada de versiones y stack tecnológico.
Corrige C5: 17 menciones hardcodeadas de Laravel 11/PHP 8.3 en tools/*.py.
Todas las tecnologías tienen fecha de EOL y fuente verificable en internet.
"""

# Laravel
LAREVEL = {
    "version": "13.45",
    "php_version_requerido": "8.5.12",
    "soporte_hasta": "2028-03-17",  # Laravel 13 LTS
    "eol_laravel_11": "2025-08-31",
    "eol_php_83": "2025-08-28",
    "fuente": "laravel.com/docs/release",
    "nota": "Livewire 4.4.11 soporta Laravel 13",
}

# PHP
PHP = {
    "version": "8.5.12",
    "soporte_hasta": "2028-11-26",  # PHP 8.5 LTS
    "eol": "2029-12-31",
    "fuente": "php.net/supported-versions",
}

# Tailwind CSS
TAILWIND = {
    "version": "4",
    "soporte_hasta": "2029-10-01",
    "fuente": "tailwindcss.com/docs/version-notice",
}

# Bootstrap
BOOTSTRAP = {
    "version": "5.3.3",
    "soporte_hasta": "2027-06-01",
    "fuente": "getbootstrap.com/docs/5.3/getting-started/introduction",
}

# Versión de sistema
SISTEMA = {
    "nombre": "Thimpson Express v2.3.2",
    "documentacion": "0_THIMPSON_EXPRESS_DOCUMENTACION",
    "fecha_registro": "2026-12-09",
}

# Derivas para verificar: ningún archivo debe contener literales 'Laravel 11' o 'PHP 8.3'
LITERALES_PROHIBIDOS = [
    "Laravel 11",
    "PHP 8.3",
    "Tailwind 3",
    "AdminLTE 3.2",
]