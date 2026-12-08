"""مولّد تلقائياً — مكتبة jsondbin لـ APL.

مكتبة jsondbin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsondbin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONDBIN_FUNCS = {
    "جسوندبين_إعداد_هيدير_مفتاح": "jsondbin.config.HeaderKey",
    "جسوندبين_إعداد_ينف_فار": "jsondbin.config.EnvVar",
    "جسوندبين_لوجيك_أساس_أساس_كلينت": "jsondbin.logic.base.BaseClient",
    "جسوندبين_لوجيك_أساس_أساس_كلينت_ريكويست": "jsondbin.logic.base.BaseClient.request",
    "جسوندبين_لوجيك_جسون_D_بين": "jsondbin.logic.JsonDBin",
    "جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت": "jsondbin.logic.document.DocumentClient",
    "جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_إنشاء": "jsondbin.logic.document.DocumentClient.create",
    "جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_احذف": "jsondbin.logic.document.DocumentClient.delete",
    "جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_جلب": "jsondbin.logic.document.DocumentClient.get",
    "جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_حدّث": "jsondbin.logic.document.DocumentClient.update",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت": "jsondbin.logic.collection.CollectionClient",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_أضف_ستشيما": "jsondbin.logic.collection.CollectionClient.add_schema",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_إنشاء": "jsondbin.logic.collection.CollectionClient.create",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_إنشاء_دوكومينت": "jsondbin.logic.collection.CollectionClient.create_document",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_احذف_دوكومينت": "jsondbin.logic.collection.CollectionClient.delete_document",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_احذف_ستشيما": "jsondbin.logic.collection.CollectionClient.remove_schema",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_باجيس": "jsondbin.logic.collection.CollectionClient.get_pages",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_دوكومينت": "jsondbin.logic.collection.CollectionClient.get_document",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_دوكومينتس": "jsondbin.logic.collection.CollectionClient.get_documents",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_كل": "jsondbin.logic.collection.CollectionClient.get_all",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_كل_دوكومينتس": "jsondbin.logic.collection.CollectionClient.get_all_documents",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_كوليكتيون_يد": "jsondbin.logic.collection.CollectionClient.get_collection_id",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_حدّث_دوكومينت": "jsondbin.logic.collection.CollectionClient.update_document",
    "جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_رينام": "jsondbin.logic.collection.CollectionClient.rename",
    "جسوندبين_موديلس_خطأ_خطأ": "jsondbin.models.error.Error",
    "جسوندبين_موديلس_دوكومينت_دوكومينت": "jsondbin.models.document.Document",
    "جسوندبين_موديلس_دوكومينت_دوكومينت_إلى_قاموس": "jsondbin.models.document.Document.to_dict",
    "جسوندبين_موديلس_دوكومينت_دوكومينت_من_قائمة": "jsondbin.models.document.DocumentOfList",
    "جسوندبين_موديلس_كوليكتيون_كوليكتيون": "jsondbin.models.collection.Collection",
    "جسوندبين_موديلس_كوليكتيون_كوليكتيون_إلى_قاموس": "jsondbin.models.collection.Collection.to_dict",
    "جسوندبين_موديلس_كوليكتيون_كوليكتيون_ستشيما": "jsondbin.models.collection.CollectionSchema",
    "جسوندبين_موديلس_كوليكتيون_كوليكتيون_فروم_كريتيد": "jsondbin.models.collection.Collection.from_created",
    "جسوندبين_موديلس_كوليكتيون_كوليكتيون_كريتيد": "jsondbin.models.collection.CollectionCreated",
}

JSONDBIN_CONSTS = {
    "جسوندبين_إعداد_BASE_URL": "jsondbin.config.BASE_URL",
    "جسوندبين_إعداد_هيدير_مفتاح_API_KEY": "jsondbin.config.HeaderKey.API_KEY",
    "جسوندبين_إعداد_هيدير_مفتاح_DOC_JSON_PATH": "jsondbin.config.HeaderKey.DOC_JSON_PATH",
    "جسوندبين_إعداد_هيدير_مفتاح_DOC_NAME": "jsondbin.config.HeaderKey.DOC_NAME",
    "جسوندبين_إعداد_هيدير_مفتاح_DOC_بريفات": "jsondbin.config.HeaderKey.DOC_PRIVATE",
    "جسوندبين_إعداد_هيدير_مفتاح_DOC_فيرسيونينج": "jsondbin.config.HeaderKey.DOC_VERSIONING",
    "جسوندبين_إعداد_هيدير_مفتاح_DOC_ميتاداتا": "jsondbin.config.HeaderKey.DOC_METADATA",
    "جسوندبين_إعداد_هيدير_مفتاح_ستشيما_DOC_ID": "jsondbin.config.HeaderKey.SCHEMA_DOC_ID",
    "جسوندبين_إعداد_هيدير_مفتاح_كوليكتيون_ID": "jsondbin.config.HeaderKey.COLLECTION_ID",
    "جسوندبين_إعداد_هيدير_مفتاح_كوليكتيون_NAME": "jsondbin.config.HeaderKey.COLLECTION_NAME",
    "جسوندبين_إعداد_هيدير_مفتاح_كوليكتيون_SORT_ORDER": "jsondbin.config.HeaderKey.COLLECTION_SORT_ORDER",
    "جسوندبين_إعداد_هيدير_مفتاح_كونتينت_TYPE": "jsondbin.config.HeaderKey.CONTENT_TYPE",
    "جسوندبين_إعداد_ينف_فار_API_KEY": "jsondbin.config.EnvVar.API_KEY",
    "جسوندبين_إعداد_ينف_فار_BASE_URL": "jsondbin.config.EnvVar.BASE_URL",
    "جسوندبين_لوجيك_BASE_URL": "jsondbin.logic.BASE_URL",
    "جسوندبين_لوجيك_أساس_BASE_URL": "jsondbin.logic.base.BASE_URL",
    "جسوندبين_لوجيك_دوكومينت_BASE_URL": "jsondbin.logic.document.BASE_URL",
    "جسوندبين_لوجيك_كوليكتيون_BASE_URL": "jsondbin.logic.collection.BASE_URL",
}

IMPORT_MODULES = ['jsondbin', 'jsondbin.config', 'jsondbin.logic', 'jsondbin.logic.base', 'jsondbin.logic.collection', 'jsondbin.logic.document', 'jsondbin.models.collection', 'jsondbin.models.document', 'jsondbin.models.error']
IMPORT_CHECK = r"(?<![\w.])(?:jsondbin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONDBIN_HELP = [
    "# jsondbin - مكتبة jsondbin للغة APL",
]

_JSONDBIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsondbin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONDBIN_CONSTS:
        return JSONDBIN_CONSTS[word]
    if word in JSONDBIN_FUNCS:
        return JSONDBIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONDBIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONDBIN_TOKEN.sub(_jsondbin_replace, text)
