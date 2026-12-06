# مكتبة marshmallow للغة APL

تسلسل وتحقق الكائنات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `marshmallow`.

## التثبيت

```
عمار مكتبة تحميل marshmallow
```

أو من داخل مشروعك:

```apl
استورد marshmallow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `marshmallow`، فلازم تكون متسطبة:

```
pip install marshmallow
```

## الكلمات اللي بتضيفها

**177 عنصراً عربياً** (الدوال: 135، الثوابت: 42).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مارشمالو_أساس_ستشيما_ABC` | `marshmallow.base.SchemaABC` | دالة |
| `مارشمالو_أساس_ستشيما_ABC_حمّل` | `marshmallow.base.SchemaABC.load` | دالة |
| `مارشمالو_أساس_ستشيما_ABC_دومبس` | `marshmallow.base.SchemaABC.dumps` | دالة |
| `مارشمالو_أساس_ستشيما_ABC_فرّغ` | `marshmallow.base.SchemaABC.dump` | دالة |
| `مارشمالو_أساس_ستشيما_ABC_لودس` | `marshmallow.base.SchemaABC.loads` | دالة |
| `مارشمالو_أساس_فيلد_ABC` | `marshmallow.base.FieldABC` | دالة |
| `مارشمالو_أساس_فيلد_ABC_ديسيرياليز` | `marshmallow.base.FieldABC.deserialize` | دالة |
| `مارشمالو_أساس_فيلد_ABC_سيرياليز` | `marshmallow.base.FieldABC.serialize` | دالة |
| `مارشمالو_أنواع_ريندير_مودول` | `marshmallow.types.RenderModule` | دالة |
| `مارشمالو_أنواع_ريندير_مودول_دومبس` | `marshmallow.types.RenderModule.dumps` | دالة |
| `مارشمالو_أنواع_ريندير_مودول_لودس` | `marshmallow.types.RenderModule.loads` | دالة |
| `مارشمالو_أنواع_ستشيما_فاليداتور` | `marshmallow.types.SchemaValidator` | دالة |
| `مارشمالو_خطأ_ستور_انسخ_كونتينيرس` | `marshmallow.error_store.copy_containers` | دالة |
| `مارشمالو_خطأ_ستور_خطأ_ستور` | `marshmallow.error_store.ErrorStore` | دالة |
| `مارشمالو_خطأ_ستور_خطأ_ستور_ستور_خطأ` | `marshmallow.error_store.ErrorStore.store_error` | دالة |
| `مارشمالو_خطأ_ستور_ميرج_يرورس` | `marshmallow.error_store.merge_errors` | دالة |
| `مارشمالو_ديكوراتورس_بر_حمّل` | `marshmallow.decorators.pre_load` | دالة |
| `مارشمالو_ديكوراتورس_بر_فرّغ` | `marshmallow.decorators.pre_dump` | دالة |
| `مارشمالو_ديكوراتورس_بوست_حمّل` | `marshmallow.decorators.post_load` | دالة |
| `مارشمالو_ديكوراتورس_بوست_فرّغ` | `marshmallow.decorators.post_dump` | دالة |
| `مارشمالو_ديكوراتورس_ضبط_هوك` | `marshmallow.decorators.set_hook` | دالة |
| `مارشمالو_ديكوراتورس_فاليداتيس` | `marshmallow.decorators.validates` | دالة |
| `مارشمالو_ديكوراتورس_فاليداتيس_ستشيما` | `marshmallow.decorators.validates_schema` | دالة |
| `مارشمالو_ديكوراتورس_مارشمالو_هوك` | `marshmallow.decorators.MarshmallowHook` | دالة |
| `مارشمالو_ستشيما_ستشيما` | `marshmallow.schema.Schema` | دالة |
| `مارشمالو_ستشيما_ستشيما_جلب_اتريبوت` | `marshmallow.schema.Schema.get_attribute` | دالة |
| `مارشمالو_ستشيما_ستشيما_حمّل` | `marshmallow.schema.Schema.load` | دالة |
| `مارشمالو_ستشيما_ستشيما_دومبس` | `marshmallow.schema.Schema.dumps` | دالة |
| `مارشمالو_ستشيما_ستشيما_عند_بيند_فيلد` | `marshmallow.schema.Schema.on_bind_field` | دالة |
| `مارشمالو_ستشيما_ستشيما_فاليدات` | `marshmallow.schema.Schema.validate` | دالة |
| `مارشمالو_ستشيما_ستشيما_فروم_قاموس` | `marshmallow.schema.Schema.from_dict` | دالة |
| `مارشمالو_ستشيما_ستشيما_فرّغ` | `marshmallow.schema.Schema.dump` | دالة |
| `مارشمالو_ستشيما_ستشيما_لودس` | `marshmallow.schema.Schema.loads` | دالة |
| `مارشمالو_ستشيما_ستشيما_ميتا` | `marshmallow.schema.SchemaMeta` | دالة |
| `مارشمالو_ستشيما_ستشيما_ميتا_جلب_ديكلاريد_فيلدس` | `marshmallow.schema.SchemaMeta.get_declared_fields` | دالة |
| `مارشمالو_ستشيما_ستشيما_ميتا_ريسولف_هوكس` | `marshmallow.schema.SchemaMeta.resolve_hooks` | دالة |
| `مارشمالو_ستشيما_ستشيما_هاندل_خطأ` | `marshmallow.schema.Schema.handle_error` | دالة |
| `مارشمالو_ستشيما_ستشيما_وبتس` | `marshmallow.schema.SchemaOpts` | دالة |
| `مارشمالو_فاليدات_URL` | `marshmallow.validate.URL` | دالة |
| `مارشمالو_فاليدات_اند` | `marshmallow.validate.And` | دالة |
| `مارشمالو_فاليدات_ريجيكسب` | `marshmallow.validate.Regexp` | دالة |
| `مارشمالو_فاليدات_طول` | `marshmallow.validate.Length` | دالة |
| `مارشمالو_فاليدات_فاليداتور` | `marshmallow.validate.Validator` | دالة |
| `مارشمالو_فاليدات_لاشيء_من` | `marshmallow.validate.NoneOf` | دالة |
| `مارشمالو_فاليدات_محمول` | `marshmallow.validate.Predicate` | دالة |
| `مارشمالو_فاليدات_مدى` | `marshmallow.validate.Range` | دالة |
| `مارشمالو_فاليدات_واحد_من` | `marshmallow.validate.OneOf` | دالة |
| `مارشمالو_فاليدات_واحد_من_خيارات` | `marshmallow.validate.OneOf.options` | دالة |
| `مارشمالو_فاليدات_يحتوي_فقط` | `marshmallow.validate.ContainsOnly` | دالة |
| `مارشمالو_فاليدات_يحتوي_لاشيء_من` | `marshmallow.validate.ContainsNoneOf` | دالة |
| `مارشمالو_فاليدات_يكوال` | `marshmallow.validate.Equal` | دالة |
| `مارشمالو_فاليدات_يميل` | `marshmallow.validate.Email` | دالة |
| `مارشمالو_فيلدس_IP` | `marshmallow.fields.IP` | دالة |
| `مارشمالو_فيلدس_IP_ينتيرفاك` | `marshmallow.fields.IPInterface` | دالة |
| `مارشمالو_فيلدس_I_بف_4` | `marshmallow.fields.IPv4` | دالة |
| `مارشمالو_فيلدس_I_بف_4_ينتيرفاك` | `marshmallow.fields.IPv4Interface` | دالة |
| `مارشمالو_فيلدس_I_بف_6` | `marshmallow.fields.IPv6` | دالة |
| `مارشمالو_فيلدس_I_بف_6_ينتيرفاك` | `marshmallow.fields.IPv6Interface` | دالة |
| `مارشمالو_فيلدس_UUID` | `marshmallow.fields.UUID` | دالة |
| `مارشمالو_فيلدس_اوار_تاريخ_وقت` | `marshmallow.fields.AwareDateTime` | دالة |
| `مارشمالو_فيلدس_بلوك` | `marshmallow.fields.Pluck` | دالة |
| `مارشمالو_فيلدس_بولين` | `marshmallow.fields.Boolean` | دالة |
| `مارشمالو_فيلدس_تاريخ` | `marshmallow.fields.Date` | دالة |
| `مارشمالو_فيلدس_تاريخ_ووقت` | `marshmallow.fields.DateTime` | دالة |
| `مارشمالو_فيلدس_ديسيمال` | `marshmallow.fields.Decimal` | دالة |
| `مارشمالو_فيلدس_راو` | `marshmallow.fields.Raw` | دالة |
| `مارشمالو_فيلدس_رقم` | `marshmallow.fields.Number` | دالة |
| `مارشمالو_فيلدس_صف` | `marshmallow.fields.Tuple` | دالة |
| `مارشمالو_فيلدس_عشري` | `marshmallow.fields.Float` | دالة |
| `مارشمالو_فيلدس_فرق_زمني` | `marshmallow.fields.TimeDelta` | دالة |
| `مارشمالو_فيلدس_فونكتيون` | `marshmallow.fields.Function` | دالة |
| `مارشمالو_فيلدس_فيلد` | `marshmallow.fields.Field` | دالة |
| `مارشمالو_فيلدس_فيلد_جلب_قيمة` | `marshmallow.fields.Field.get_value` | دالة |
| `مارشمالو_فيلدس_فيلد_ديسيرياليز` | `marshmallow.fields.Field.deserialize` | دالة |
| `مارشمالو_فيلدس_فيلد_سيرياليز` | `marshmallow.fields.Field.serialize` | دالة |
| `مارشمالو_فيلدس_فيلد_فيل` | `marshmallow.fields.Field.fail` | دالة |
| `مارشمالو_فيلدس_فيلد_ماك_خطأ` | `marshmallow.fields.Field.make_error` | دالة |
| `مارشمالو_فيلدس_قائمة` | `marshmallow.fields.List` | دالة |
| `مارشمالو_فيلدس_قاموس` | `marshmallow.fields.Dict` | دالة |
| `مارشمالو_فيلدس_كونستانت` | `marshmallow.fields.Constant` | دالة |
| `مارشمالو_فيلدس_مابينج` | `marshmallow.fields.Mapping` | دالة |
| `مارشمالو_فيلدس_ميثود` | `marshmallow.fields.Method` | دالة |
| `مارشمالو_فيلدس_نص` | `marshmallow.fields.String` | دالة |
| `مارشمالو_فيلدس_نيستيد` | `marshmallow.fields.Nested` | دالة |
| `مارشمالو_فيلدس_نيف_تاريخ_وقت` | `marshmallow.fields.NaiveDateTime` | دالة |
| `مارشمالو_فيلدس_ورل` | `marshmallow.fields.Url` | دالة |
| `مارشمالو_فيلدس_وقت` | `marshmallow.fields.Time` | دالة |
| `مارشمالو_فيلدس_يميل` | `marshmallow.fields.Email` | دالة |
| `مارشمالو_فيلدس_ينتيجير` | `marshmallow.fields.Integer` | دالة |
| `مارشمالو_فيلدس_ينفيريد` | `marshmallow.fields.Inferred` | دالة |
| `مارشمالو_فيلدس_ينوم` | `marshmallow.fields.Enum` | دالة |
| `مارشمالو_كلاس_ريجيستري_جلب_كلاس` | `marshmallow.class_registry.get_class` | دالة |
| `مارشمالو_كلاس_ريجيستري_ريجيستير` | `marshmallow.class_registry.register` | دالة |
| `مارشمالو_وارنينجس_تشانجيد_ين_مارشمالو_4_وارنينج` | `marshmallow.warnings.ChangedInMarshmallow4Warning` | دالة |
| `مارشمالو_وارنينجس_ريموفيد_ين_مارشمالو_4_وارنينج` | `marshmallow.warnings.RemovedInMarshmallow4Warning` | دالة |
| `مارشمالو_وارنينجس_مارشمالو_4_وارنينج` | `marshmallow.warnings.Marshmallow4Warning` | دالة |
| `مارشمالو_وتيلس_إلى_يسو_تاريخ` | `marshmallow.utils.to_iso_date` | دالة |
| `مارشمالو_وتيلس_إلى_يسو_وقت` | `marshmallow.utils.to_iso_time` | دالة |
| `مارشمالو_وتيلس_برينت` | `marshmallow.utils.pprint` | دالة |
| `مارشمالو_وتيلس_بلوك` | `marshmallow.utils.pluck` | دالة |
| `مارشمالو_وتيلس_تيميستامب` | `marshmallow.utils.timestamp` | دالة |
| `مارشمالو_وتيلس_تيميستامب_مس` | `marshmallow.utils.timestamp_ms` | دالة |
| `مارشمالو_وتيلس_جلب_ثابت_تيميزون` | `marshmallow.utils.get_fixed_timezone` | دالة |
| `مارشمالو_وتيلس_جلب_فونك_ارجس` | `marshmallow.utils.get_func_args` | دالة |
| `مارشمالو_وتيلس_جلب_قيمة` | `marshmallow.utils.get_value` | دالة |
| `مارشمالو_وتيلس_رفكفورمات` | `marshmallow.utils.rfcformat` | دالة |
| `مارشمالو_وتيلس_ريسولف_فيلد_ينستانك` | `marshmallow.utils.resolve_field_instance` | دالة |
| `مارشمالو_وتيلس_ضبط_قيمة` | `marshmallow.utils.set_value` | دالة |
| `مارشمالو_وتيلس_فاليدات_ونكنون_باراميتير_قيمة` | `marshmallow.utils.validate_unknown_parameter_value` | دالة |
| `مارشمالو_وتيلس_فرق_زمني_إلى_ميكروسيكوندس` | `marshmallow.utils.timedelta_to_microseconds` | دالة |
| `مارشمالو_وتيلس_فروم_تيميستامب` | `marshmallow.utils.from_timestamp` | دالة |
| `مارشمالو_وتيلس_فروم_تيميستامب_مس` | `marshmallow.utils.from_timestamp_ms` | دالة |
| `مارشمالو_وتيلس_فروم_رفك` | `marshmallow.utils.from_rfc` | دالة |
| `مارشمالو_وتيلس_فروم_يسو_تاريخ` | `marshmallow.utils.from_iso_date` | دالة |
| `مارشمالو_وتيلس_فروم_يسو_تاريخ_ووقت` | `marshmallow.utils.from_iso_datetime` | دالة |
| `مارشمالو_وتيلس_فروم_يسو_وقت` | `marshmallow.utils.from_iso_time` | دالة |
| `مارشمالو_وتيلس_كالابل_ور_ريس` | `marshmallow.utils.callable_or_raise` | دالة |
| `مارشمالو_وتيلس_هل_اوار` | `marshmallow.utils.is_aware` | دالة |
| `مارشمالو_وتيلس_هل_جينيراتور` | `marshmallow.utils.is_generator` | دالة |
| `مارشمالو_وتيلس_هل_كوليكتيون` | `marshmallow.utils.is_collection` | دالة |
| `مارشمالو_وتيلس_هل_كيد_صف` | `marshmallow.utils.is_keyed_tuple` | دالة |
| `مارشمالو_وتيلس_هل_يتيرابل_بوت_نوت_نص` | `marshmallow.utils.is_iterable_but_not_string` | دالة |
| `مارشمالو_وتيلس_هل_ينستانك_ور_سوبكلاس` | `marshmallow.utils.is_instance_or_subclass` | دالة |
| `مارشمالو_وتيلس_يسوفورمات` | `marshmallow.utils.isoformat` | دالة |
| `مارشمالو_وتيلس_ينسور_نص_نوع` | `marshmallow.utils.ensure_text_type` | دالة |
| `مارشمالو_ورديريدسيت_ورديريد_ضبط` | `marshmallow.orderedset.OrderedSet` | دالة |
| `مارشمالو_ورديريدسيت_ورديريد_ضبط_أضف` | `marshmallow.orderedset.OrderedSet.add` | دالة |
| `مارشمالو_ورديريدسيت_ورديريد_ضبط_اسحب` | `marshmallow.orderedset.OrderedSet.pop` | دالة |
| `مارشمالو_ورديريدسيت_ورديريد_ضبط_تجاهل` | `marshmallow.orderedset.OrderedSet.discard` | دالة |
| `مارشمالو_يكسيبتيونس_ريجيستري_خطأ` | `marshmallow.exceptions.RegistryError` | دالة |
| `مارشمالو_يكسيبتيونس_فاليداتيون_خطأ` | `marshmallow.exceptions.ValidationError` | دالة |
| `مارشمالو_يكسيبتيونس_فاليداتيون_خطأ_نورماليزيد_ميساجيس` | `marshmallow.exceptions.ValidationError.normalized_messages` | دالة |
| `مارشمالو_يكسيبتيونس_فيلد_ينستانك_ريسولوتيون_خطأ` | `marshmallow.exceptions.FieldInstanceResolutionError` | دالة |
| `مارشمالو_يكسيبتيونس_مارشمالو_خطأ` | `marshmallow.exceptions.MarshmallowError` | دالة |
| `مارشمالو_يكسيبتيونس_نص_نوت_كوليكتيون_خطأ` | `marshmallow.exceptions.StringNotCollectionError` | دالة |
| `مارشمالو_RAISE` | `marshmallow.RAISE` | ثابت |
| `مارشمالو_استثناء` | `marshmallow.EXCLUDE` | ثابت |
| `مارشمالو_تضمين` | `marshmallow.INCLUDE` | ثابت |
| `مارشمالو_خطأ_ستور_ستشيما` | `marshmallow.error_store.SCHEMA` | ثابت |
| `مارشمالو_ديكوراتورس_POST_DUMP` | `marshmallow.decorators.POST_DUMP` | ثابت |
| `مارشمالو_ديكوراتورس_POST_LOAD` | `marshmallow.decorators.POST_LOAD` | ثابت |
| `مارشمالو_ديكوراتورس_PRE_DUMP` | `marshmallow.decorators.PRE_DUMP` | ثابت |
| `مارشمالو_ديكوراتورس_PRE_LOAD` | `marshmallow.decorators.PRE_LOAD` | ثابت |
| `مارشمالو_ديكوراتورس_فاليداتيس_2` | `marshmallow.decorators.VALIDATES` | ثابت |
| `مارشمالو_ديكوراتورس_فاليداتيس_ستشيما_2` | `marshmallow.decorators.VALIDATES_SCHEMA` | ثابت |
| `مارشمالو_ستشيما_POST_DUMP` | `marshmallow.schema.POST_DUMP` | ثابت |
| `مارشمالو_ستشيما_POST_LOAD` | `marshmallow.schema.POST_LOAD` | ثابت |
| `مارشمالو_ستشيما_PRE_DUMP` | `marshmallow.schema.PRE_DUMP` | ثابت |
| `مارشمالو_ستشيما_PRE_LOAD` | `marshmallow.schema.PRE_LOAD` | ثابت |
| `مارشمالو_ستشيما_RAISE` | `marshmallow.schema.RAISE` | ثابت |
| `مارشمالو_ستشيما_استثناء` | `marshmallow.schema.EXCLUDE` | ثابت |
| `مارشمالو_ستشيما_تضمين` | `marshmallow.schema.INCLUDE` | ثابت |
| `مارشمالو_ستشيما_ستشيما_2` | `marshmallow.schema.SCHEMA` | ثابت |
| `مارشمالو_ستشيما_فاليداتيس` | `marshmallow.schema.VALIDATES` | ثابت |
| `مارشمالو_ستشيما_فاليداتيس_ستشيما` | `marshmallow.schema.VALIDATES_SCHEMA` | ثابت |
| `مارشمالو_فيلدس_اوار_تاريخ_وقت_اوارينيس` | `marshmallow.fields.AwareDateTime.AWARENESS` | ثابت |
| `مارشمالو_فيلدس_تاريخ_OBJ_TYPE` | `marshmallow.fields.Date.OBJ_TYPE` | ثابت |
| `مارشمالو_فيلدس_تاريخ_افتراضي_فورمات` | `marshmallow.fields.Date.DEFAULT_FORMAT` | ثابت |
| `مارشمالو_فيلدس_تاريخ_ستشيما_OPTS_VAR_NAME` | `marshmallow.fields.Date.SCHEMA_OPTS_VAR_NAME` | ثابت |
| `مارشمالو_فيلدس_تاريخ_ووقت_OBJ_TYPE` | `marshmallow.fields.DateTime.OBJ_TYPE` | ثابت |
| `مارشمالو_فيلدس_تاريخ_ووقت_افتراضي_فورمات` | `marshmallow.fields.DateTime.DEFAULT_FORMAT` | ثابت |
| `مارشمالو_فيلدس_تاريخ_ووقت_ستشيما_OPTS_VAR_NAME` | `marshmallow.fields.DateTime.SCHEMA_OPTS_VAR_NAME` | ثابت |
| `مارشمالو_فيلدس_فرق_زمني_DAYS` | `marshmallow.fields.TimeDelta.DAYS` | ثابت |
| `مارشمالو_فيلدس_فرق_زمني_HOURS` | `marshmallow.fields.TimeDelta.HOURS` | ثابت |
| `مارشمالو_فيلدس_فرق_زمني_WEEKS` | `marshmallow.fields.TimeDelta.WEEKS` | ثابت |
| `مارشمالو_فيلدس_فرق_زمني_ثوانٍ` | `marshmallow.fields.TimeDelta.SECONDS` | ثابت |
| `مارشمالو_فيلدس_فرق_زمني_دقائق` | `marshmallow.fields.TimeDelta.MINUTES` | ثابت |
| `مارشمالو_فيلدس_فرق_زمني_ميكروسيكوندس` | `marshmallow.fields.TimeDelta.MICROSECONDS` | ثابت |
| `مارشمالو_فيلدس_فرق_زمني_ميليسيكوندس` | `marshmallow.fields.TimeDelta.MILLISECONDS` | ثابت |
| `مارشمالو_فيلدس_نيف_تاريخ_وقت_اوارينيس` | `marshmallow.fields.NaiveDateTime.AWARENESS` | ثابت |
| `مارشمالو_فيلدس_وقت_OBJ_TYPE` | `marshmallow.fields.Time.OBJ_TYPE` | ثابت |
| `مارشمالو_فيلدس_وقت_افتراضي_فورمات` | `marshmallow.fields.Time.DEFAULT_FORMAT` | ثابت |
| `مارشمالو_فيلدس_وقت_ستشيما_OPTS_VAR_NAME` | `marshmallow.fields.Time.SCHEMA_OPTS_VAR_NAME` | ثابت |
| `مارشمالو_وتيلس_RAISE` | `marshmallow.utils.RAISE` | ثابت |
| `مارشمالو_وتيلس_استثناء` | `marshmallow.utils.EXCLUDE` | ثابت |
| `مارشمالو_وتيلس_تضمين` | `marshmallow.utils.INCLUDE` | ثابت |
| `مارشمالو_يكسيبتيونس_ستشيما` | `marshmallow.exceptions.SCHEMA` | ثابت |
