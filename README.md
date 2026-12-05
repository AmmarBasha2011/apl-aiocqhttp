# مكتبة aiocqhttp للغة APL

مكتبة aiocqhttp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiocqhttp`.

## التثبيت

```
عمار مكتبة تحميل aiocqhttp
```

أو من داخل مشروعك:

```apl
استورد aiocqhttp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiocqhttp`، فلازم تكون متسطبة:

```
pip install aiocqhttp
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 93، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوكقهتب_CQ_هتب` | `aiocqhttp.CQHttp` | دالة |
| `يوكقهتب_CQ_هتب_استدعاء_اكتيون` | `aiocqhttp.CQHttp.call_action` | دالة |
| `يوكقهتب_CQ_هتب_سوبسكريب` | `aiocqhttp.CQHttp.subscribe` | دالة |
| `يوكقهتب_CQ_هتب_سيند` | `aiocqhttp.CQHttp.send` | دالة |
| `يوكقهتب_CQ_هتب_شغّل` | `aiocqhttp.CQHttp.run` | دالة |
| `يوكقهتب_CQ_هتب_شغّل_تاسك` | `aiocqhttp.CQHttp.run_task` | دالة |
| `يوكقهتب_CQ_هتب_عند` | `aiocqhttp.CQHttp.on` | دالة |
| `يوكقهتب_CQ_هتب_عند_ريكويست` | `aiocqhttp.CQHttp.on_request` | دالة |
| `يوكقهتب_CQ_هتب_عند_ستارتوب` | `aiocqhttp.CQHttp.on_startup` | دالة |
| `يوكقهتب_CQ_هتب_عند_ميتا_يفينت` | `aiocqhttp.CQHttp.on_meta_event` | دالة |
| `يوكقهتب_CQ_هتب_عند_ميساج` | `aiocqhttp.CQHttp.on_message` | دالة |
| `يوكقهتب_CQ_هتب_عند_نوتيك` | `aiocqhttp.CQHttp.on_notice` | دالة |
| `يوكقهتب_CQ_هتب_عند_ويبسوكيت_كونيكتيون` | `aiocqhttp.CQHttp.on_websocket_connection` | دالة |
| `يوكقهتب_CQ_هتب_قبل` | `aiocqhttp.CQHttp.before` | دالة |
| `يوكقهتب_CQ_هتب_قبل_ريكويست` | `aiocqhttp.CQHttp.before_request` | دالة |
| `يوكقهتب_CQ_هتب_قبل_سيندينج` | `aiocqhttp.CQHttp.before_sending` | دالة |
| `يوكقهتب_CQ_هتب_قبل_ميتا_يفينت` | `aiocqhttp.CQHttp.before_meta_event` | دالة |
| `يوكقهتب_CQ_هتب_قبل_ميساج` | `aiocqhttp.CQHttp.before_message` | دالة |
| `يوكقهتب_CQ_هتب_قبل_نوتيك` | `aiocqhttp.CQHttp.before_notice` | دالة |
| `يوكقهتب_CQ_هتب_هوك_قبل` | `aiocqhttp.CQHttp.hook_before` | دالة |
| `يوكقهتب_CQ_هتب_ونسوبسكريب` | `aiocqhttp.CQHttp.unsubscribe` | دالة |
| `يوكقهتب_CQ_هتب_ونهوك_قبل` | `aiocqhttp.CQHttp.unhook_before` | دالة |
| `يوكقهتب_ابي_ابي` | `aiocqhttp.api.Api` | دالة |
| `يوكقهتب_ابي_ابي_استدعاء_اكتيون` | `aiocqhttp.api.Api.call_action` | دالة |
| `يوكقهتب_ابي_اسينك_ابي` | `aiocqhttp.api.AsyncApi` | دالة |
| `يوكقهتب_ابي_اسينك_ابي_استدعاء_اكتيون` | `aiocqhttp.api.AsyncApi.call_action` | دالة |
| `يوكقهتب_ابي_تزامن_ابي` | `aiocqhttp.api.SyncApi` | دالة |
| `يوكقهتب_ابي_تزامن_ابي_استدعاء_اكتيون` | `aiocqhttp.api.SyncApi.call_action` | دالة |
| `يوكقهتب_ابي_يمبل_تزامن_غلاف_ابي` | `aiocqhttp.api_impl.SyncWrapperApi` | دالة |
| `يوكقهتب_ابي_يمبل_تزامن_غلاف_ابي_استدعاء_اكتيون` | `aiocqhttp.api_impl.SyncWrapperApi.call_action` | دالة |
| `يوكقهتب_ابي_يمبل_كسول_ابي` | `aiocqhttp.api_impl.LazyApi` | دالة |
| `يوكقهتب_ابي_يمبل_كسول_ابي_استدعاء_اكتيون` | `aiocqhttp.api_impl.LazyApi.call_action` | دالة |
| `يوكقهتب_ابي_يمبل_نتيجة_ستور` | `aiocqhttp.api_impl.ResultStore` | دالة |
| `يوكقهتب_ابي_يمبل_نتيجة_ستور_أضف` | `aiocqhttp.api_impl.ResultStore.add` | دالة |
| `يوكقهتب_ابي_يمبل_نتيجة_ستور_فيتش` | `aiocqhttp.api_impl.ResultStore.fetch` | دالة |
| `يوكقهتب_ابي_يمبل_هتب_ابي` | `aiocqhttp.api_impl.HttpApi` | دالة |
| `يوكقهتب_ابي_يمبل_هتب_ابي_استدعاء_اكتيون` | `aiocqhttp.api_impl.HttpApi.call_action` | دالة |
| `يوكقهتب_ابي_يمبل_ونيفيد_ابي` | `aiocqhttp.api_impl.UnifiedApi` | دالة |
| `يوكقهتب_ابي_يمبل_ونيفيد_ابي_استدعاء_اكتيون` | `aiocqhttp.api_impl.UnifiedApi.call_action` | دالة |
| `يوكقهتب_ابي_يمبل_ويب_سوكيت_اعكس_ابي` | `aiocqhttp.api_impl.WebSocketReverseApi` | دالة |
| `يوكقهتب_ابي_يمبل_ويب_سوكيت_اعكس_ابي_استدعاء_اكتيون` | `aiocqhttp.api_impl.WebSocketReverseApi.call_action` | دالة |
| `يوكقهتب_بوس_يفينت_بوس` | `aiocqhttp.bus.EventBus` | دالة |
| `يوكقهتب_بوس_يفينت_بوس_سوبسكريب` | `aiocqhttp.bus.EventBus.subscribe` | دالة |
| `يوكقهتب_بوس_يفينت_بوس_عند` | `aiocqhttp.bus.EventBus.on` | دالة |
| `يوكقهتب_بوس_يفينت_بوس_قبل` | `aiocqhttp.bus.EventBus.before` | دالة |
| `يوكقهتب_بوس_يفينت_بوس_هوك_قبل` | `aiocqhttp.bus.EventBus.hook_before` | دالة |
| `يوكقهتب_بوس_يفينت_بوس_ونسوبسكريب` | `aiocqhttp.bus.EventBus.unsubscribe` | دالة |
| `يوكقهتب_بوس_يفينت_بوس_ونهوك_قبل` | `aiocqhttp.bus.EventBus.unhook_before` | دالة |
| `يوكقهتب_بوس_يفينت_بوس_يميت` | `aiocqhttp.bus.EventBus.emit` | دالة |
| `يوكقهتب_ميساج_ميساج` | `aiocqhttp.message.Message` | دالة |
| `يوكقهتب_ميساج_ميساج_ألحق` | `aiocqhttp.message.Message.append` | دالة |
| `يوكقهتب_ميساج_ميساج_ريدوك` | `aiocqhttp.message.Message.reduce` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت` | `aiocqhttp.message.MessageSegment` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_انونيماوس` | `aiocqhttp.message.MessageSegment.anonymous` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_بوك` | `aiocqhttp.message.MessageSegment.poke` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_جسون` | `aiocqhttp.message.MessageSegment.json` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_ديك` | `aiocqhttp.message.MessageSegment.dice` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_ربس` | `aiocqhttp.message.MessageSegment.rps` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_ريبلي` | `aiocqhttp.message.MessageSegment.reply` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_ريكورد` | `aiocqhttp.message.MessageSegment.record` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_شار` | `aiocqhttp.message.MessageSegment.share` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_شاك` | `aiocqhttp.message.MessageSegment.shake` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_عند` | `aiocqhttp.message.MessageSegment.at` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_فاك` | `aiocqhttp.message.MessageSegment.face` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_فوروارد` | `aiocqhttp.message.MessageSegment.forward` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_فيديو` | `aiocqhttp.message.MessageSegment.video` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_كسمل` | `aiocqhttp.message.MessageSegment.xml` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_كونتاكت_جمّع` | `aiocqhttp.message.MessageSegment.contact_group` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_كونتاكت_وسير` | `aiocqhttp.message.MessageSegment.contact_user` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_لوكاتيون` | `aiocqhttp.message.MessageSegment.location` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_موسيك` | `aiocqhttp.message.MessageSegment.music` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_موسيك_كوستوم` | `aiocqhttp.message.MessageSegment.music_custom` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_نص` | `aiocqhttp.message.MessageSegment.text` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_نود` | `aiocqhttp.message.MessageSegment.node` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_نود_كوستوم` | `aiocqhttp.message.MessageSegment.node_custom` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_يماج` | `aiocqhttp.message.MessageSegment.image` | دالة |
| `يوكقهتب_ميساج_ميساج_سيجمينت_يموجي` | `aiocqhttp.message.MessageSegment.emoji` | دالة |
| `يوكقهتب_ميساج_ميساج_مدّد` | `aiocqhttp.message.Message.extend` | دالة |
| `يوكقهتب_ميساج_ميساج_يكستراكت_بلين_نص` | `aiocqhttp.message.Message.extract_plain_text` | دالة |
| `يوكقهتب_ميساج_ونيسكاب` | `aiocqhttp.message.unescape` | دالة |
| `يوكقهتب_ميساج_يسكاب` | `aiocqhttp.message.escape` | دالة |
| `يوكقهتب_وتيلس_تزامن_انتظار` | `aiocqhttp.utils.sync_wait` | دالة |
| `يوكقهتب_وتيلس_شغّل_اسينك_فونكس` | `aiocqhttp.utils.run_async_funcs` | دالة |
| `يوكقهتب_وتيلس_ينسور_اسينك` | `aiocqhttp.utils.ensure_async` | دالة |
| `يوكقهتب_يفينت_يفينت` | `aiocqhttp.event.Event` | دالة |
| `يوكقهتب_يفينت_يفينت_فروم_بيلود` | `aiocqhttp.event.Event.from_payload` | دالة |
| `يوكقهتب_يكسيبتيونس_ابي_خطأ` | `aiocqhttp.exceptions.ApiError` | دالة |
| `يوكقهتب_يكسيبتيونس_ابي_نوت_افيلابل` | `aiocqhttp.exceptions.ApiNotAvailable` | دالة |
| `يوكقهتب_يكسيبتيونس_اكتيون_فيليد` | `aiocqhttp.exceptions.ActionFailed` | دالة |
| `يوكقهتب_يكسيبتيونس_تيمينج_خطأ` | `aiocqhttp.exceptions.TimingError` | دالة |
| `يوكقهتب_يكسيبتيونس_خطأ` | `aiocqhttp.exceptions.Error` | دالة |
| `يوكقهتب_يكسيبتيونس_نيتورك_خطأ` | `aiocqhttp.exceptions.NetworkError` | دالة |
| `يوكقهتب_يكسيبتيونس_هتب_فيليد` | `aiocqhttp.exceptions.HttpFailed` | دالة |
| `يوكقهتب_تيبينج_TYPE_تشيكينج` | `aiocqhttp.typing.TYPE_CHECKING` | ثابت |
