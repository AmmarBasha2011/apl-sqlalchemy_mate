"""مولّد تلقائياً — مكتبة sqlalchemy_mate لـ APL.

مكتبة sqlalchemy_mate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_mate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_MATE_FUNCS = {
    "سقلالتشيمي_مات_أنواع_جسون_سيرياليزابل_JSON_سيرياليزابل_نوع": "sqlalchemy_mate.types.json_serializable.JSONSerializableType",
    "سقلالتشيمي_مات_أنواع_جسون_سيرياليزابل_JSON_سيرياليزابل_نوع_بروسيس_بيند_بارام": "sqlalchemy_mate.types.json_serializable.JSONSerializableType.process_bind_param",
    "سقلالتشيمي_مات_أنواع_جسون_سيرياليزابل_JSON_سيرياليزابل_نوع_بروسيس_نتيجة_قيمة": "sqlalchemy_mate.types.json_serializable.JSONSerializableType.process_result_value",
    "سقلالتشيمي_مات_أنواع_جسون_سيرياليزابل_JSON_سيرياليزابل_نوع_حمّل_دياليكت_يمبل": "sqlalchemy_mate.types.json_serializable.JSONSerializableType.load_dialect_impl",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_أساس_كومبريسيد_نوع": "sqlalchemy_mate.types.compressed.BaseCompressedType",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_أساس_كومبريسيد_نوع_بروسيس_بيند_بارام": "sqlalchemy_mate.types.compressed.BaseCompressedType.process_bind_param",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_أساس_كومبريسيد_نوع_بروسيس_نتيجة_قيمة": "sqlalchemy_mate.types.compressed.BaseCompressedType.process_result_value",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_أساس_كومبريسيد_نوع_حمّل_دياليكت_يمبل": "sqlalchemy_mate.types.compressed.BaseCompressedType.load_dialect_impl",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_جسون_كومبريسيد_JSON_نوع": "sqlalchemy_mate.types.compressed_json.CompressedJSONType",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_جسون_كومبريسيد_JSON_نوع_بروسيس_بيند_بارام": "sqlalchemy_mate.types.compressed_json.CompressedJSONType.process_bind_param",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_جسون_كومبريسيد_JSON_نوع_بروسيس_نتيجة_قيمة": "sqlalchemy_mate.types.compressed_json.CompressedJSONType.process_result_value",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_جسون_كومبريسيد_JSON_نوع_حمّل_دياليكت_يمبل": "sqlalchemy_mate.types.compressed_json.CompressedJSONType.load_dialect_impl",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_كومبريسيد_بيناري_نوع": "sqlalchemy_mate.types.compressed.CompressedBinaryType",
    "سقلالتشيمي_مات_أنواع_كومبريسيد_كومبريسيد_نص_نوع": "sqlalchemy_mate.types.compressed.CompressedStringType",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_الريدي_سوكسيديد_خطأ": "sqlalchemy_mate.patterns.status_tracker.impl.JobAlreadySucceededError",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_لوكيد_خطأ": "sqlalchemy_mate.patterns.status_tracker.impl.JobLockedError",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين_إنشاء": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin.create",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين_إنشاء_اند_ساف": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin.create_and_save",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين_بدء": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin.start",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين_حدّث": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin.update",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين_قفل_يت": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin.lock_it",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين_كويري_حسب_ستاتوس": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin.query_by_status",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_ميكسين_هل_لوكيد": "sqlalchemy_mate.patterns.status_tracker.impl.JobMixin.is_locked",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_هل_نوت_ريدي_إلى_بدء_خطأ": "sqlalchemy_mate.patterns.status_tracker.impl.JobIsNotReadyToStartError",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_يجنوريد_خطأ": "sqlalchemy_mate.patterns.status_tracker.impl.JobIgnoredError",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_جوب_يكسيكوتيون_خطأ": "sqlalchemy_mate.patterns.status_tracker.impl.JobExecutionError",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_وبداتيس": "sqlalchemy_mate.patterns.status_tracker.impl.Updates",
    "سقلالتشيمي_مات_باتيرنس_ستاتوس_تراكير_يمبل_وبداتيس_ضبط": "sqlalchemy_mate.patterns.status_tracker.impl.Updates.set",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_اربط_س_3_وري": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.join_s3_uri",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_باتش_احذف_س_3_وبجيكتس": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.batch_delete_s3_objects",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_S_3_ابي_استدعاء": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.PutS3ApiCall",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_S_3_باكيد_كولومن_نتيجة": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.PutS3BackedColumnResult",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_S_3_نتيجة": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.PutS3Result",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_S_3_نتيجة_إلى_قيم": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.PutS3Result.to_values",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_S_3_نتيجة_كلين_وب_كريتيد_س_3_وبجيكت_وهين_إنشاء_ور_حدّث_رو_فيليد": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.PutS3Result.clean_up_created_s3_object_when_create_or_update_row_failed",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_S_3_نتيجة_كلين_وب_ولد_س_3_وبجيكت_وهين_حدّث_رو_سوكسيديد": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.PutS3Result.clean_up_old_s3_object_when_update_row_succeeded",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_س_3": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.put_s3",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_بوت_س_3_باكيد_كولومن": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.put_s3backed_column",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_جلب_س_3_مفتاح": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.get_s3_key",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_قسّم_س_3_وري": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.split_s3_uri",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_كلين_وب_كريتيد_س_3_وبجيكت_وهين_إنشاء_ور_حدّث_رو_فيليد": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.clean_up_created_s3_object_when_create_or_update_row_failed",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_كلين_وب_ولد_س_3_وبجيكت_وهين_حدّث_رو_سوكسيديد": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.clean_up_old_s3_object_when_update_row_succeeded",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_نورماليز_س_3_بريفيكس": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.normalize_s3_prefix",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_اوس_س_3_هل_س_3_وبجيكت_يكسيستس": "sqlalchemy_mate.patterns.large_binary_column.aws_s3.is_s3_object_exists",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_بيناري": "sqlalchemy_mate.patterns.large_binary_column.local.write_binary",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف": "sqlalchemy_mate.patterns.large_binary_column.local.write_file",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف_ابي_استدعاء": "sqlalchemy_mate.patterns.large_binary_column.local.WriteFileApiCall",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف_باكيد_كولومن": "sqlalchemy_mate.patterns.large_binary_column.local.write_file_backed_column",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف_باكيد_كولومن_نتيجة": "sqlalchemy_mate.patterns.large_binary_column.local.WriteFileBackedColumnResult",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف_نتيجة": "sqlalchemy_mate.patterns.large_binary_column.local.WriteFileResult",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف_نتيجة_إلى_قيم": "sqlalchemy_mate.patterns.large_binary_column.local.WriteFileResult.to_values",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف_نتيجة_كلين_وب_جديد_ملف_وهين_إنشاء_ور_حدّث_رو_فيليد": "sqlalchemy_mate.patterns.large_binary_column.local.WriteFileResult.clean_up_new_file_when_create_or_update_row_failed",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_اكتب_ملف_نتيجة_كلين_وب_ولد_ملف_وهين_حدّث_رو_سوكسيديد": "sqlalchemy_mate.patterns.large_binary_column.local.WriteFileResult.clean_up_old_file_when_update_row_succeeded",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_جلب_مسار": "sqlalchemy_mate.patterns.large_binary_column.local.get_path",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_كلين_وب_جديد_ملف_وهين_إنشاء_ور_حدّث_رو_فيليد": "sqlalchemy_mate.patterns.large_binary_column.local.clean_up_new_file_when_create_or_update_row_failed",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_لوكال_كلين_وب_ولد_ملف_وهين_حدّث_رو_سوكسيديد": "sqlalchemy_mate.patterns.large_binary_column.local.clean_up_old_file_when_update_row_succeeded",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_هيلبيرس_ب_64_ديكود_نص": "sqlalchemy_mate.patterns.large_binary_column.helpers.b64decode_str",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_هيلبيرس_ب_64_ينكود_نص": "sqlalchemy_mate.patterns.large_binary_column.helpers.b64encode_str",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_هيلبيرس_جلب_شا_256": "sqlalchemy_mate.patterns.large_binary_column.helpers.get_sha256",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_هيلبيرس_جلب_مد_5": "sqlalchemy_mate.patterns.large_binary_column.helpers.get_md5",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_هيلبيرس_يكسيكوت_اكتب": "sqlalchemy_mate.patterns.large_binary_column.helpers.execute_write",
    "سقلالتشيمي_مات_باتيرنس_لارج_بيناري_كولومن_هيلبيرس_ينكود_بك": "sqlalchemy_mate.patterns.large_binary_column.helpers.encode_pk",
    "سقلالتشيمي_مات_بت_جلب_مفاتيح_قيم": "sqlalchemy_mate.pt.get_keys_values",
    "سقلالتشيمي_مات_بت_فروم_تابل": "sqlalchemy_mate.pt.from_table",
    "سقلالتشيمي_مات_بت_فروم_ستمت": "sqlalchemy_mate.pt.from_stmt",
    "سقلالتشيمي_مات_بت_فروم_قاموس_قائمة": "sqlalchemy_mate.pt.from_dict_list",
    "سقلالتشيمي_مات_بت_فروم_موديل": "sqlalchemy_mate.pt.from_model",
    "سقلالتشيمي_مات_بت_فروم_نتيجة": "sqlalchemy_mate.pt.from_result",
    "سقلالتشيمي_مات_بت_فروم_نص_كلاوس": "sqlalchemy_mate.pt.from_text_clause",
    "سقلالتشيمي_مات_بت_فروم_يفيريثينج": "sqlalchemy_mate.pt.from_everything",
    "سقلالتشيمي_مات_فيندور_بيتيست_كوف_هيلبير_تيمب_كود": "sqlalchemy_mate.vendor.pytest_cov_helper.temp_cwd",
    "سقلالتشيمي_مات_فيندور_بيتيست_كوف_هيلبير_شغّل_كوف_تيست": "sqlalchemy_mate.vendor.pytest_cov_helper.run_cov_test",
    "سقلالتشيمي_مات_فيندور_مهلة_مزخرف_مهلة_مزخرف_مهلة": "sqlalchemy_mate.vendor.timeout_decorator.timeout_decorator.timeout",
    "سقلالتشيمي_مات_فيندور_مهلة_مزخرف_مهلة_مزخرف_مهلة_خطأ": "sqlalchemy_mate.vendor.timeout_decorator.timeout_decorator.TimeoutError",
    "سقلالتشيمي_مات_فيندور_يتيرابل_الترتيب": "sqlalchemy_mate.vendor.iterable.nth",
    "سقلالتشيمي_مات_فيندور_يتيرابل_بول": "sqlalchemy_mate.vendor.iterable.pull",
    "سقلالتشيمي_مات_فيندور_يتيرابل_جراوبير": "sqlalchemy_mate.vendor.iterable.grouper",
    "سقلالتشيمي_مات_فيندور_يتيرابل_جراوبير_قائمة": "sqlalchemy_mate.vendor.iterable.grouper_list",
    "سقلالتشيمي_مات_فيندور_يتيرابل_جراوبير_قاموس": "sqlalchemy_mate.vendor.iterable.grouper_dict",
    "سقلالتشيمي_مات_فيندور_يتيرابل_جمّع_حسب": "sqlalchemy_mate.vendor.iterable.group_by",
    "سقلالتشيمي_مات_فيندور_يتيرابل_حجم_من_جينيراتور": "sqlalchemy_mate.vendor.iterable.size_of_generator",
    "سقلالتشيمي_مات_فيندور_يتيرابل_خذ": "sqlalchemy_mate.vendor.iterable.take",
    "سقلالتشيمي_مات_فيندور_يتيرابل_دورة_ديست": "sqlalchemy_mate.vendor.iterable.cycle_dist",
    "سقلالتشيمي_مات_فيندور_يتيرابل_دورة_رونينج_نافذة": "sqlalchemy_mate.vendor.iterable.cycle_running_window",
    "سقلالتشيمي_مات_فيندور_يتيرابل_دورة_شريحة": "sqlalchemy_mate.vendor.iterable.cycle_slice",
    "سقلالتشيمي_مات_فيندور_يتيرابل_رونينج_نافذة": "sqlalchemy_mate.vendor.iterable.running_window",
    "سقلالتشيمي_مات_فيندور_يتيرابل_سطّح": "sqlalchemy_mate.vendor.iterable.flatten",
    "سقلالتشيمي_مات_فيندور_يتيرابل_سطّح_كل": "sqlalchemy_mate.vendor.iterable.flatten_all",
    "سقلالتشيمي_مات_فيندور_يتيرابل_سيكليك_شيفت": "sqlalchemy_mate.vendor.iterable.cyclic_shift",
    "سقلالتشيمي_مات_فيندور_يتيرابل_شوفليد": "sqlalchemy_mate.vendor.iterable.shuffled",
    "سقلالتشيمي_مات_فيندور_يتيرابل_شيفت_اند_تريم": "sqlalchemy_mate.vendor.iterable.shift_and_trim",
    "سقلالتشيمي_مات_فيندور_يتيرابل_شيفت_اند_حشو": "sqlalchemy_mate.vendor.iterable.shift_and_pad",
    "سقلالتشيمي_مات_فيندور_يتيرابل_فرق": "sqlalchemy_mate.vendor.iterable.difference",
    "سقلالتشيمي_مات_كرود_ديليتينج_احذف_كل": "sqlalchemy_mate.crud.deleting.delete_all",
    "سقلالتشيمي_مات_كرود_سيليكتينج_حسب_بك": "sqlalchemy_mate.crud.selecting.by_pk",
    "سقلالتشيمي_مات_كرود_سيليكتينج_سيليكت_سينجل_كولومن": "sqlalchemy_mate.crud.selecting.select_single_column",
    "سقلالتشيمي_مات_كرود_سيليكتينج_سيليكت_سينجل_مميز": "sqlalchemy_mate.crud.selecting.select_single_distinct",
    "سقلالتشيمي_مات_كرود_سيليكتينج_سيليكت_عشوائي": "sqlalchemy_mate.crud.selecting.select_random",
    "سقلالتشيمي_مات_كرود_سيليكتينج_سيليكت_كثير_كولومن": "sqlalchemy_mate.crud.selecting.select_many_column",
    "سقلالتشيمي_مات_كرود_سيليكتينج_سيليكت_كثير_مميز": "sqlalchemy_mate.crud.selecting.select_many_distinct",
    "سقلالتشيمي_مات_كرود_سيليكتينج_سيليكت_كل": "sqlalchemy_mate.crud.selecting.select_all",
    "سقلالتشيمي_مات_كرود_سيليكتينج_عدد_رو": "sqlalchemy_mate.crud.selecting.count_row",
    "سقلالتشيمي_مات_كرود_سيليكتينج_يلد_صف": "sqlalchemy_mate.crud.selecting.yield_tuple",
    "سقلالتشيمي_مات_كرود_سيليكتينج_يلد_قاموس": "sqlalchemy_mate.crud.selecting.yield_dict",
    "سقلالتشيمي_مات_كرود_وبداتينج_حدّث_كل": "sqlalchemy_mate.crud.updating.update_all",
    "سقلالتشيمي_مات_كرود_وبداتينج_وبسيرت_كل": "sqlalchemy_mate.crud.updating.upsert_all",
    "سقلالتشيمي_مات_كرود_ينسيرتينج_سمارت_أدرج": "sqlalchemy_mate.crud.inserting.smart_insert",
    "سقلالتشيمي_مات_وتيلس_تيست_كونيكتيون": "sqlalchemy_mate.utils.test_connection",
    "سقلالتشيمي_مات_وتيلس_جراوبير_قائمة": "sqlalchemy_mate.utils.grouper_list",
    "سقلالتشيمي_مات_وتيلس_كلين_سيسيون": "sqlalchemy_mate.utils.clean_session",
    "سقلالتشيمي_مات_وتيلس_ينسور_سيسيون": "sqlalchemy_mate.utils.ensure_session",
    "سقلالتشيمي_مات_وتيلس_ينسور_قائمة": "sqlalchemy_mate.utils.ensure_list",
    "سقلالتشيمي_مات_وتيلس_ينسور_يكساكت_واحد_ارج_هل_نوت_لاشيء": "sqlalchemy_mate.utils.ensure_exact_one_arg_is_not_none",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_إلى_قاموس": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.to_dict",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_إلى_ورديريد_قاموس": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.to_OrderedDict",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_ابسورب": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.absorb",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_احذف_كل": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.delete_all",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_بك_فيلدس": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.pk_fields",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_بك_قيم": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.pk_values",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_بك_ناميس": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.pk_names",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_جلانك": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.glance",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_حدّث_كل": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.update_all",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_حسب_بك": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.by_pk",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_حسب_سقل": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.by_sql",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_ريفيس": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.revise",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_سمارت_أدرج": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.smart_insert",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_سيليكت_كل": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.select_all",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_عدد_كل": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.count_all",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_عشوائي_عينة": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.random_sample",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_عناصر": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.items",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_قيم": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.values",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_مفاتيح": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.keys",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_وبسيرت_كل": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.upsert_all",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_يد_فيلد": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.id_field",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_يد_فيلد_اسم": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.id_field_name",
    "سقلالتشيمي_مات_ورم_يكستينديد_ديكلاراتيف_أساس_يكستينديد_أساس_يد_فيلد_قيمة": "sqlalchemy_mate.orm.extended_declarative_base.ExtendedBase.id_field_value",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور": "sqlalchemy_mate.engine_creator.EngineCreator",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إلى_قاموس": "sqlalchemy_mate.engine_creator.EngineCreator.to_dict",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_بوستجريسقل": "sqlalchemy_mate.engine_creator.EngineCreator.create_postgresql",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_بوستجريسقل_بج_8000": "sqlalchemy_mate.engine_creator.EngineCreator.create_postgresql_pg8000",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_بوستجريسقل_بسيكوبج_2": "sqlalchemy_mate.engine_creator.EngineCreator.create_postgresql_psycopg2",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_بوستجريسقل_بسيكوبج_2_كفي": "sqlalchemy_mate.engine_creator.EngineCreator.create_postgresql_psycopg2cffi",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_بوستجريسقل_بيبوستجريسقل": "sqlalchemy_mate.engine_creator.EngineCreator.create_postgresql_pypostgresql",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ريدشيفت": "sqlalchemy_mate.engine_creator.EngineCreator.create_redshift",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_سقليت": "sqlalchemy_mate.engine_creator.EngineCreator.create_sqlite",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_كونيكت_نص": "sqlalchemy_mate.engine_creator.EngineCreator.create_connect_str",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_مسقل_بيمسقل": "sqlalchemy_mate.engine_creator.EngineCreator.create_mssql_pymssql",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_مسقل_بيودبك": "sqlalchemy_mate.engine_creator.EngineCreator.create_mssql_pyodbc",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ميسقل": "sqlalchemy_mate.engine_creator.EngineCreator.create_mysql",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ميسقل_اورسقل": "sqlalchemy_mate.engine_creator.EngineCreator.create_mysql_oursql",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ميسقل_بيميسقل": "sqlalchemy_mate.engine_creator.EngineCreator.create_mysql_pymysql",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ميسقل_سيميسقل": "sqlalchemy_mate.engine_creator.EngineCreator.create_mysql_cymysql",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ميسقل_ميسقلدب": "sqlalchemy_mate.engine_creator.EngineCreator.create_mysql_mysqldb",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ميسقل_ميسقلكونيكتور": "sqlalchemy_mate.engine_creator.EngineCreator.create_mysql_mysqlconnector",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_وراكل": "sqlalchemy_mate.engine_creator.EngineCreator.create_oracle",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_وراكل_كس_وراكل": "sqlalchemy_mate.engine_creator.EngineCreator.create_oracle_cx_oracle",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_إنشاء_ينجين": "sqlalchemy_mate.engine_creator.EngineCreator.create_engine",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_فروم_جسون": "sqlalchemy_mate.engine_creator.EngineCreator.from_json",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_فروم_س_3_جسون": "sqlalchemy_mate.engine_creator.EngineCreator.from_s3_json",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_فروم_هوم_دب_جسون": "sqlalchemy_mate.engine_creator.EngineCreator.from_home_db_json",
    "سقلالتشيمي_مات_ينجين_كريتور_ينجين_كريتور_فروم_ينف": "sqlalchemy_mate.engine_creator.EngineCreator.from_env",
    "سقلالتشيمي_مات_يو_تابل_إلى_كسف": "sqlalchemy_mate.io.table_to_csv",
    "سقلالتشيمي_مات_يو_سقل_إلى_كسف": "sqlalchemy_mate.io.sql_to_csv",
}

SQLALCHEMY_MATE_CONSTS = {
    "سقلالتشيمي_مات_باثس_باكاج_NAME": "sqlalchemy_mate.paths.PACKAGE_NAME",
}

IMPORT_MODULES = ['sqlalchemy_mate', 'sqlalchemy_mate.crud.deleting', 'sqlalchemy_mate.crud.inserting', 'sqlalchemy_mate.crud.selecting', 'sqlalchemy_mate.crud.updating', 'sqlalchemy_mate.engine_creator', 'sqlalchemy_mate.io', 'sqlalchemy_mate.orm.extended_declarative_base', 'sqlalchemy_mate.paths', 'sqlalchemy_mate.patterns.large_binary_column.aws_s3', 'sqlalchemy_mate.patterns.large_binary_column.helpers', 'sqlalchemy_mate.patterns.large_binary_column.local', 'sqlalchemy_mate.patterns.status_tracker.impl', 'sqlalchemy_mate.pt', 'sqlalchemy_mate.types.compressed', 'sqlalchemy_mate.types.compressed_json', 'sqlalchemy_mate.types.json_serializable', 'sqlalchemy_mate.utils', 'sqlalchemy_mate.vendor.iterable', 'sqlalchemy_mate.vendor.pytest_cov_helper', 'sqlalchemy_mate.vendor.timeout_decorator.timeout_decorator']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_mate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_MATE_HELP = [
    "# sqlalchemy_mate - مكتبة sqlalchemy_mate للغة APL",
]

_SQLALCHEMY_MATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_mate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_MATE_CONSTS:
        return SQLALCHEMY_MATE_CONSTS[word]
    if word in SQLALCHEMY_MATE_FUNCS:
        return SQLALCHEMY_MATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_MATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_MATE_TOKEN.sub(_sqlalchemy_mate_replace, text)
