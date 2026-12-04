"""مولّد تلقائياً — مكتبة django_tenants لـ APL.

مكتبة django_tenants للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_tenants، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_TENANTS_FUNCS = {
    "دجانجو_تينانتس_تيمبلات_لوديرس_مخزّن_لودير": "django_tenants.template.loaders.cached.Loader",
    "دجانجو_تينانتس_تيمبلات_لوديرس_مخزّن_لودير_ذاكرة_مؤقتة_مفتاح": "django_tenants.template.loaders.cached.Loader.cache_key",
    "دجانجو_تينانتس_ذاكرة_مؤقتة_اعكس_مفتاح": "django_tenants.cache.reverse_key",
    "دجانجو_تينانتس_ذاكرة_مؤقتة_ماك_مفتاح": "django_tenants.cache.make_key",
    "دجانجو_تينانتس_سجل_تينانت_كونتيكست_صفّي": "django_tenants.log.TenantContextFilter",
    "دجانجو_تينانتس_سجل_تينانت_كونتيكست_صفّي_صفّي": "django_tenants.log.TenantContextFilter.filter",
    "دجانجو_تينانتس_ميبي_بلوجين_بلوجين": "django_tenants.mypy_plugin.plugin",
    "دجانجو_تينانتس_ميبي_بلوجين_دجانجو_تينانتس_بلوجين": "django_tenants.mypy_plugin.DjangoTenantsPlugin",
    "دجانجو_تينانتس_ميبي_بلوجين_دجانجو_تينانتس_بلوجين_جلب_أساس_كلاس_هوك": "django_tenants.mypy_plugin.DjangoTenantsPlugin.get_base_class_hook",
}

DJANGO_TENANTS_CONSTS = {
    "دجانجو_تينانتس_ميبي_بلوجين_تينانت_MIXIN_فولنام": "django_tenants.mypy_plugin.TENANT_MIXIN_FULLNAME",
    "دجانجو_تينانتس_ميبي_بلوجين_هتبريكويست_فولنام": "django_tenants.mypy_plugin.HTTPREQUEST_FULLNAME",
}

IMPORT_MODULES = ['django_tenants', 'django_tenants.cache', 'django_tenants.log', 'django_tenants.mypy_plugin', 'django_tenants.template.loaders.cached']
IMPORT_CHECK = r"(?<![\w.])(?:django_tenants)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_TENANTS_HELP = [
    "# django_tenants - مكتبة django_tenants للغة APL",
]

_DJANGO_TENANTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_tenants_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_TENANTS_CONSTS:
        return DJANGO_TENANTS_CONSTS[word]
    if word in DJANGO_TENANTS_FUNCS:
        return DJANGO_TENANTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_TENANTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_TENANTS_TOKEN.sub(_django_tenants_replace, text)
