"""Checks an installed wagtail-cookie-consent package has everything it needs."""

import sys

from importlib.metadata import version
from importlib.resources import files


package = files("wagtail_cookie_consent")
if "/site-packages/" not in str(package):
    sys.exit(f"Not the installed package: {package}")

missing = [
    path
    for path in (
        "templates/wagtail_cookie_consent/cookie_consent.html",
        "templatetags/wagtail_cookie_consent.py",
        "static/wagtail_cookie_consent/js/cookie-consent.js",
        "static/wagtail_cookie_consent/vendor/cookieconsent.umd.js",
        "static/wagtail_cookie_consent/vendor/cookieconsent.css",
        "static/wagtail_cookie_consent/vendor/LICENSE",
        "migrations/0001_initial.py",
    )
    if not package.joinpath(path).is_file()
]
if missing:
    sys.exit(f"Missing from the package: {', '.join(missing)}")

# Django reads compiled message catalogs only, so each .po needs its .mo.
catalogs = [
    language.joinpath("LC_MESSAGES/django.po")
    for language in package.joinpath("locale").iterdir()
]
if not catalogs:
    sys.exit("No message catalogs in the package")
uncompiled = [str(po) for po in catalogs if not po.with_name("django.mo").is_file()]
if uncompiled:
    sys.exit(f"Not compiled: {', '.join(uncompiled)}")

print(f"wagtail-cookie-consent {version('wagtail-cookie-consent')}: package complete")
