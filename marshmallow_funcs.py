"""مولّد تلقائياً — مكتبة marshmallow لـ APL.

مكتبة marshmallow — تسلسل وتحقق الكائنات للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية marshmallow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARSHMALLOW_FUNCS = {
    "مارشمالو_أساس_ستشيما_ABC": "marshmallow.base.SchemaABC",
    "مارشمالو_أساس_ستشيما_ABC_حمّل": "marshmallow.base.SchemaABC.load",
    "مارشمالو_أساس_ستشيما_ABC_دومبس": "marshmallow.base.SchemaABC.dumps",
    "مارشمالو_أساس_ستشيما_ABC_فرّغ": "marshmallow.base.SchemaABC.dump",
    "مارشمالو_أساس_ستشيما_ABC_لودس": "marshmallow.base.SchemaABC.loads",
    "مارشمالو_أساس_فيلد_ABC": "marshmallow.base.FieldABC",
    "مارشمالو_أساس_فيلد_ABC_ديسيرياليز": "marshmallow.base.FieldABC.deserialize",
    "مارشمالو_أساس_فيلد_ABC_سيرياليز": "marshmallow.base.FieldABC.serialize",
    "مارشمالو_أنواع_ريندير_مودول": "marshmallow.types.RenderModule",
    "مارشمالو_أنواع_ريندير_مودول_دومبس": "marshmallow.types.RenderModule.dumps",
    "مارشمالو_أنواع_ريندير_مودول_لودس": "marshmallow.types.RenderModule.loads",
    "مارشمالو_أنواع_ستشيما_فاليداتور": "marshmallow.types.SchemaValidator",
    "مارشمالو_خطأ_ستور_انسخ_كونتينيرس": "marshmallow.error_store.copy_containers",
    "مارشمالو_خطأ_ستور_خطأ_ستور": "marshmallow.error_store.ErrorStore",
    "مارشمالو_خطأ_ستور_خطأ_ستور_ستور_خطأ": "marshmallow.error_store.ErrorStore.store_error",
    "مارشمالو_خطأ_ستور_ميرج_يرورس": "marshmallow.error_store.merge_errors",
    "مارشمالو_ديكوراتورس_بر_حمّل": "marshmallow.decorators.pre_load",
    "مارشمالو_ديكوراتورس_بر_فرّغ": "marshmallow.decorators.pre_dump",
    "مارشمالو_ديكوراتورس_بوست_حمّل": "marshmallow.decorators.post_load",
    "مارشمالو_ديكوراتورس_بوست_فرّغ": "marshmallow.decorators.post_dump",
    "مارشمالو_ديكوراتورس_ضبط_هوك": "marshmallow.decorators.set_hook",
    "مارشمالو_ديكوراتورس_فاليداتيس": "marshmallow.decorators.validates",
    "مارشمالو_ديكوراتورس_فاليداتيس_ستشيما": "marshmallow.decorators.validates_schema",
    "مارشمالو_ديكوراتورس_مارشمالو_هوك": "marshmallow.decorators.MarshmallowHook",
    "مارشمالو_ستشيما_ستشيما": "marshmallow.schema.Schema",
    "مارشمالو_ستشيما_ستشيما_جلب_اتريبوت": "marshmallow.schema.Schema.get_attribute",
    "مارشمالو_ستشيما_ستشيما_حمّل": "marshmallow.schema.Schema.load",
    "مارشمالو_ستشيما_ستشيما_دومبس": "marshmallow.schema.Schema.dumps",
    "مارشمالو_ستشيما_ستشيما_عند_بيند_فيلد": "marshmallow.schema.Schema.on_bind_field",
    "مارشمالو_ستشيما_ستشيما_فاليدات": "marshmallow.schema.Schema.validate",
    "مارشمالو_ستشيما_ستشيما_فروم_قاموس": "marshmallow.schema.Schema.from_dict",
    "مارشمالو_ستشيما_ستشيما_فرّغ": "marshmallow.schema.Schema.dump",
    "مارشمالو_ستشيما_ستشيما_لودس": "marshmallow.schema.Schema.loads",
    "مارشمالو_ستشيما_ستشيما_ميتا": "marshmallow.schema.SchemaMeta",
    "مارشمالو_ستشيما_ستشيما_ميتا_جلب_ديكلاريد_فيلدس": "marshmallow.schema.SchemaMeta.get_declared_fields",
    "مارشمالو_ستشيما_ستشيما_ميتا_ريسولف_هوكس": "marshmallow.schema.SchemaMeta.resolve_hooks",
    "مارشمالو_ستشيما_ستشيما_هاندل_خطأ": "marshmallow.schema.Schema.handle_error",
    "مارشمالو_ستشيما_ستشيما_وبتس": "marshmallow.schema.SchemaOpts",
    "مارشمالو_فاليدات_URL": "marshmallow.validate.URL",
    "مارشمالو_فاليدات_اند": "marshmallow.validate.And",
    "مارشمالو_فاليدات_ريجيكسب": "marshmallow.validate.Regexp",
    "مارشمالو_فاليدات_طول": "marshmallow.validate.Length",
    "مارشمالو_فاليدات_فاليداتور": "marshmallow.validate.Validator",
    "مارشمالو_فاليدات_لاشيء_من": "marshmallow.validate.NoneOf",
    "مارشمالو_فاليدات_محمول": "marshmallow.validate.Predicate",
    "مارشمالو_فاليدات_مدى": "marshmallow.validate.Range",
    "مارشمالو_فاليدات_واحد_من": "marshmallow.validate.OneOf",
    "مارشمالو_فاليدات_واحد_من_خيارات": "marshmallow.validate.OneOf.options",
    "مارشمالو_فاليدات_يحتوي_فقط": "marshmallow.validate.ContainsOnly",
    "مارشمالو_فاليدات_يحتوي_لاشيء_من": "marshmallow.validate.ContainsNoneOf",
    "مارشمالو_فاليدات_يكوال": "marshmallow.validate.Equal",
    "مارشمالو_فاليدات_يميل": "marshmallow.validate.Email",
    "مارشمالو_فيلدس_IP": "marshmallow.fields.IP",
    "مارشمالو_فيلدس_IP_ينتيرفاك": "marshmallow.fields.IPInterface",
    "مارشمالو_فيلدس_I_بف_4": "marshmallow.fields.IPv4",
    "مارشمالو_فيلدس_I_بف_4_ينتيرفاك": "marshmallow.fields.IPv4Interface",
    "مارشمالو_فيلدس_I_بف_6": "marshmallow.fields.IPv6",
    "مارشمالو_فيلدس_I_بف_6_ينتيرفاك": "marshmallow.fields.IPv6Interface",
    "مارشمالو_فيلدس_UUID": "marshmallow.fields.UUID",
    "مارشمالو_فيلدس_اوار_تاريخ_وقت": "marshmallow.fields.AwareDateTime",
    "مارشمالو_فيلدس_بلوك": "marshmallow.fields.Pluck",
    "مارشمالو_فيلدس_بولين": "marshmallow.fields.Boolean",
    "مارشمالو_فيلدس_تاريخ": "marshmallow.fields.Date",
    "مارشمالو_فيلدس_تاريخ_ووقت": "marshmallow.fields.DateTime",
    "مارشمالو_فيلدس_ديسيمال": "marshmallow.fields.Decimal",
    "مارشمالو_فيلدس_راو": "marshmallow.fields.Raw",
    "مارشمالو_فيلدس_رقم": "marshmallow.fields.Number",
    "مارشمالو_فيلدس_صف": "marshmallow.fields.Tuple",
    "مارشمالو_فيلدس_عشري": "marshmallow.fields.Float",
    "مارشمالو_فيلدس_فرق_زمني": "marshmallow.fields.TimeDelta",
    "مارشمالو_فيلدس_فونكتيون": "marshmallow.fields.Function",
    "مارشمالو_فيلدس_فيلد": "marshmallow.fields.Field",
    "مارشمالو_فيلدس_فيلد_جلب_قيمة": "marshmallow.fields.Field.get_value",
    "مارشمالو_فيلدس_فيلد_ديسيرياليز": "marshmallow.fields.Field.deserialize",
    "مارشمالو_فيلدس_فيلد_سيرياليز": "marshmallow.fields.Field.serialize",
    "مارشمالو_فيلدس_فيلد_فيل": "marshmallow.fields.Field.fail",
    "مارشمالو_فيلدس_فيلد_ماك_خطأ": "marshmallow.fields.Field.make_error",
    "مارشمالو_فيلدس_قائمة": "marshmallow.fields.List",
    "مارشمالو_فيلدس_قاموس": "marshmallow.fields.Dict",
    "مارشمالو_فيلدس_كونستانت": "marshmallow.fields.Constant",
    "مارشمالو_فيلدس_مابينج": "marshmallow.fields.Mapping",
    "مارشمالو_فيلدس_ميثود": "marshmallow.fields.Method",
    "مارشمالو_فيلدس_نص": "marshmallow.fields.String",
    "مارشمالو_فيلدس_نيستيد": "marshmallow.fields.Nested",
    "مارشمالو_فيلدس_نيف_تاريخ_وقت": "marshmallow.fields.NaiveDateTime",
    "مارشمالو_فيلدس_ورل": "marshmallow.fields.Url",
    "مارشمالو_فيلدس_وقت": "marshmallow.fields.Time",
    "مارشمالو_فيلدس_يميل": "marshmallow.fields.Email",
    "مارشمالو_فيلدس_ينتيجير": "marshmallow.fields.Integer",
    "مارشمالو_فيلدس_ينفيريد": "marshmallow.fields.Inferred",
    "مارشمالو_فيلدس_ينوم": "marshmallow.fields.Enum",
    "مارشمالو_كلاس_ريجيستري_جلب_كلاس": "marshmallow.class_registry.get_class",
    "مارشمالو_كلاس_ريجيستري_ريجيستير": "marshmallow.class_registry.register",
    "مارشمالو_وارنينجس_تشانجيد_ين_مارشمالو_4_وارنينج": "marshmallow.warnings.ChangedInMarshmallow4Warning",
    "مارشمالو_وارنينجس_ريموفيد_ين_مارشمالو_4_وارنينج": "marshmallow.warnings.RemovedInMarshmallow4Warning",
    "مارشمالو_وارنينجس_مارشمالو_4_وارنينج": "marshmallow.warnings.Marshmallow4Warning",
    "مارشمالو_وتيلس_إلى_يسو_تاريخ": "marshmallow.utils.to_iso_date",
    "مارشمالو_وتيلس_إلى_يسو_وقت": "marshmallow.utils.to_iso_time",
    "مارشمالو_وتيلس_برينت": "marshmallow.utils.pprint",
    "مارشمالو_وتيلس_بلوك": "marshmallow.utils.pluck",
    "مارشمالو_وتيلس_تيميستامب": "marshmallow.utils.timestamp",
    "مارشمالو_وتيلس_تيميستامب_مس": "marshmallow.utils.timestamp_ms",
    "مارشمالو_وتيلس_جلب_ثابت_تيميزون": "marshmallow.utils.get_fixed_timezone",
    "مارشمالو_وتيلس_جلب_فونك_ارجس": "marshmallow.utils.get_func_args",
    "مارشمالو_وتيلس_جلب_قيمة": "marshmallow.utils.get_value",
    "مارشمالو_وتيلس_رفكفورمات": "marshmallow.utils.rfcformat",
    "مارشمالو_وتيلس_ريسولف_فيلد_ينستانك": "marshmallow.utils.resolve_field_instance",
    "مارشمالو_وتيلس_ضبط_قيمة": "marshmallow.utils.set_value",
    "مارشمالو_وتيلس_فاليدات_ونكنون_باراميتير_قيمة": "marshmallow.utils.validate_unknown_parameter_value",
    "مارشمالو_وتيلس_فرق_زمني_إلى_ميكروسيكوندس": "marshmallow.utils.timedelta_to_microseconds",
    "مارشمالو_وتيلس_فروم_تيميستامب": "marshmallow.utils.from_timestamp",
    "مارشمالو_وتيلس_فروم_تيميستامب_مس": "marshmallow.utils.from_timestamp_ms",
    "مارشمالو_وتيلس_فروم_رفك": "marshmallow.utils.from_rfc",
    "مارشمالو_وتيلس_فروم_يسو_تاريخ": "marshmallow.utils.from_iso_date",
    "مارشمالو_وتيلس_فروم_يسو_تاريخ_ووقت": "marshmallow.utils.from_iso_datetime",
    "مارشمالو_وتيلس_فروم_يسو_وقت": "marshmallow.utils.from_iso_time",
    "مارشمالو_وتيلس_كالابل_ور_ريس": "marshmallow.utils.callable_or_raise",
    "مارشمالو_وتيلس_هل_اوار": "marshmallow.utils.is_aware",
    "مارشمالو_وتيلس_هل_جينيراتور": "marshmallow.utils.is_generator",
    "مارشمالو_وتيلس_هل_كوليكتيون": "marshmallow.utils.is_collection",
    "مارشمالو_وتيلس_هل_كيد_صف": "marshmallow.utils.is_keyed_tuple",
    "مارشمالو_وتيلس_هل_يتيرابل_بوت_نوت_نص": "marshmallow.utils.is_iterable_but_not_string",
    "مارشمالو_وتيلس_هل_ينستانك_ور_سوبكلاس": "marshmallow.utils.is_instance_or_subclass",
    "مارشمالو_وتيلس_يسوفورمات": "marshmallow.utils.isoformat",
    "مارشمالو_وتيلس_ينسور_نص_نوع": "marshmallow.utils.ensure_text_type",
    "مارشمالو_ورديريدسيت_ورديريد_ضبط": "marshmallow.orderedset.OrderedSet",
    "مارشمالو_ورديريدسيت_ورديريد_ضبط_أضف": "marshmallow.orderedset.OrderedSet.add",
    "مارشمالو_ورديريدسيت_ورديريد_ضبط_اسحب": "marshmallow.orderedset.OrderedSet.pop",
    "مارشمالو_ورديريدسيت_ورديريد_ضبط_تجاهل": "marshmallow.orderedset.OrderedSet.discard",
    "مارشمالو_يكسيبتيونس_ريجيستري_خطأ": "marshmallow.exceptions.RegistryError",
    "مارشمالو_يكسيبتيونس_فاليداتيون_خطأ": "marshmallow.exceptions.ValidationError",
    "مارشمالو_يكسيبتيونس_فاليداتيون_خطأ_نورماليزيد_ميساجيس": "marshmallow.exceptions.ValidationError.normalized_messages",
    "مارشمالو_يكسيبتيونس_فيلد_ينستانك_ريسولوتيون_خطأ": "marshmallow.exceptions.FieldInstanceResolutionError",
    "مارشمالو_يكسيبتيونس_مارشمالو_خطأ": "marshmallow.exceptions.MarshmallowError",
    "مارشمالو_يكسيبتيونس_نص_نوت_كوليكتيون_خطأ": "marshmallow.exceptions.StringNotCollectionError",
}

MARSHMALLOW_CONSTS = {
    "مارشمالو_RAISE": "marshmallow.RAISE",
    "مارشمالو_استثناء": "marshmallow.EXCLUDE",
    "مارشمالو_تضمين": "marshmallow.INCLUDE",
    "مارشمالو_خطأ_ستور_ستشيما": "marshmallow.error_store.SCHEMA",
    "مارشمالو_ديكوراتورس_POST_DUMP": "marshmallow.decorators.POST_DUMP",
    "مارشمالو_ديكوراتورس_POST_LOAD": "marshmallow.decorators.POST_LOAD",
    "مارشمالو_ديكوراتورس_PRE_DUMP": "marshmallow.decorators.PRE_DUMP",
    "مارشمالو_ديكوراتورس_PRE_LOAD": "marshmallow.decorators.PRE_LOAD",
    "مارشمالو_ديكوراتورس_فاليداتيس_2": "marshmallow.decorators.VALIDATES",
    "مارشمالو_ديكوراتورس_فاليداتيس_ستشيما_2": "marshmallow.decorators.VALIDATES_SCHEMA",
    "مارشمالو_ستشيما_POST_DUMP": "marshmallow.schema.POST_DUMP",
    "مارشمالو_ستشيما_POST_LOAD": "marshmallow.schema.POST_LOAD",
    "مارشمالو_ستشيما_PRE_DUMP": "marshmallow.schema.PRE_DUMP",
    "مارشمالو_ستشيما_PRE_LOAD": "marshmallow.schema.PRE_LOAD",
    "مارشمالو_ستشيما_RAISE": "marshmallow.schema.RAISE",
    "مارشمالو_ستشيما_استثناء": "marshmallow.schema.EXCLUDE",
    "مارشمالو_ستشيما_تضمين": "marshmallow.schema.INCLUDE",
    "مارشمالو_ستشيما_ستشيما_2": "marshmallow.schema.SCHEMA",
    "مارشمالو_ستشيما_فاليداتيس": "marshmallow.schema.VALIDATES",
    "مارشمالو_ستشيما_فاليداتيس_ستشيما": "marshmallow.schema.VALIDATES_SCHEMA",
    "مارشمالو_فيلدس_اوار_تاريخ_وقت_اوارينيس": "marshmallow.fields.AwareDateTime.AWARENESS",
    "مارشمالو_فيلدس_تاريخ_OBJ_TYPE": "marshmallow.fields.Date.OBJ_TYPE",
    "مارشمالو_فيلدس_تاريخ_افتراضي_فورمات": "marshmallow.fields.Date.DEFAULT_FORMAT",
    "مارشمالو_فيلدس_تاريخ_ستشيما_OPTS_VAR_NAME": "marshmallow.fields.Date.SCHEMA_OPTS_VAR_NAME",
    "مارشمالو_فيلدس_تاريخ_ووقت_OBJ_TYPE": "marshmallow.fields.DateTime.OBJ_TYPE",
    "مارشمالو_فيلدس_تاريخ_ووقت_افتراضي_فورمات": "marshmallow.fields.DateTime.DEFAULT_FORMAT",
    "مارشمالو_فيلدس_تاريخ_ووقت_ستشيما_OPTS_VAR_NAME": "marshmallow.fields.DateTime.SCHEMA_OPTS_VAR_NAME",
    "مارشمالو_فيلدس_فرق_زمني_DAYS": "marshmallow.fields.TimeDelta.DAYS",
    "مارشمالو_فيلدس_فرق_زمني_HOURS": "marshmallow.fields.TimeDelta.HOURS",
    "مارشمالو_فيلدس_فرق_زمني_WEEKS": "marshmallow.fields.TimeDelta.WEEKS",
    "مارشمالو_فيلدس_فرق_زمني_ثوانٍ": "marshmallow.fields.TimeDelta.SECONDS",
    "مارشمالو_فيلدس_فرق_زمني_دقائق": "marshmallow.fields.TimeDelta.MINUTES",
    "مارشمالو_فيلدس_فرق_زمني_ميكروسيكوندس": "marshmallow.fields.TimeDelta.MICROSECONDS",
    "مارشمالو_فيلدس_فرق_زمني_ميليسيكوندس": "marshmallow.fields.TimeDelta.MILLISECONDS",
    "مارشمالو_فيلدس_نيف_تاريخ_وقت_اوارينيس": "marshmallow.fields.NaiveDateTime.AWARENESS",
    "مارشمالو_فيلدس_وقت_OBJ_TYPE": "marshmallow.fields.Time.OBJ_TYPE",
    "مارشمالو_فيلدس_وقت_افتراضي_فورمات": "marshmallow.fields.Time.DEFAULT_FORMAT",
    "مارشمالو_فيلدس_وقت_ستشيما_OPTS_VAR_NAME": "marshmallow.fields.Time.SCHEMA_OPTS_VAR_NAME",
    "مارشمالو_وتيلس_RAISE": "marshmallow.utils.RAISE",
    "مارشمالو_وتيلس_استثناء": "marshmallow.utils.EXCLUDE",
    "مارشمالو_وتيلس_تضمين": "marshmallow.utils.INCLUDE",
    "مارشمالو_يكسيبتيونس_ستشيما": "marshmallow.exceptions.SCHEMA",
}

IMPORT_MODULES = ['marshmallow', 'marshmallow.base', 'marshmallow.class_registry', 'marshmallow.decorators', 'marshmallow.error_store', 'marshmallow.exceptions', 'marshmallow.fields', 'marshmallow.orderedset', 'marshmallow.schema', 'marshmallow.types', 'marshmallow.utils', 'marshmallow.validate', 'marshmallow.warnings']
IMPORT_CHECK = r"(?<![\w.])(?:marshmallow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARSHMALLOW_HELP = [
    "# marshmallow - مكتبة marshmallow — تسلسل وتحقق الكائنات للغة APL",
]

_MARSHMALLOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _marshmallow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARSHMALLOW_CONSTS:
        return MARSHMALLOW_CONSTS[word]
    if word in MARSHMALLOW_FUNCS:
        return MARSHMALLOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARSHMALLOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARSHMALLOW_TOKEN.sub(_marshmallow_replace, text)
