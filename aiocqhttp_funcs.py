"""مولّد تلقائياً — مكتبة aiocqhttp لـ APL.

مكتبة aiocqhttp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiocqhttp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOCQHTTP_FUNCS = {
    "يوكقهتب_CQ_هتب": "aiocqhttp.CQHttp",
    "يوكقهتب_CQ_هتب_استدعاء_اكتيون": "aiocqhttp.CQHttp.call_action",
    "يوكقهتب_CQ_هتب_سوبسكريب": "aiocqhttp.CQHttp.subscribe",
    "يوكقهتب_CQ_هتب_سيند": "aiocqhttp.CQHttp.send",
    "يوكقهتب_CQ_هتب_شغّل": "aiocqhttp.CQHttp.run",
    "يوكقهتب_CQ_هتب_شغّل_تاسك": "aiocqhttp.CQHttp.run_task",
    "يوكقهتب_CQ_هتب_عند": "aiocqhttp.CQHttp.on",
    "يوكقهتب_CQ_هتب_عند_ريكويست": "aiocqhttp.CQHttp.on_request",
    "يوكقهتب_CQ_هتب_عند_ستارتوب": "aiocqhttp.CQHttp.on_startup",
    "يوكقهتب_CQ_هتب_عند_ميتا_يفينت": "aiocqhttp.CQHttp.on_meta_event",
    "يوكقهتب_CQ_هتب_عند_ميساج": "aiocqhttp.CQHttp.on_message",
    "يوكقهتب_CQ_هتب_عند_نوتيك": "aiocqhttp.CQHttp.on_notice",
    "يوكقهتب_CQ_هتب_عند_ويبسوكيت_كونيكتيون": "aiocqhttp.CQHttp.on_websocket_connection",
    "يوكقهتب_CQ_هتب_قبل": "aiocqhttp.CQHttp.before",
    "يوكقهتب_CQ_هتب_قبل_ريكويست": "aiocqhttp.CQHttp.before_request",
    "يوكقهتب_CQ_هتب_قبل_سيندينج": "aiocqhttp.CQHttp.before_sending",
    "يوكقهتب_CQ_هتب_قبل_ميتا_يفينت": "aiocqhttp.CQHttp.before_meta_event",
    "يوكقهتب_CQ_هتب_قبل_ميساج": "aiocqhttp.CQHttp.before_message",
    "يوكقهتب_CQ_هتب_قبل_نوتيك": "aiocqhttp.CQHttp.before_notice",
    "يوكقهتب_CQ_هتب_هوك_قبل": "aiocqhttp.CQHttp.hook_before",
    "يوكقهتب_CQ_هتب_ونسوبسكريب": "aiocqhttp.CQHttp.unsubscribe",
    "يوكقهتب_CQ_هتب_ونهوك_قبل": "aiocqhttp.CQHttp.unhook_before",
    "يوكقهتب_ابي_ابي": "aiocqhttp.api.Api",
    "يوكقهتب_ابي_ابي_استدعاء_اكتيون": "aiocqhttp.api.Api.call_action",
    "يوكقهتب_ابي_اسينك_ابي": "aiocqhttp.api.AsyncApi",
    "يوكقهتب_ابي_اسينك_ابي_استدعاء_اكتيون": "aiocqhttp.api.AsyncApi.call_action",
    "يوكقهتب_ابي_تزامن_ابي": "aiocqhttp.api.SyncApi",
    "يوكقهتب_ابي_تزامن_ابي_استدعاء_اكتيون": "aiocqhttp.api.SyncApi.call_action",
    "يوكقهتب_ابي_يمبل_تزامن_غلاف_ابي": "aiocqhttp.api_impl.SyncWrapperApi",
    "يوكقهتب_ابي_يمبل_تزامن_غلاف_ابي_استدعاء_اكتيون": "aiocqhttp.api_impl.SyncWrapperApi.call_action",
    "يوكقهتب_ابي_يمبل_كسول_ابي": "aiocqhttp.api_impl.LazyApi",
    "يوكقهتب_ابي_يمبل_كسول_ابي_استدعاء_اكتيون": "aiocqhttp.api_impl.LazyApi.call_action",
    "يوكقهتب_ابي_يمبل_نتيجة_ستور": "aiocqhttp.api_impl.ResultStore",
    "يوكقهتب_ابي_يمبل_نتيجة_ستور_أضف": "aiocqhttp.api_impl.ResultStore.add",
    "يوكقهتب_ابي_يمبل_نتيجة_ستور_فيتش": "aiocqhttp.api_impl.ResultStore.fetch",
    "يوكقهتب_ابي_يمبل_هتب_ابي": "aiocqhttp.api_impl.HttpApi",
    "يوكقهتب_ابي_يمبل_هتب_ابي_استدعاء_اكتيون": "aiocqhttp.api_impl.HttpApi.call_action",
    "يوكقهتب_ابي_يمبل_ونيفيد_ابي": "aiocqhttp.api_impl.UnifiedApi",
    "يوكقهتب_ابي_يمبل_ونيفيد_ابي_استدعاء_اكتيون": "aiocqhttp.api_impl.UnifiedApi.call_action",
    "يوكقهتب_ابي_يمبل_ويب_سوكيت_اعكس_ابي": "aiocqhttp.api_impl.WebSocketReverseApi",
    "يوكقهتب_ابي_يمبل_ويب_سوكيت_اعكس_ابي_استدعاء_اكتيون": "aiocqhttp.api_impl.WebSocketReverseApi.call_action",
    "يوكقهتب_بوس_يفينت_بوس": "aiocqhttp.bus.EventBus",
    "يوكقهتب_بوس_يفينت_بوس_سوبسكريب": "aiocqhttp.bus.EventBus.subscribe",
    "يوكقهتب_بوس_يفينت_بوس_عند": "aiocqhttp.bus.EventBus.on",
    "يوكقهتب_بوس_يفينت_بوس_قبل": "aiocqhttp.bus.EventBus.before",
    "يوكقهتب_بوس_يفينت_بوس_هوك_قبل": "aiocqhttp.bus.EventBus.hook_before",
    "يوكقهتب_بوس_يفينت_بوس_ونسوبسكريب": "aiocqhttp.bus.EventBus.unsubscribe",
    "يوكقهتب_بوس_يفينت_بوس_ونهوك_قبل": "aiocqhttp.bus.EventBus.unhook_before",
    "يوكقهتب_بوس_يفينت_بوس_يميت": "aiocqhttp.bus.EventBus.emit",
    "يوكقهتب_ميساج_ميساج": "aiocqhttp.message.Message",
    "يوكقهتب_ميساج_ميساج_ألحق": "aiocqhttp.message.Message.append",
    "يوكقهتب_ميساج_ميساج_ريدوك": "aiocqhttp.message.Message.reduce",
    "يوكقهتب_ميساج_ميساج_سيجمينت": "aiocqhttp.message.MessageSegment",
    "يوكقهتب_ميساج_ميساج_سيجمينت_انونيماوس": "aiocqhttp.message.MessageSegment.anonymous",
    "يوكقهتب_ميساج_ميساج_سيجمينت_بوك": "aiocqhttp.message.MessageSegment.poke",
    "يوكقهتب_ميساج_ميساج_سيجمينت_جسون": "aiocqhttp.message.MessageSegment.json",
    "يوكقهتب_ميساج_ميساج_سيجمينت_ديك": "aiocqhttp.message.MessageSegment.dice",
    "يوكقهتب_ميساج_ميساج_سيجمينت_ربس": "aiocqhttp.message.MessageSegment.rps",
    "يوكقهتب_ميساج_ميساج_سيجمينت_ريبلي": "aiocqhttp.message.MessageSegment.reply",
    "يوكقهتب_ميساج_ميساج_سيجمينت_ريكورد": "aiocqhttp.message.MessageSegment.record",
    "يوكقهتب_ميساج_ميساج_سيجمينت_شار": "aiocqhttp.message.MessageSegment.share",
    "يوكقهتب_ميساج_ميساج_سيجمينت_شاك": "aiocqhttp.message.MessageSegment.shake",
    "يوكقهتب_ميساج_ميساج_سيجمينت_عند": "aiocqhttp.message.MessageSegment.at",
    "يوكقهتب_ميساج_ميساج_سيجمينت_فاك": "aiocqhttp.message.MessageSegment.face",
    "يوكقهتب_ميساج_ميساج_سيجمينت_فوروارد": "aiocqhttp.message.MessageSegment.forward",
    "يوكقهتب_ميساج_ميساج_سيجمينت_فيديو": "aiocqhttp.message.MessageSegment.video",
    "يوكقهتب_ميساج_ميساج_سيجمينت_كسمل": "aiocqhttp.message.MessageSegment.xml",
    "يوكقهتب_ميساج_ميساج_سيجمينت_كونتاكت_جمّع": "aiocqhttp.message.MessageSegment.contact_group",
    "يوكقهتب_ميساج_ميساج_سيجمينت_كونتاكت_وسير": "aiocqhttp.message.MessageSegment.contact_user",
    "يوكقهتب_ميساج_ميساج_سيجمينت_لوكاتيون": "aiocqhttp.message.MessageSegment.location",
    "يوكقهتب_ميساج_ميساج_سيجمينت_موسيك": "aiocqhttp.message.MessageSegment.music",
    "يوكقهتب_ميساج_ميساج_سيجمينت_موسيك_كوستوم": "aiocqhttp.message.MessageSegment.music_custom",
    "يوكقهتب_ميساج_ميساج_سيجمينت_نص": "aiocqhttp.message.MessageSegment.text",
    "يوكقهتب_ميساج_ميساج_سيجمينت_نود": "aiocqhttp.message.MessageSegment.node",
    "يوكقهتب_ميساج_ميساج_سيجمينت_نود_كوستوم": "aiocqhttp.message.MessageSegment.node_custom",
    "يوكقهتب_ميساج_ميساج_سيجمينت_يماج": "aiocqhttp.message.MessageSegment.image",
    "يوكقهتب_ميساج_ميساج_سيجمينت_يموجي": "aiocqhttp.message.MessageSegment.emoji",
    "يوكقهتب_ميساج_ميساج_مدّد": "aiocqhttp.message.Message.extend",
    "يوكقهتب_ميساج_ميساج_يكستراكت_بلين_نص": "aiocqhttp.message.Message.extract_plain_text",
    "يوكقهتب_ميساج_ونيسكاب": "aiocqhttp.message.unescape",
    "يوكقهتب_ميساج_يسكاب": "aiocqhttp.message.escape",
    "يوكقهتب_وتيلس_تزامن_انتظار": "aiocqhttp.utils.sync_wait",
    "يوكقهتب_وتيلس_شغّل_اسينك_فونكس": "aiocqhttp.utils.run_async_funcs",
    "يوكقهتب_وتيلس_ينسور_اسينك": "aiocqhttp.utils.ensure_async",
    "يوكقهتب_يفينت_يفينت": "aiocqhttp.event.Event",
    "يوكقهتب_يفينت_يفينت_فروم_بيلود": "aiocqhttp.event.Event.from_payload",
    "يوكقهتب_يكسيبتيونس_ابي_خطأ": "aiocqhttp.exceptions.ApiError",
    "يوكقهتب_يكسيبتيونس_ابي_نوت_افيلابل": "aiocqhttp.exceptions.ApiNotAvailable",
    "يوكقهتب_يكسيبتيونس_اكتيون_فيليد": "aiocqhttp.exceptions.ActionFailed",
    "يوكقهتب_يكسيبتيونس_تيمينج_خطأ": "aiocqhttp.exceptions.TimingError",
    "يوكقهتب_يكسيبتيونس_خطأ": "aiocqhttp.exceptions.Error",
    "يوكقهتب_يكسيبتيونس_نيتورك_خطأ": "aiocqhttp.exceptions.NetworkError",
    "يوكقهتب_يكسيبتيونس_هتب_فيليد": "aiocqhttp.exceptions.HttpFailed",
}

AIOCQHTTP_CONSTS = {
    "يوكقهتب_تيبينج_TYPE_تشيكينج": "aiocqhttp.typing.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiocqhttp', 'aiocqhttp.api', 'aiocqhttp.api_impl', 'aiocqhttp.bus', 'aiocqhttp.event', 'aiocqhttp.exceptions', 'aiocqhttp.message', 'aiocqhttp.typing', 'aiocqhttp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiocqhttp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOCQHTTP_HELP = [
    "# aiocqhttp - مكتبة aiocqhttp للغة APL",
]

_AIOCQHTTP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiocqhttp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOCQHTTP_CONSTS:
        return AIOCQHTTP_CONSTS[word]
    if word in AIOCQHTTP_FUNCS:
        return AIOCQHTTP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOCQHTTP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOCQHTTP_TOKEN.sub(_aiocqhttp_replace, text)
