"""مولّد تلقائياً — مكتبة chunkr_ai لـ APL.

مكتبة chunkr_ai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chunkr_ai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHUNKR_AI_FUNCS = {
    "تشونكر_ي_ابي_اوث_هيديرس_ميكسين": "chunkr_ai.api.auth.HeadersMixin",
    "تشونكر_ي_ابي_اوث_هيديرس_ميكسين_جلب_ابي_مفتاح": "chunkr_ai.api.auth.HeadersMixin.get_api_key",
    "تشونكر_ي_ابي_بروتوكول_تشونكر_كلينت_بروتوكول": "chunkr_ai.api.protocol.ChunkrClientProtocol",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس": "chunkr_ai.api.task_response.TaskResponse",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_احذف": "chunkr_ai.api.task_response.TaskResponse.delete",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_بول": "chunkr_ai.api.task_response.TaskResponse.poll",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_جسون": "chunkr_ai.api.task_response.TaskResponse.json",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_حدّث": "chunkr_ai.api.task_response.TaskResponse.update",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_كانسيل": "chunkr_ai.api.task_response.TaskResponse.cancel",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_كونتينت": "chunkr_ai.api.task_response.TaskResponse.content",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_ماركدون": "chunkr_ai.api.task_response.TaskResponse.markdown",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_موديل_بوست_ينيت": "chunkr_ai.api.task_response.TaskResponse.model_post_init",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_هتمل": "chunkr_ai.api.task_response.TaskResponse.html",
    "تشونكر_ي_ابي_تاسك_ريسبونس_تاسك_ريسبونس_ويث_كلينت": "chunkr_ai.api.task_response.TaskResponse.with_client",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس": "chunkr_ai.api.chunkr_base.ChunkrBase",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_أغلق": "chunkr_ai.api.chunkr_base.ChunkrBase.close",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_إنشاء_تاسك": "chunkr_ai.api.chunkr_base.ChunkrBase.create_task",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_احذف_تاسك": "chunkr_ai.api.chunkr_base.ChunkrBase.delete_task",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_جلب_تاسك": "chunkr_ai.api.chunkr_base.ChunkrBase.get_task",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_حدّث": "chunkr_ai.api.chunkr_base.ChunkrBase.update",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_حدّث_تاسك": "chunkr_ai.api.chunkr_base.ChunkrBase.update_task",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_كانسيل_تاسك": "chunkr_ai.api.chunkr_base.ChunkrBase.cancel_task",
    "تشونكر_ي_ابي_تشونكر_أساس_تشونكر_أساس_وبلود": "chunkr_ai.api.chunkr_base.ChunkrBase.upload",
    "تشونكر_ي_ابي_تشونكر_تشونكر": "chunkr_ai.api.chunkr.Chunkr",
    "تشونكر_ي_ابي_تشونكر_تشونكر_أغلق": "chunkr_ai.api.chunkr.Chunkr.close",
    "تشونكر_ي_ابي_تشونكر_تشونكر_إنشاء_تاسك": "chunkr_ai.api.chunkr.Chunkr.create_task",
    "تشونكر_ي_ابي_تشونكر_تشونكر_احذف_تاسك": "chunkr_ai.api.chunkr.Chunkr.delete_task",
    "تشونكر_ي_ابي_تشونكر_تشونكر_جلب_تاسك": "chunkr_ai.api.chunkr.Chunkr.get_task",
    "تشونكر_ي_ابي_تشونكر_تشونكر_حدّث": "chunkr_ai.api.chunkr.Chunkr.update",
    "تشونكر_ي_ابي_تشونكر_تشونكر_حدّث_تاسك": "chunkr_ai.api.chunkr.Chunkr.update_task",
    "تشونكر_ي_ابي_تشونكر_تشونكر_كانسيل_تاسك": "chunkr_ai.api.chunkr.Chunkr.cancel_task",
    "تشونكر_ي_ابي_تشونكر_تشونكر_وبلود": "chunkr_ai.api.chunkr.Chunkr.upload",
    "تشونكر_ي_ابي_ديكوراتورس_إعادة_محاولة_عند_429": "chunkr_ai.api.decorators.retry_on_429",
    "تشونكر_ي_ابي_ديكوراتورس_انيوهير": "chunkr_ai.api.decorators.anywhere",
    "تشونكر_ي_ابي_ديكوراتورس_ريكوير_تاسك": "chunkr_ai.api.decorators.require_task",
    "تشونكر_ي_ابي_ديكوراتورس_ينسور_كلينت": "chunkr_ai.api.decorators.ensure_client",
    "تشونكر_ي_ابي_كونفيجوراتيون_OCR_نتيجة": "chunkr_ai.api.configuration.OCRResult",
    "تشونكر_ي_ابي_كونفيجوراتيون_اليجنمينت": "chunkr_ai.api.configuration.Alignment",
    "تشونكر_ي_ابي_كونفيجوراتيون_اوتبوت_ريسبونس": "chunkr_ai.api.configuration.OutputResponse",
    "تشونكر_ي_ابي_كونفيجوراتيون_اوتبوت_كونفيجوراتيون": "chunkr_ai.api.configuration.OutputConfiguration",
    "تشونكر_ي_ابي_كونفيجوراتيون_باج": "chunkr_ai.api.configuration.Page",
    "تشونكر_ي_ابي_كونفيجوراتيون_باوندينج_بوكس": "chunkr_ai.api.configuration.BoundingBox",
    "تشونكر_ي_ابي_كونفيجوراتيون_بيبيلين": "chunkr_ai.api.configuration.Pipeline",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير": "chunkr_ai.api.configuration.Tokenizer",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_نوع": "chunkr_ai.api.configuration.TokenizerType",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_نوع_فروم_نص": "chunkr_ai.api.configuration.TokenizerType.from_string",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_نوع_فروم_ينوم": "chunkr_ai.api.configuration.TokenizerType.from_enum",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_نوع_موديل_فرّغ": "chunkr_ai.api.configuration.TokenizerType.model_dump",
    "تشونكر_ي_ابي_كونفيجوراتيون_جينيراتيون_إعداد": "chunkr_ai.api.configuration.GenerationConfig",
    "تشونكر_ي_ابي_كونفيجوراتيون_جينيراتيون_ستراتيجي": "chunkr_ai.api.configuration.GenerationStrategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_خطأ_هاندلينج_ستراتيجي": "chunkr_ai.api.configuration.ErrorHandlingStrategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_ستاتوس": "chunkr_ai.api.configuration.Status",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت": "chunkr_ai.api.configuration.Segment",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_بروسيسينج": "chunkr_ai.api.configuration.SegmentProcessing",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_فورمات": "chunkr_ai.api.configuration.SegmentFormat",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع": "chunkr_ai.api.configuration.SegmentType",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينتاتيون_ستراتيجي": "chunkr_ai.api.configuration.SegmentationStrategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيل": "chunkr_ai.api.configuration.Cell",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيل_ستيل": "chunkr_ai.api.configuration.CellStyle",
    "تشونكر_ي_ابي_كونفيجوراتيون_فالباك_ستراتيجي": "chunkr_ai.api.configuration.FallbackStrategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_فالباك_ستراتيجي_افتراضي": "chunkr_ai.api.configuration.FallbackStrategy.default",
    "تشونكر_ي_ابي_كونفيجوراتيون_فالباك_ستراتيجي_فاليدات_نوع": "chunkr_ai.api.configuration.FallbackStrategy.validate_type",
    "تشونكر_ي_ابي_كونفيجوراتيون_فالباك_ستراتيجي_لاشيء": "chunkr_ai.api.configuration.FallbackStrategy.none",
    "تشونكر_ي_ابي_كونفيجوراتيون_فالباك_ستراتيجي_موديل": "chunkr_ai.api.configuration.FallbackStrategy.model",
    "تشونكر_ي_ابي_كونفيجوراتيون_فالباك_ستراتيجي_موديل_فاليدات": "chunkr_ai.api.configuration.FallbackStrategy.model_validate",
    "تشونكر_ي_ابي_كونفيجوراتيون_فالباك_ستراتيجي_موديل_فرّغ": "chunkr_ai.api.configuration.FallbackStrategy.model_dump",
    "تشونكر_ي_ابي_كونفيجوراتيون_فيرتيكال_اليجنمينت": "chunkr_ai.api.configuration.VerticalAlignment",
    "تشونكر_ي_ابي_كونفيجوراتيون_كروبينج_ستراتيجي": "chunkr_ai.api.configuration.CroppingStrategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_كونفيجوراتيون": "chunkr_ai.api.configuration.Configuration",
    "تشونكر_ي_ابي_كونفيجوراتيون_لم_بروسيسينج": "chunkr_ai.api.configuration.LlmProcessing",
    "تشونكر_ي_ابي_كونفيجوراتيون_لم_بروسيسينج_سيرياليز_فالباك_ستراتيجي": "chunkr_ai.api.configuration.LlmProcessing.serialize_fallback_strategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_لم_بروسيسينج_فاليدات_فالباك_ستراتيجي": "chunkr_ai.api.configuration.LlmProcessing.validate_fallback_strategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_مقطع": "chunkr_ai.api.configuration.Chunk",
    "تشونكر_ي_ابي_كونفيجوراتيون_مقطع_بروسيسينج": "chunkr_ai.api.configuration.ChunkProcessing",
    "تشونكر_ي_ابي_كونفيجوراتيون_مقطع_بروسيسينج_سيرياليز_توكينيزير": "chunkr_ai.api.configuration.ChunkProcessing.serialize_tokenizer",
    "تشونكر_ي_ابي_كونفيجوراتيون_مقطع_بروسيسينج_فاليدات_توكينيزير": "chunkr_ai.api.configuration.ChunkProcessing.validate_tokenizer",
    "تشونكر_ي_ابي_كونفيجوراتيون_موديل": "chunkr_ai.api.configuration.Model",
    "تشونكر_ي_ابي_كونفيجوراتيون_وكر_ستراتيجي": "chunkr_ai.api.configuration.OcrStrategy",
    "تشونكر_ي_ابي_كونفيجوراتيون_يمبيد_ساورك": "chunkr_ai.api.configuration.EmbedSource",
    "تشونكر_ي_ابي_ميسك_بريبار_ملف": "chunkr_ai.api.misc.prepare_file",
    "تشونكر_ي_ابي_ميسك_بريبار_وبلود_بيانات": "chunkr_ai.api.misc.prepare_upload_data",
}

CHUNKR_AI_CONSTS = {
    "تشونكر_ي_ابي_كونفيجوراتيون_اليجنمينت_LEFT": "chunkr_ai.api.configuration.Alignment.LEFT",
    "تشونكر_ي_ابي_كونفيجوراتيون_اليجنمينت_RIGHT": "chunkr_ai.api.configuration.Alignment.RIGHT",
    "تشونكر_ي_ابي_كونفيجوراتيون_اليجنمينت_جوستيفي": "chunkr_ai.api.configuration.Alignment.JUSTIFY",
    "تشونكر_ي_ابي_كونفيجوراتيون_اليجنمينت_سينتير": "chunkr_ai.api.configuration.Alignment.CENTER",
    "تشونكر_ي_ابي_كونفيجوراتيون_بيبيلين_AZURE": "chunkr_ai.api.configuration.Pipeline.AZURE",
    "تشونكر_ي_ابي_كونفيجوراتيون_بيبيلين_تشونكر": "chunkr_ai.api.configuration.Pipeline.CHUNKR",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_BERT_BASE_ونكاسيد": "chunkr_ai.api.configuration.Tokenizer.BERT_BASE_UNCASED",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_WORD": "chunkr_ai.api.configuration.Tokenizer.WORD",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_XLM_روبيرتا_BASE": "chunkr_ai.api.configuration.Tokenizer.XLM_ROBERTA_BASE",
    "تشونكر_ي_ابي_كونفيجوراتيون_توكينيزير_كل10ك_BASE": "chunkr_ai.api.configuration.Tokenizer.CL100K_BASE",
    "تشونكر_ي_ابي_كونفيجوراتيون_جينيراتيون_ستراتيجي_AUTO": "chunkr_ai.api.configuration.GenerationStrategy.AUTO",
    "تشونكر_ي_ابي_كونفيجوراتيون_جينيراتيون_ستراتيجي_LLM": "chunkr_ai.api.configuration.GenerationStrategy.LLM",
    "تشونكر_ي_ابي_كونفيجوراتيون_جينيراتيون_ستراتيجي_يجنور": "chunkr_ai.api.configuration.GenerationStrategy.IGNORE",
    "تشونكر_ي_ابي_كونفيجوراتيون_خطأ_هاندلينج_ستراتيجي_FAIL": "chunkr_ai.api.configuration.ErrorHandlingStrategy.FAIL",
    "تشونكر_ي_ابي_كونفيجوراتيون_خطأ_هاندلينج_ستراتيجي_كونتينوي": "chunkr_ai.api.configuration.ErrorHandlingStrategy.CONTINUE",
    "تشونكر_ي_ابي_كونفيجوراتيون_ستاتوس_بروسيسينج": "chunkr_ai.api.configuration.Status.PROCESSING",
    "تشونكر_ي_ابي_كونفيجوراتيون_ستاتوس_ستارتينج": "chunkr_ai.api.configuration.Status.STARTING",
    "تشونكر_ي_ابي_كونفيجوراتيون_ستاتوس_سوكسيديد": "chunkr_ai.api.configuration.Status.SUCCEEDED",
    "تشونكر_ي_ابي_كونفيجوراتيون_ستاتوس_فيليد": "chunkr_ai.api.configuration.Status.FAILED",
    "تشونكر_ي_ابي_كونفيجوراتيون_ستاتوس_كانسيليد": "chunkr_ai.api.configuration.Status.CANCELLED",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_فورمات_HTML": "chunkr_ai.api.configuration.SegmentFormat.HTML",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_فورمات_ماركدون": "chunkr_ai.api.configuration.SegmentFormat.MARKDOWN",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_LIST_ITEM": "chunkr_ai.api.configuration.SegmentType.LIST_ITEM",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_PAGE": "chunkr_ai.api.configuration.SegmentType.PAGE",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_PAGE_فوتير": "chunkr_ai.api.configuration.SegmentType.PAGE_FOOTER",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_PAGE_هيدير": "chunkr_ai.api.configuration.SegmentType.PAGE_HEADER",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_TABLE": "chunkr_ai.api.configuration.SegmentType.TABLE",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_TEXT": "chunkr_ai.api.configuration.SegmentType.TEXT",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_TITLE": "chunkr_ai.api.configuration.SegmentType.TITLE",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_بيكتور": "chunkr_ai.api.configuration.SegmentType.PICTURE",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_سيكتيون_هيدير": "chunkr_ai.api.configuration.SegmentType.SECTION_HEADER",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_فوتنوت": "chunkr_ai.api.configuration.SegmentType.FOOTNOTE",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_فورمولا": "chunkr_ai.api.configuration.SegmentType.FORMULA",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينت_نوع_كابتيون": "chunkr_ai.api.configuration.SegmentType.CAPTION",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينتاتيون_ستراتيجي_PAGE": "chunkr_ai.api.configuration.SegmentationStrategy.PAGE",
    "تشونكر_ي_ابي_كونفيجوراتيون_سيجمينتاتيون_ستراتيجي_لياوت_اناليسيس": "chunkr_ai.api.configuration.SegmentationStrategy.LAYOUT_ANALYSIS",
    "تشونكر_ي_ابي_كونفيجوراتيون_فيرتيكال_اليجنمينت_TOP": "chunkr_ai.api.configuration.VerticalAlignment.TOP",
    "تشونكر_ي_ابي_كونفيجوراتيون_فيرتيكال_اليجنمينت_باسيلين": "chunkr_ai.api.configuration.VerticalAlignment.BASELINE",
    "تشونكر_ي_ابي_كونفيجوراتيون_فيرتيكال_اليجنمينت_بوتوم": "chunkr_ai.api.configuration.VerticalAlignment.BOTTOM",
    "تشونكر_ي_ابي_كونفيجوراتيون_فيرتيكال_اليجنمينت_ميدل": "chunkr_ai.api.configuration.VerticalAlignment.MIDDLE",
    "تشونكر_ي_ابي_كونفيجوراتيون_كروبينج_ستراتيجي_ALL": "chunkr_ai.api.configuration.CroppingStrategy.ALL",
    "تشونكر_ي_ابي_كونفيجوراتيون_كروبينج_ستراتيجي_AUTO": "chunkr_ai.api.configuration.CroppingStrategy.AUTO",
    "تشونكر_ي_ابي_كونفيجوراتيون_موديل_FAST": "chunkr_ai.api.configuration.Model.FAST",
    "تشونكر_ي_ابي_كونفيجوراتيون_موديل_HIGH_كواليتي": "chunkr_ai.api.configuration.Model.HIGH_QUALITY",
    "تشونكر_ي_ابي_كونفيجوراتيون_وكر_ستراتيجي_ALL": "chunkr_ai.api.configuration.OcrStrategy.ALL",
    "تشونكر_ي_ابي_كونفيجوراتيون_وكر_ستراتيجي_AUTO": "chunkr_ai.api.configuration.OcrStrategy.AUTO",
    "تشونكر_ي_ابي_كونفيجوراتيون_يمبيد_ساورك_HTML": "chunkr_ai.api.configuration.EmbedSource.HTML",
    "تشونكر_ي_ابي_كونفيجوراتيون_يمبيد_ساورك_LLM": "chunkr_ai.api.configuration.EmbedSource.LLM",
    "تشونكر_ي_ابي_كونفيجوراتيون_يمبيد_ساورك_كونتينت": "chunkr_ai.api.configuration.EmbedSource.CONTENT",
    "تشونكر_ي_ابي_كونفيجوراتيون_يمبيد_ساورك_ماركدون": "chunkr_ai.api.configuration.EmbedSource.MARKDOWN",
}

IMPORT_MODULES = ['chunkr_ai', 'chunkr_ai.api.auth', 'chunkr_ai.api.chunkr', 'chunkr_ai.api.chunkr_base', 'chunkr_ai.api.configuration', 'chunkr_ai.api.decorators', 'chunkr_ai.api.misc', 'chunkr_ai.api.protocol', 'chunkr_ai.api.task_response']
IMPORT_CHECK = r"(?<![\w.])(?:chunkr_ai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHUNKR_AI_HELP = [
    "# chunkr_ai - مكتبة chunkr_ai للغة APL",
]

_CHUNKR_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chunkr_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHUNKR_AI_CONSTS:
        return CHUNKR_AI_CONSTS[word]
    if word in CHUNKR_AI_FUNCS:
        return CHUNKR_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHUNKR_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHUNKR_AI_TOKEN.sub(_chunkr_ai_replace, text)
