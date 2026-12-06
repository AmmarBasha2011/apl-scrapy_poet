"""مولّد تلقائياً — مكتبة scrapy_poet لـ APL.

مكتبة scrapy_poet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scrapy_poet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRAPY_POET_FUNCS = {
    "سكرابي_بويت_ابي_دومي_ريسبونس": "scrapy_poet.api.DummyResponse",
    "سكرابي_بويت_ابي_رد_نداء_فور": "scrapy_poet.api.callback_for",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_إحصاءات_بروفيدير": "scrapy_poet.page_input_providers.StatsProvider",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_باج_بارامس_بروفيدير": "scrapy_poet.page_input_providers.PageParamsProvider",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_باج_وبجيكت_ينبوت_بروفيدير": "scrapy_poet.page_input_providers.PageObjectInputProvider",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_باج_وبجيكت_ينبوت_بروفيدير_هل_بروفيديد": "scrapy_poet.page_input_providers.PageObjectInputProvider.is_provided",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_ريسبونس_ورل_بروفيدير": "scrapy_poet.page_input_providers.ResponseUrlProvider",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_ريكويست_ورل_بروفيدير": "scrapy_poet.page_input_providers.RequestUrlProvider",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_سكرابي_بويت_حالة_كوليكتور": "scrapy_poet.page_input_providers.ScrapyPoetStatCollector",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_سكرابي_بويت_حالة_كوليكتور_ضبط": "scrapy_poet.page_input_providers.ScrapyPoetStatCollector.set",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_سكرابي_بويت_حالة_كوليكتور_ينك": "scrapy_poet.page_input_providers.ScrapyPoetStatCollector.inc",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_هتب_ريسبونس_بروفيدير": "scrapy_poet.page_input_providers.HttpResponseProvider",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_هتب_ريكويست_بروفيدير": "scrapy_poet.page_input_providers.HttpRequestProvider",
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_هتب_كلينت_بروفيدير": "scrapy_poet.page_input_providers.HttpClientProvider",
    "سكرابي_بويت_دونلوديرميدليواريس_دونلودير_إحصاءات_ميدليوار": "scrapy_poet.downloadermiddlewares.DownloaderStatsMiddleware",
    "سكرابي_بويت_دونلوديرميدليواريس_دونلودير_إحصاءات_ميدليوار_بروسيس_ريسبونس": "scrapy_poet.downloadermiddlewares.DownloaderStatsMiddleware.process_response",
    "سكرابي_بويت_دونلوديرميدليواريس_هتمل_ميتاداتا_ميدليوار": "scrapy_poet.downloadermiddlewares.HtmlMetadataMiddleware",
    "سكرابي_بويت_دونلوديرميدليواريس_هتمل_ميتاداتا_ميدليوار_بروسيس_ريسبونس": "scrapy_poet.downloadermiddlewares.HtmlMetadataMiddleware.process_response",
    "سكرابي_بويت_دونلوديرميدليواريس_هتمل_ميتاداتا_ميدليوار_فروم_كراولير": "scrapy_poet.downloadermiddlewares.HtmlMetadataMiddleware.from_crawler",
    "سكرابي_بويت_دونلوديرميدليواريس_ينجيكتيون_ميدليوار": "scrapy_poet.downloadermiddlewares.InjectionMiddleware",
    "سكرابي_بويت_دونلوديرميدليواريس_ينجيكتيون_ميدليوار_بروسيس_ريسبونس": "scrapy_poet.downloadermiddlewares.InjectionMiddleware.process_response",
    "سكرابي_بويت_دونلوديرميدليواريس_ينجيكتيون_ميدليوار_بروسيس_ريكويست": "scrapy_poet.downloadermiddlewares.InjectionMiddleware.process_request",
    "سكرابي_بويت_دونلوديرميدليواريس_ينجيكتيون_ميدليوار_فروم_كراولير": "scrapy_poet.downloadermiddlewares.InjectionMiddleware.from_crawler",
    "سكرابي_بويت_ذاكرة_مؤقتة_سيرياليزيد_بيانات_ذاكرة_مؤقتة": "scrapy_poet.cache.SerializedDataCache",
    "سكرابي_بويت_ذاكرة_مؤقتة_سيرياليزيد_بيانات_ذاكرة_مؤقتة_اكتب_استثناء": "scrapy_poet.cache.SerializedDataCache.write_exception",
    "سكرابي_بويت_سبيديرميدليواريس_إعادة_محاولة_ميدليوار": "scrapy_poet.spidermiddlewares.RetryMiddleware",
    "سكرابي_بويت_سبيديرميدليواريس_إعادة_محاولة_ميدليوار_بروسيس_سبيدير_استثناء": "scrapy_poet.spidermiddlewares.RetryMiddleware.process_spider_exception",
    "سكرابي_بويت_سبيديرميدليواريس_إعادة_محاولة_ميدليوار_فروم_كراولير": "scrapy_poet.spidermiddlewares.RetryMiddleware.from_crawler",
    "سكرابي_بويت_كوماندس_ساف_فيكستور_كوماند": "scrapy_poet.commands.SaveFixtureCommand",
    "سكرابي_بويت_كوماندس_ساف_فيكستور_كوماند_أضف_خيارات": "scrapy_poet.commands.SaveFixtureCommand.add_options",
    "سكرابي_بويت_كوماندس_ساف_فيكستور_كوماند_سينتاكس": "scrapy_poet.commands.SaveFixtureCommand.syntax",
    "سكرابي_بويت_كوماندس_ساف_فيكستور_كوماند_شغّل": "scrapy_poet.commands.SaveFixtureCommand.run",
    "سكرابي_بويت_كوماندس_ساف_فيكستور_كوماند_شورت_ديسك": "scrapy_poet.commands.SaveFixtureCommand.short_desc",
    "سكرابي_بويت_كوماندس_سافينج_ينجيكتور": "scrapy_poet.commands.SavingInjector",
    "سكرابي_بويت_كوماندس_سافينج_ينجيكتور_بويلد_ينستانسيس_فروم_بروفيديرس": "scrapy_poet.commands.SavingInjector.build_instances_from_providers",
    "سكرابي_بويت_كوماندس_سافينج_ينجيكتيون_ميدليوار": "scrapy_poet.commands.SavingInjectionMiddleware",
    "سكرابي_بويت_كوماندس_سبيدير_فور": "scrapy_poet.commands.spider_for",
    "سكرابي_بويت_وتيلس_إنشاء_ريجيستري_ينستانك": "scrapy_poet.utils.create_registry_instance",
    "سكرابي_بويت_وتيلس_افتح_ين_بروسير": "scrapy_poet.utils.open_in_browser",
    "سكرابي_بويت_وتيلس_جلب_سكرابي_بيانات_مسار": "scrapy_poet.utils.get_scrapy_data_path",
    "سكرابي_بويت_وتيلس_سكرابي_ريسبونس_إلى_هتب_ريسبونس": "scrapy_poet.utils.scrapy_response_to_http_response",
    "سكرابي_بويت_وتيلس_موكسيرفير_جلب_يفيميرال_بورت": "scrapy_poet.utils.mockserver.get_ephemeral_port",
    "سكرابي_بويت_وتيلس_موكسيرفير_موك_سيرفير": "scrapy_poet.utils.mockserver.MockServer",
    "سكرابي_بويت_وتيلس_موكسيرفير_مين": "scrapy_poet.utils.mockserver.main",
    "سكرابي_بويت_وتيلس_ميب_ديفيريد_كورو": "scrapy_poet.utils.maybeDeferred_coro",
    "سكرابي_بويت_وتيلس_هتب_ريسبونس_إلى_سكرابي_ريسبونس": "scrapy_poet.utils.http_response_to_scrapy_response",
    "سكرابي_بويت_وتيلس_هتب_ريكويست_إلى_سكرابي_ريكويست": "scrapy_poet.utils.http_request_to_scrapy_request",
    "سكرابي_بويت_وتيلس_هل_أدنى_سكرابي_فيرسيون": "scrapy_poet.utils.is_min_scrapy_version",
    "سكرابي_بويت_ينجيكتيون_تشيك_كل_بروفيديرس_ار_كالابل": "scrapy_poet.injection.check_all_providers_are_callable",
    "سكرابي_بويت_ينجيكتيون_جلب_رد_نداء": "scrapy_poet.injection.get_callback",
    "سكرابي_بويت_ينجيكتيون_جلب_ريسبونس_فور_تيستينج": "scrapy_poet.injection.get_response_for_testing",
    "سكرابي_بويت_ينجيكتيون_جلب_ينجيكتور_فور_تيستينج": "scrapy_poet.injection.get_injector_for_testing",
    "سكرابي_بويت_ينجيكتيون_ديناميك_ديبس": "scrapy_poet.injection.DynamicDeps",
    "سكرابي_بويت_ينجيكتيون_هل_بروفيدير_ريكويرينج_سكرابي_ريسبونس": "scrapy_poet.injection.is_provider_requiring_scrapy_response",
    "سكرابي_بويت_ينجيكتيون_هل_رد_نداء_ريكويرينج_سكرابي_ريسبونس": "scrapy_poet.injection.is_callback_requiring_scrapy_response",
    "سكرابي_بويت_ينجيكتيون_هل_كلاس_بروفيديد_حسب_أي_بروفيدير_فن": "scrapy_poet.injection.is_class_provided_by_any_provider_fn",
    "سكرابي_بويت_ينجيكتيون_يرورس_بروفيدير_ديبيندينسي_ديدلوك_خطأ": "scrapy_poet.injection_errors.ProviderDependencyDeadlockError",
    "سكرابي_بويت_ينجيكتيون_يرورس_مالفورميد_بروفيديد_كلاسيس_خطأ": "scrapy_poet.injection_errors.MalformedProvidedClassesError",
    "سكرابي_بويت_ينجيكتيون_يرورس_نون_كالابل_بروفيدير_خطأ": "scrapy_poet.injection_errors.NonCallableProviderError",
    "سكرابي_بويت_ينجيكتيون_يرورس_ونديكلاريد_بروفيديد_نوع_خطأ": "scrapy_poet.injection_errors.UndeclaredProvidedTypeError",
    "سكرابي_بويت_ينجيكتيون_يرورس_ينجيكتيون_خطأ": "scrapy_poet.injection_errors.InjectionError",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور": "scrapy_poet.injection.Injector",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_افيلابل_ديبيندينسيس_فور_بروفيديرس": "scrapy_poet.injection.Injector.available_dependencies_for_providers",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_بويلد_بلان": "scrapy_poet.injection.Injector.build_plan",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_بويلد_رد_نداء_ديبيندينسيس": "scrapy_poet.injection.Injector.build_callback_dependencies",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_بويلد_ينستانسيس": "scrapy_poet.injection.Injector.build_instances",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_بويلد_ينستانسيس_فروم_بروفيديرس": "scrapy_poet.injection.Injector.build_instances_from_providers",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_حمّل_بروفيديرس": "scrapy_poet.injection.Injector.load_providers",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_ديسكوفير_رد_نداء_بروفيديرس": "scrapy_poet.injection.Injector.discover_callback_providers",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_هل_سكرابي_ريسبونس_ريكويريد": "scrapy_poet.injection.Injector.is_scrapy_response_required",
    "سكرابي_بويت_ينجيكتيون_ينجيكتور_ينيت_ذاكرة_مؤقتة": "scrapy_poet.injection.Injector.init_cache",
}

SCRAPY_POET_CONSTS = {
    "سكرابي_بويت_باج_ينبوت_بروفيديرس_TYPE_تشيكينج": "scrapy_poet.page_input_providers.TYPE_CHECKING",
    "سكرابي_بويت_دونلودير_TYPE_تشيكينج": "scrapy_poet.downloader.TYPE_CHECKING",
    "سكرابي_بويت_دونلوديرميدليواريس_TYPE_تشيكينج": "scrapy_poet.downloadermiddlewares.TYPE_CHECKING",
    "سكرابي_بويت_ذاكرة_مؤقتة_TYPE_تشيكينج": "scrapy_poet.cache.TYPE_CHECKING",
    "سكرابي_بويت_سبيديرميدليواريس_TYPE_تشيكينج": "scrapy_poet.spidermiddlewares.TYPE_CHECKING",
    "سكرابي_بويت_وتيلس_TYPE_تشيكينج": "scrapy_poet.utils.TYPE_CHECKING",
    "سكرابي_بويت_وتيلس_سكرابي_فيرسيون": "scrapy_poet.utils.SCRAPY_VERSION",
    "سكرابي_بويت_وتيلس_موكسيرفير_PIPE": "scrapy_poet.utils.mockserver.PIPE",
    "سكرابي_بويت_وتيلس_موكسيرفير_TYPE_تشيكينج": "scrapy_poet.utils.mockserver.TYPE_CHECKING",
}

IMPORT_MODULES = ['scrapy_poet', 'scrapy_poet.api', 'scrapy_poet.cache', 'scrapy_poet.commands', 'scrapy_poet.downloader', 'scrapy_poet.downloadermiddlewares', 'scrapy_poet.injection', 'scrapy_poet.injection_errors', 'scrapy_poet.page_input_providers', 'scrapy_poet.spidermiddlewares', 'scrapy_poet.utils', 'scrapy_poet.utils.mockserver']
IMPORT_CHECK = r"(?<![\w.])(?:scrapy_poet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRAPY_POET_HELP = [
    "# scrapy_poet - مكتبة scrapy_poet للغة APL",
]

_SCRAPY_POET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scrapy_poet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRAPY_POET_CONSTS:
        return SCRAPY_POET_CONSTS[word]
    if word in SCRAPY_POET_FUNCS:
        return SCRAPY_POET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRAPY_POET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRAPY_POET_TOKEN.sub(_scrapy_poet_replace, text)
