# مكتبة jsondbin للغة APL

مكتبة jsondbin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsondbin`.

## التثبيت

```
عمار مكتبة تحميل jsondbin
```

أو من داخل مشروعك:

```apl
استورد jsondbin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsondbin`، فلازم تكون متسطبة:

```
pip install jsondbin
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 33، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسوندبين_إعداد_هيدير_مفتاح` | `jsondbin.config.HeaderKey` | دالة |
| `جسوندبين_إعداد_ينف_فار` | `jsondbin.config.EnvVar` | دالة |
| `جسوندبين_لوجيك_أساس_أساس_كلينت` | `jsondbin.logic.base.BaseClient` | دالة |
| `جسوندبين_لوجيك_أساس_أساس_كلينت_ريكويست` | `jsondbin.logic.base.BaseClient.request` | دالة |
| `جسوندبين_لوجيك_جسون_D_بين` | `jsondbin.logic.JsonDBin` | دالة |
| `جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت` | `jsondbin.logic.document.DocumentClient` | دالة |
| `جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_إنشاء` | `jsondbin.logic.document.DocumentClient.create` | دالة |
| `جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_احذف` | `jsondbin.logic.document.DocumentClient.delete` | دالة |
| `جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_جلب` | `jsondbin.logic.document.DocumentClient.get` | دالة |
| `جسوندبين_لوجيك_دوكومينت_دوكومينت_كلينت_حدّث` | `jsondbin.logic.document.DocumentClient.update` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت` | `jsondbin.logic.collection.CollectionClient` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_أضف_ستشيما` | `jsondbin.logic.collection.CollectionClient.add_schema` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_إنشاء` | `jsondbin.logic.collection.CollectionClient.create` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_إنشاء_دوكومينت` | `jsondbin.logic.collection.CollectionClient.create_document` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_احذف_دوكومينت` | `jsondbin.logic.collection.CollectionClient.delete_document` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_احذف_ستشيما` | `jsondbin.logic.collection.CollectionClient.remove_schema` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_باجيس` | `jsondbin.logic.collection.CollectionClient.get_pages` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_دوكومينت` | `jsondbin.logic.collection.CollectionClient.get_document` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_دوكومينتس` | `jsondbin.logic.collection.CollectionClient.get_documents` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_كل` | `jsondbin.logic.collection.CollectionClient.get_all` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_كل_دوكومينتس` | `jsondbin.logic.collection.CollectionClient.get_all_documents` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_جلب_كوليكتيون_يد` | `jsondbin.logic.collection.CollectionClient.get_collection_id` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_حدّث_دوكومينت` | `jsondbin.logic.collection.CollectionClient.update_document` | دالة |
| `جسوندبين_لوجيك_كوليكتيون_كوليكتيون_كلينت_رينام` | `jsondbin.logic.collection.CollectionClient.rename` | دالة |
| `جسوندبين_موديلس_خطأ_خطأ` | `jsondbin.models.error.Error` | دالة |
| `جسوندبين_موديلس_دوكومينت_دوكومينت` | `jsondbin.models.document.Document` | دالة |
| `جسوندبين_موديلس_دوكومينت_دوكومينت_إلى_قاموس` | `jsondbin.models.document.Document.to_dict` | دالة |
| `جسوندبين_موديلس_دوكومينت_دوكومينت_من_قائمة` | `jsondbin.models.document.DocumentOfList` | دالة |
| `جسوندبين_موديلس_كوليكتيون_كوليكتيون` | `jsondbin.models.collection.Collection` | دالة |
| `جسوندبين_موديلس_كوليكتيون_كوليكتيون_إلى_قاموس` | `jsondbin.models.collection.Collection.to_dict` | دالة |
| `جسوندبين_موديلس_كوليكتيون_كوليكتيون_ستشيما` | `jsondbin.models.collection.CollectionSchema` | دالة |
| `جسوندبين_موديلس_كوليكتيون_كوليكتيون_فروم_كريتيد` | `jsondbin.models.collection.Collection.from_created` | دالة |
| `جسوندبين_موديلس_كوليكتيون_كوليكتيون_كريتيد` | `jsondbin.models.collection.CollectionCreated` | دالة |
| `جسوندبين_إعداد_BASE_URL` | `jsondbin.config.BASE_URL` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_API_KEY` | `jsondbin.config.HeaderKey.API_KEY` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_DOC_JSON_PATH` | `jsondbin.config.HeaderKey.DOC_JSON_PATH` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_DOC_NAME` | `jsondbin.config.HeaderKey.DOC_NAME` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_DOC_بريفات` | `jsondbin.config.HeaderKey.DOC_PRIVATE` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_DOC_فيرسيونينج` | `jsondbin.config.HeaderKey.DOC_VERSIONING` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_DOC_ميتاداتا` | `jsondbin.config.HeaderKey.DOC_METADATA` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_ستشيما_DOC_ID` | `jsondbin.config.HeaderKey.SCHEMA_DOC_ID` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_كوليكتيون_ID` | `jsondbin.config.HeaderKey.COLLECTION_ID` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_كوليكتيون_NAME` | `jsondbin.config.HeaderKey.COLLECTION_NAME` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_كوليكتيون_SORT_ORDER` | `jsondbin.config.HeaderKey.COLLECTION_SORT_ORDER` | ثابت |
| `جسوندبين_إعداد_هيدير_مفتاح_كونتينت_TYPE` | `jsondbin.config.HeaderKey.CONTENT_TYPE` | ثابت |
| `جسوندبين_إعداد_ينف_فار_API_KEY` | `jsondbin.config.EnvVar.API_KEY` | ثابت |
| `جسوندبين_إعداد_ينف_فار_BASE_URL` | `jsondbin.config.EnvVar.BASE_URL` | ثابت |
| `جسوندبين_لوجيك_BASE_URL` | `jsondbin.logic.BASE_URL` | ثابت |
| `جسوندبين_لوجيك_أساس_BASE_URL` | `jsondbin.logic.base.BASE_URL` | ثابت |
| `جسوندبين_لوجيك_دوكومينت_BASE_URL` | `jsondbin.logic.document.BASE_URL` | ثابت |
| `جسوندبين_لوجيك_كوليكتيون_BASE_URL` | `jsondbin.logic.collection.BASE_URL` | ثابت |
