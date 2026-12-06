"""مولّد تلقائياً — مكتبة kappa لـ APL.

مكتبة kappa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kappa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KAPPA_FUNCS = {
    "كابا_اوسكلينت_AWS_كلينت": "kappa.awsclient.AWSClient",
    "كابا_اوسكلينت_AWS_كلينت_استدعاء": "kappa.awsclient.AWSClient.call",
    "كابا_اوسكلينت_إنشاء_سيسيون": "kappa.awsclient.create_session",
    "كابا_اوسكلينت_إنشاء_كلينت": "kappa.awsclient.create_client",
    "كابا_بوليسي_بوليسي": "kappa.policy.Policy",
    "كابا_بوليسي_بوليسي_احذف": "kappa.policy.Policy.delete",
    "كابا_بوليسي_بوليسي_دوكومينت": "kappa.policy.Policy.document",
    "كابا_بوليسي_بوليسي_ديبلوي": "kappa.policy.Policy.deploy",
    "كابا_بوليسي_بوليسي_ستاتوس": "kappa.policy.Policy.status",
    "كابا_بوليسي_بوليسي_يكسيستس": "kappa.policy.Policy.exists",
    "كابا_رول_رول": "kappa.role.Role",
    "كابا_رول_رول_إنشاء": "kappa.role.Role.create",
    "كابا_رول_رول_احذف": "kappa.role.Role.delete",
    "كابا_رول_رول_ستاتوس": "kappa.role.Role.status",
    "كابا_رول_رول_يكسيستس": "kappa.role.Role.exists",
    "كابا_ريستابي_ريست_ابي": "kappa.restapi.RestApi",
    "كابا_ريستابي_ريست_ابي_أضف_بيرميسيون": "kappa.restapi.RestApi.add_permission",
    "كابا_ريستابي_ريست_ابي_إنشاء_ديبلويمينت": "kappa.restapi.RestApi.create_deployment",
    "كابا_ريستابي_ريست_ابي_إنشاء_ريساورك_مسار": "kappa.restapi.RestApi.create_resource_path",
    "كابا_ريستابي_ريست_ابي_إنشاء_ريستابي": "kappa.restapi.RestApi.create_restapi",
    "كابا_ريستابي_ريست_ابي_إنشاء_ميثود": "kappa.restapi.RestApi.create_method",
    "كابا_ريستابي_ريست_ابي_إنشاء_ميثودس": "kappa.restapi.RestApi.create_methods",
    "كابا_ريستابي_ريست_ابي_ابي_حدّث": "kappa.restapi.RestApi.api_update",
    "كابا_ريستابي_ريست_ابي_ابي_يكسيستس": "kappa.restapi.RestApi.api_exists",
    "كابا_ريستابي_ريست_ابي_احذف": "kappa.restapi.RestApi.delete",
    "كابا_ريستابي_ريست_ابي_جد_بارينت_ريساورك_يد": "kappa.restapi.RestApi.find_parent_resource_id",
    "كابا_ريستابي_ريست_ابي_ديبلوي": "kappa.restapi.RestApi.deploy",
    "كابا_ريستابي_ريست_ابي_ريساورك_حدّث": "kappa.restapi.RestApi.resource_update",
    "كابا_ريستابي_ريست_ابي_ريساورك_يكسيستس": "kappa.restapi.RestApi.resource_exists",
    "كابا_ريستابي_ريست_ابي_ستاتوس": "kappa.restapi.RestApi.status",
    "كابا_ريستابي_ريست_ابي_ميثود_يكسيستس": "kappa.restapi.RestApi.method_exists",
    "كابا_سجل_سجل": "kappa.log.Log",
    "كابا_سجل_سجل_احذف": "kappa.log.Log.delete",
    "كابا_سجل_سجل_ذيل": "kappa.log.Log.tail",
    "كابا_سجل_سجل_ستريمس": "kappa.log.Log.streams",
    "كابا_فونكتيون_فونكتيون": "kappa.function.Function",
    "كابا_فونكتيون_فونكتيون_أضف_بيرميسيون": "kappa.function.Function.add_permission",
    "كابا_فونكتيون_فونكتيون_أضف_بيرميسيونس": "kappa.function.Function.add_permissions",
    "كابا_فونكتيون_فونكتيون_إنشاء": "kappa.function.Function.create",
    "كابا_فونكتيون_فونكتيون_إنشاء_الياس": "kappa.function.Function.create_alias",
    "كابا_فونكتيون_فونكتيون_احذف": "kappa.function.Function.delete",
    "كابا_فونكتيون_فونكتيون_اضمم_لامبدا_فونكتيون": "kappa.function.Function.zip_lambda_function",
    "كابا_فونكتيون_فونكتيون_تاج": "kappa.function.Function.tag",
    "كابا_فونكتيون_فونكتيون_جد_لاتيست_فيرسيون": "kappa.function.Function.find_latest_version",
    "كابا_فونكتيون_فونكتيون_حدّث": "kappa.function.Function.update",
    "كابا_فونكتيون_فونكتيون_حدّث_الياس": "kappa.function.Function.update_alias",
    "كابا_فونكتيون_فونكتيون_حدّث_كونفيجوراتيون": "kappa.function.Function.update_configuration",
    "كابا_فونكتيون_فونكتيون_دريرون": "kappa.function.Function.dryrun",
    "كابا_فونكتيون_فونكتيون_ديبلوي": "kappa.function.Function.deploy",
    "كابا_فونكتيون_فونكتيون_ذيل": "kappa.function.Function.tail",
    "كابا_فونكتيون_فونكتيون_ستاتوس": "kappa.function.Function.status",
    "كابا_فونكتيون_فونكتيون_قائمة_الياسيس": "kappa.function.Function.list_aliases",
    "كابا_فونكتيون_فونكتيون_قائمة_فيرسيونس": "kappa.function.Function.list_versions",
    "كابا_فونكتيون_فونكتيون_يكسيستس": "kappa.function.Function.exists",
    "كابا_فونكتيون_فونكتيون_ينفوك": "kappa.function.Function.invoke",
    "كابا_فونكتيون_فونكتيون_ينفوك_اسينك": "kappa.function.Function.invoke_async",
    "كابا_كونتيكست_كونتيكست": "kappa.context.Context",
    "كابا_كونتيكست_كونتيكست_أضف_يفينت_ساورسيس": "kappa.context.Context.add_event_sources",
    "كابا_كونتيكست_كونتيكست_إنشاء": "kappa.context.Context.create",
    "كابا_كونتيكست_كونتيكست_احذف": "kappa.context.Context.delete",
    "كابا_كونتيكست_كونتيكست_تيست": "kappa.context.Context.test",
    "كابا_كونتيكست_كونتيكست_جلب_ذاكرة_مؤقتة_قيمة": "kappa.context.Context.get_cache_value",
    "كابا_كونتيكست_كونتيكست_حدّث_يفينت_ساورسيس": "kappa.context.Context.update_event_sources",
    "كابا_كونتيكست_كونتيكست_دريرون": "kappa.context.Context.dryrun",
    "كابا_كونتيكست_كونتيكست_ديبلوي": "kappa.context.Context.deploy",
    "كابا_كونتيكست_كونتيكست_ديبوج": "kappa.context.Context.debug",
    "كابا_كونتيكست_كونتيكست_ديسابل_يفينت_ساورسيس": "kappa.context.Context.disable_event_sources",
    "كابا_كونتيكست_كونتيكست_ذيل": "kappa.context.Context.tail",
    "كابا_كونتيكست_كونتيكست_ستاتوس": "kappa.context.Context.status",
    "كابا_كونتيكست_كونتيكست_ضبط_ذاكرة_مؤقتة_قيمة": "kappa.context.Context.set_cache_value",
    "كابا_كونتيكست_كونتيكست_ضبط_لوجير": "kappa.context.Context.set_logger",
    "كابا_كونتيكست_كونتيكست_قائمة_يفينت_ساورسيس": "kappa.context.Context.list_event_sources",
    "كابا_كونتيكست_كونتيكست_ونيت_تيستس": "kappa.context.Context.unit_tests",
    "كابا_كونتيكست_كونتيكست_ينابل_يفينت_ساورسيس": "kappa.context.Context.enable_event_sources",
    "كابا_كونتيكست_كونتيكست_ينفوك": "kappa.context.Context.invoke",
    "كابا_كونتيكست_كونتيكست_ينفوك_اسينك": "kappa.context.Context.invoke_async",
    "كابا_يفينت_ساورك_أساس_يفينت_ساورك": "kappa.event_source.base.EventSource",
    "كابا_يفينت_ساورك_دينامودب_تدفق_دينامو_DB_تدفق_يفينت_ساورك": "kappa.event_source.dynamodb_stream.DynamoDBStreamEventSource",
    "كابا_يفينت_ساورك_س_3_S_3_يفينت_ساورك": "kappa.event_source.s3.S3EventSource",
    "كابا_يفينت_ساورك_س_3_S_3_يفينت_ساورك_أضف": "kappa.event_source.s3.S3EventSource.add",
    "كابا_يفينت_ساورك_س_3_S_3_يفينت_ساورك_احذف": "kappa.event_source.s3.S3EventSource.remove",
    "كابا_يفينت_ساورك_س_3_S_3_يفينت_ساورك_حدّث": "kappa.event_source.s3.S3EventSource.update",
    "كابا_يفينت_ساورك_س_3_S_3_يفينت_ساورك_ديسابل": "kappa.event_source.s3.S3EventSource.disable",
    "كابا_يفينت_ساورك_س_3_S_3_يفينت_ساورك_ستاتوس": "kappa.event_source.s3.S3EventSource.status",
    "كابا_يفينت_ساورك_س_3_S_3_يفينت_ساورك_ينابل": "kappa.event_source.s3.S3EventSource.enable",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك": "kappa.event_source.sns.SNSEventSource",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك_أضف": "kappa.event_source.sns.SNSEventSource.add",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك_احذف": "kappa.event_source.sns.SNSEventSource.remove",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك_حدّث": "kappa.event_source.sns.SNSEventSource.update",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك_ديسابل": "kappa.event_source.sns.SNSEventSource.disable",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك_ستاتوس": "kappa.event_source.sns.SNSEventSource.status",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك_يكسيستس": "kappa.event_source.sns.SNSEventSource.exists",
    "كابا_يفينت_ساورك_سنس_SNS_يفينت_ساورك_ينابل": "kappa.event_source.sns.SNSEventSource.enable",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك": "kappa.event_source.cloudwatch.CloudWatchEventSource",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك_أضف": "kappa.event_source.cloudwatch.CloudWatchEventSource.add",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك_احذف": "kappa.event_source.cloudwatch.CloudWatchEventSource.remove",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك_جلب_رول": "kappa.event_source.cloudwatch.CloudWatchEventSource.get_rule",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك_حدّث": "kappa.event_source.cloudwatch.CloudWatchEventSource.update",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك_ديسابل": "kappa.event_source.cloudwatch.CloudWatchEventSource.disable",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك_ستاتوس": "kappa.event_source.cloudwatch.CloudWatchEventSource.status",
    "كابا_يفينت_ساورك_كلاودواتش_كلاود_واتش_يفينت_ساورك_ينابل": "kappa.event_source.cloudwatch.CloudWatchEventSource.enable",
    "كابا_يفينت_ساورك_كينيسيس_كينيسيس_يفينت_ساورك": "kappa.event_source.kinesis.KinesisEventSource",
    "كابا_يفينت_ساورك_كينيسيس_كينيسيس_يفينت_ساورك_أضف": "kappa.event_source.kinesis.KinesisEventSource.add",
    "كابا_يفينت_ساورك_كينيسيس_كينيسيس_يفينت_ساورك_احذف": "kappa.event_source.kinesis.KinesisEventSource.remove",
    "كابا_يفينت_ساورك_كينيسيس_كينيسيس_يفينت_ساورك_حدّث": "kappa.event_source.kinesis.KinesisEventSource.update",
    "كابا_يفينت_ساورك_كينيسيس_كينيسيس_يفينت_ساورك_ديسابل": "kappa.event_source.kinesis.KinesisEventSource.disable",
    "كابا_يفينت_ساورك_كينيسيس_كينيسيس_يفينت_ساورك_ستاتوس": "kappa.event_source.kinesis.KinesisEventSource.status",
    "كابا_يفينت_ساورك_كينيسيس_كينيسيس_يفينت_ساورك_ينابل": "kappa.event_source.kinesis.KinesisEventSource.enable",
}

KAPPA_CONSTS = {
}

IMPORT_MODULES = ['kappa', 'kappa.awsclient', 'kappa.context', 'kappa.event_source.base', 'kappa.event_source.cloudwatch', 'kappa.event_source.dynamodb_stream', 'kappa.event_source.kinesis', 'kappa.event_source.s3', 'kappa.event_source.sns', 'kappa.function', 'kappa.log', 'kappa.policy', 'kappa.restapi', 'kappa.role']
IMPORT_CHECK = r"(?<![\w.])(?:kappa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KAPPA_HELP = [
    "# kappa - مكتبة kappa للغة APL",
]

_KAPPA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kappa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KAPPA_CONSTS:
        return KAPPA_CONSTS[word]
    if word in KAPPA_FUNCS:
        return KAPPA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KAPPA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KAPPA_TOKEN.sub(_kappa_replace, text)
