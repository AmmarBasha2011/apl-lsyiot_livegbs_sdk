"""مولّد تلقائياً — مكتبة lsyiot_livegbs_sdk لـ APL.

مكتبة lsyiot_livegbs_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lsyiot_livegbs_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LSYIOT_LIVEGBS_SDK_FUNCS = {
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي": "lsyiot_livegbs_sdk.api.LiveGBSAPI",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_إيقاف_بليباك": "lsyiot_livegbs_sdk.api.LiveGBSAPI.stop_playback",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_إيقاف_تدفق": "lsyiot_livegbs_sdk.api.LiveGBSAPI.stop_stream",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_بتز_كونترول": "lsyiot_livegbs_sdk.api.LiveGBSAPI.ptz_control",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_بدء_بليباك": "lsyiot_livegbs_sdk.api.LiveGBSAPI.start_playback",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_بدء_تدفق": "lsyiot_livegbs_sdk.api.LiveGBSAPI.start_stream",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_بريسيت_كونترول": "lsyiot_livegbs_sdk.api.LiveGBSAPI.preset_control",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_تدفق_وسد": "lsyiot_livegbs_sdk.api.LiveGBSAPI.stream_osd",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_جلب_بليباك_تدفق_قائمة": "lsyiot_livegbs_sdk.api.LiveGBSAPI.get_playback_stream_list",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_جلب_بليباك_تدفق_معلومات": "lsyiot_livegbs_sdk.api.LiveGBSAPI.get_playback_stream_info",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_جلب_ديفيك_تشانيل_قائمة": "lsyiot_livegbs_sdk.api.LiveGBSAPI.get_device_channel_list",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_جلب_ديفيك_قائمة": "lsyiot_livegbs_sdk.api.LiveGBSAPI.get_device_list",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_جلب_ديفيك_معلومات": "lsyiot_livegbs_sdk.api.LiveGBSAPI.get_device_info",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_جلب_ديفيك_ونلين_إحصاءات": "lsyiot_livegbs_sdk.api.LiveGBSAPI.get_device_online_stats",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_جلب_ريكورد_قائمة": "lsyiot_livegbs_sdk.api.LiveGBSAPI.get_record_list",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_في_كونترول": "lsyiot_livegbs_sdk.api.LiveGBSAPI.fi_control",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_كونترول_بليباك": "lsyiot_livegbs_sdk.api.LiveGBSAPI.control_playback",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_لوجاوت": "lsyiot_livegbs_sdk.api.LiveGBSAPI.logout",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_لوجين": "lsyiot_livegbs_sdk.api.LiveGBSAPI.login",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_موديفي_باسورد": "lsyiot_livegbs_sdk.api.LiveGBSAPI.modify_password",
    "لسيوت_ليفيجبس_سدك_ابي_ليف_جبسابي_هوم_بوسيتيون_كونترول": "lsyiot_livegbs_sdk.api.LiveGBSAPI.home_position_control",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_FI_كونترول_ريسبونس": "lsyiot_livegbs_sdk.responses.FIControlResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_FI_كونترول_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.FIControlResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_PTZ_كونترول_ريسبونس": "lsyiot_livegbs_sdk.responses.PTZControlResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_PTZ_كونترول_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PTZControlResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بريسيت_كونترول_ريسبونس": "lsyiot_livegbs_sdk.responses.PresetControlResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بريسيت_كونترول_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PresetControlResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_إيقاف_ريسبونس": "lsyiot_livegbs_sdk.responses.PlaybackStopResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_إيقاف_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PlaybackStopResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_بدء_ريسبونس": "lsyiot_livegbs_sdk.responses.PlaybackStartResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_بدء_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PlaybackStartResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_تدفق": "lsyiot_livegbs_sdk.responses.PlaybackStream",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_تدفق_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PlaybackStream.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_تدفق_قائمة_ريسبونس": "lsyiot_livegbs_sdk.responses.PlaybackStreamListResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_تدفق_قائمة_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PlaybackStreamListResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_تدفق_معلومات_ريسبونس": "lsyiot_livegbs_sdk.responses.PlaybackStreamInfoResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_تدفق_معلومات_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PlaybackStreamInfoResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_كونترول_ريسبونس": "lsyiot_livegbs_sdk.responses.PlaybackControlResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_بليباك_كونترول_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.PlaybackControlResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_تدفق_OSD_ريسبونس": "lsyiot_livegbs_sdk.responses.StreamOSDResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_تدفق_OSD_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.StreamOSDResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_تدفق_إيقاف_ريسبونس": "lsyiot_livegbs_sdk.responses.StreamStopResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_تدفق_إيقاف_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.StreamStopResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_تدفق_بدء_ريسبونس": "lsyiot_livegbs_sdk.responses.StreamStartResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_تدفق_بدء_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.StreamStartResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك": "lsyiot_livegbs_sdk.responses.Device",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك_إلى_قاموس": "lsyiot_livegbs_sdk.responses.Device.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك_تشانيل": "lsyiot_livegbs_sdk.responses.DeviceChannel",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك_تشانيل_إلى_قاموس": "lsyiot_livegbs_sdk.responses.DeviceChannel.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك_تشانيل_قائمة_ريسبونس": "lsyiot_livegbs_sdk.responses.DeviceChannelListResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك_تشانيل_قائمة_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.DeviceChannelListResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك_قائمة_ريسبونس": "lsyiot_livegbs_sdk.responses.DeviceListResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ديفيك_قائمة_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.DeviceListResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ريكورد_عنصر": "lsyiot_livegbs_sdk.responses.RecordItem",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ريكورد_عنصر_إلى_قاموس": "lsyiot_livegbs_sdk.responses.RecordItem.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ريكورد_قائمة_ريسبونس": "lsyiot_livegbs_sdk.responses.RecordListResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ريكورد_قائمة_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.RecordListResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_لوجين_ريسبونس": "lsyiot_livegbs_sdk.responses.LoginResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_لوجين_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.LoginResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_موديفي_باسورد_ريسبونس": "lsyiot_livegbs_sdk.responses.ModifyPasswordResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_موديفي_باسورد_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.ModifyPasswordResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_هوم_بوسيتيون_كونترول_ريسبونس": "lsyiot_livegbs_sdk.responses.HomePositionControlResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_هوم_بوسيتيون_كونترول_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.HomePositionControlResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ونلين_إحصاءات_ريسبونس": "lsyiot_livegbs_sdk.responses.OnlineStatsResponse",
    "لسيوت_ليفيجبس_سدك_ريسبونسيس_ونلين_إحصاءات_ريسبونس_إلى_قاموس": "lsyiot_livegbs_sdk.responses.OnlineStatsResponse.to_dict",
    "لسيوت_ليفيجبس_سدك_يكسيبتيونس_ليف_GBS_بارس_خطأ": "lsyiot_livegbs_sdk.exceptions.LiveGBSParseError",
    "لسيوت_ليفيجبس_سدك_يكسيبتيونس_ليف_GBS_خطأ": "lsyiot_livegbs_sdk.exceptions.LiveGBSError",
    "لسيوت_ليفيجبس_سدك_يكسيبتيونس_ليف_GBS_نوت_فاوند_خطأ": "lsyiot_livegbs_sdk.exceptions.LiveGBSNotFoundError",
    "لسيوت_ليفيجبس_سدك_يكسيبتيونس_ليف_GBS_نيتورك_خطأ": "lsyiot_livegbs_sdk.exceptions.LiveGBSNetworkError",
    "لسيوت_ليفيجبس_سدك_يكسيبتيونس_ليف_GBS_وفلين_خطأ": "lsyiot_livegbs_sdk.exceptions.LiveGBSOfflineError",
    "لسيوت_ليفيجبس_سدك_يكسيبتيونس_ليف_جبسابي_خطأ": "lsyiot_livegbs_sdk.exceptions.LiveGBSAPIError",
}

LSYIOT_LIVEGBS_SDK_CONSTS = {
}

IMPORT_MODULES = ['lsyiot_livegbs_sdk', 'lsyiot_livegbs_sdk.api', 'lsyiot_livegbs_sdk.exceptions', 'lsyiot_livegbs_sdk.responses']
IMPORT_CHECK = r"(?<![\w.])(?:lsyiot_livegbs_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LSYIOT_LIVEGBS_SDK_HELP = [
    "# lsyiot_livegbs_sdk - مكتبة lsyiot_livegbs_sdk للغة APL",
]

_LSYIOT_LIVEGBS_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lsyiot_livegbs_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LSYIOT_LIVEGBS_SDK_CONSTS:
        return LSYIOT_LIVEGBS_SDK_CONSTS[word]
    if word in LSYIOT_LIVEGBS_SDK_FUNCS:
        return LSYIOT_LIVEGBS_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LSYIOT_LIVEGBS_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LSYIOT_LIVEGBS_SDK_TOKEN.sub(_lsyiot_livegbs_sdk_replace, text)
