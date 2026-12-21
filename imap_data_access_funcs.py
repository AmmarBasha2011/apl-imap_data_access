"""مولّد تلقائياً — مكتبة imap_data_access لـ APL.

مكتبة imap_data_access للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imap_data_access، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMAP_DATA_ACCESS_FUNCS = {
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_SPICE_ساورك": "imap_data_access.processing_input.SPICESource",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_SPICE_ينبوت": "imap_data_access.processing_input.SPICEInput",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_SPICE_ينبوت_جلب_وقت_مدى": "imap_data_access.processing_input.SPICEInput.get_time_range",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_SPICE_ينبوت_كونستروكت_جسون_اوتبوت": "imap_data_access.processing_input.SPICEInput.construct_json_output",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_انسيلاري_ينبوت": "imap_data_access.processing_input.AncillaryInput",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_انسيلاري_ينبوت_جلب_ملف_فور_وقت": "imap_data_access.processing_input.AncillaryInput.get_file_for_time",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_انسيلاري_ينبوت_جلب_وقت_مدى": "imap_data_access.processing_input.AncillaryInput.get_time_range",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت": "imap_data_access.processing_input.ProcessingInput",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_جلب_وقت_مدى": "imap_data_access.processing_input.ProcessingInput.get_time_range",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون": "imap_data_access.processing_input.ProcessingInputCollection",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_أضف": "imap_data_access.processing_input.ProcessingInputCollection.add",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_جلب_بروسيسينج_ينبوتس": "imap_data_access.processing_input.ProcessingInputCollection.get_processing_inputs",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_جلب_سينك_ينبوتس": "imap_data_access.processing_input.ProcessingInputCollection.get_science_inputs",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_جلب_فاليد_ينبوتس_فور_بدء_تاريخ": "imap_data_access.processing_input.ProcessingInputCollection.get_valid_inputs_for_start_date",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_جلب_ملف_باثس": "imap_data_access.processing_input.ProcessingInputCollection.get_file_paths",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_دونلود_كل_فيليس": "imap_data_access.processing_input.ProcessingInputCollection.download_all_files",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_ديسيرياليز": "imap_data_access.processing_input.ProcessingInputCollection.deserialize",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كوليكتيون_سيرياليز": "imap_data_access.processing_input.ProcessingInputCollection.serialize",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_كونستروكت_جسون_اوتبوت": "imap_data_access.processing_input.ProcessingInput.construct_json_output",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_بروسيسينج_ينبوت_نوع": "imap_data_access.processing_input.ProcessingInputType",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_جينيرات_يماب_ينبوت": "imap_data_access.processing_input.generate_imap_input",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_ريبوينت_ينبوت": "imap_data_access.processing_input.RepointInput",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_ريبوينت_ينبوت_جلب_وقت_مدى": "imap_data_access.processing_input.RepointInput.get_time_range",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_ريبوينت_ينبوت_كونستروكت_جسون_اوتبوت": "imap_data_access.processing_input.RepointInput.construct_json_output",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_سبين_ينبوت": "imap_data_access.processing_input.SpinInput",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_سبين_ينبوت_جلب_وقت_مدى": "imap_data_access.processing_input.SpinInput.get_time_range",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_سبين_ينبوت_كونستروكت_جسون_اوتبوت": "imap_data_access.processing_input.SpinInput.construct_json_output",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_سينك_ينبوت": "imap_data_access.processing_input.ScienceInput",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_سينك_ينبوت_جلب_وقت_مدى": "imap_data_access.processing_input.ScienceInput.get_time_range",
    "آي_ماب_داتا_أكسس_بروسيسينج_ينبوت_ينبوت_نوع_مسار_مابير": "imap_data_access.processing_input.InputTypePathMapper",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_امسح_إعداد_ذاكرة_مؤقتة": "imap_data_access.dependencies.config.clear_config_cache",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_جلب_كيكوف_جوبس": "imap_data_access.dependencies.config.get_kickoff_jobs",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_ديبيندينسي_إعداد_ريدير": "imap_data_access.dependencies.config.DependencyConfigReader",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_ديبيندينسي_إعداد_ريدير_اوتبوتس": "imap_data_access.dependencies.config.DependencyConfigReader.outputs",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_ديبيندينسي_إعداد_ريدير_جلب_نود_فور_اوتبوت": "imap_data_access.dependencies.config.DependencyConfigReader.get_node_for_output",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_ديبيندينسي_إعداد_ريدير_جلب_نوديس_فور_ينبوت": "imap_data_access.dependencies.config.DependencyConfigReader.get_nodes_for_input",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_ديبيندينسي_إعداد_ريدير_ريكورسيف_سطّح_قائمة": "imap_data_access.dependencies.config.DependencyConfigReader.recursive_flatten_list",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_ديبيندينسي_إعداد_ريدير_قسّم": "imap_data_access.dependencies.config.DependencyConfigReader.partition",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_إعداد_ديبيندينسي_إعداد_ريدير_ينبوتس": "imap_data_access.dependencies.config.DependencyConfigReader.inputs",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_أساس_ENA_طبّق_قسّم": "imap_data_access.dependencies.map_windows.BaseENAMapPartition",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_أساس_ENA_طبّق_قسّم_جلب_كورينت_نافذة": "imap_data_access.dependencies.map_windows.BaseENAMapPartition.get_current_window",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_أساس_ENA_طبّق_قسّم_جلب_نوافذ": "imap_data_access.dependencies.map_windows.BaseENAMapPartition.get_windows",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_أساس_ENA_طبّق_قسّم_جلب_نوافذ_سينك": "imap_data_access.dependencies.map_windows.BaseENAMapPartition.get_windows_since",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_طبّق_1_ير_قسّم": "imap_data_access.dependencies.map_windows.Map1YrPartition",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_طبّق_3_مو_قسّم": "imap_data_access.dependencies.map_windows.Map3MoPartition",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_طبّق_6_مو_قسّم": "imap_data_access.dependencies.map_windows.Map6MoPartition",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_طبّق_نافذة": "imap_data_access.dependencies.map_windows.MapWindow",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_طبّق_نافذة_إلى_قسّم_اسم": "imap_data_access.dependencies.map_windows.MapWindow.to_partition_name",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_نافذة_باونداري": "imap_data_access.dependencies.map_windows.WindowBoundary",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_طبّق_نوافذ_نافذة_باونداري_إلى_تاريخ_ووقت": "imap_data_access.dependencies.map_windows.WindowBoundary.to_datetime",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_فاليداتيون_فاليدات_ديبيندينسي_يامل_فيرسيونس": "imap_data_access.dependencies.validation.validate_dependency_yaml_versions",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_فاليداتيون_فاليدات_ديبيندينسي_ياملس": "imap_data_access.dependencies.validation.validate_dependency_yamls",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_كوفيراج_بوينتينج_نوت_فاوند_خطأ": "imap_data_access.dependencies.coverage.PointingNotFoundError",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_كوفيراج_كوفيراج": "imap_data_access.dependencies.coverage.Coverage",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_كوفيراج_كوفيراج_خطأ": "imap_data_access.dependencies.coverage.CoverageError",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_كوفيراج_نومينال_كوفيراج": "imap_data_access.dependencies.coverage.nominal_coverage",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بروسيسينج_جوب_نود": "imap_data_access.dependencies.nodes.ProcessingJobNode",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بيانات_ساورك": "imap_data_access.dependencies.nodes.DataSource",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بيانات_نوع": "imap_data_access.dependencies.nodes.DataType",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_ديبيندينسي_نود": "imap_data_access.dependencies.nodes.DependencyNode",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_ديبيندينسي_نود_ديسيرياليز": "imap_data_access.dependencies.nodes.DependencyNode.deserialize",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_ديبيندينسي_نود_سيرياليز": "imap_data_access.dependencies.nodes.DependencyNode.serialize",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_نود": "imap_data_access.dependencies.nodes.Node",
    "آي_ماب_داتا_أكسس_ريبوينت_ريبوينت": "imap_data_access.repoint.Repoint",
    "آي_ماب_داتا_أكسس_ريبوينت_ريبوينت_كويري": "imap_data_access.repoint.repoint_query",
    "آي_ماب_داتا_أكسس_كلي_أضف_كويري_ارجس": "imap_data_access.cli.add_query_args",
    "آي_ماب_داتا_أكسس_كلي_مين": "imap_data_access.cli.main",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_SPICE_ملف_مسار": "imap_data_access.file_validation.SPICEFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_SPICE_ملف_مسار_كونستروكت_مسار": "imap_data_access.file_validation.SPICEFilePath.construct_path",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_SPICE_ملف_مسار_هل_فاليد_فور_بدء_تاريخ": "imap_data_access.file_validation.SPICEFilePath.is_valid_for_start_date",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_SPICE_ملف_مسار_يكستراكت_فيلينام_كومبونينتس": "imap_data_access.file_validation.SPICEFilePath.extract_filename_components",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار": "imap_data_access.file_validation.AncillaryFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار_جينيرات_فروم_ينبوتس": "imap_data_access.file_validation.AncillaryFilePath.generate_from_inputs",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار_فاليدات_فيلينام": "imap_data_access.file_validation.AncillaryFilePath.validate_filename",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار_كونستروكت_مسار": "imap_data_access.file_validation.AncillaryFilePath.construct_path",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار_هل_فاليد_فور_بدء_تاريخ": "imap_data_access.file_validation.AncillaryFilePath.is_valid_for_start_date",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار_يكستراكت_فيلينام_كومبونينتس": "imap_data_access.file_validation.AncillaryFilePath.extract_filename_components",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_جينيرات_يماب_ملف_مسار": "imap_data_access.file_validation.generate_imap_file_path",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_ديبيندينسي_ملف_مسار": "imap_data_access.file_validation.DependencyFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_ريليس_ملف_مسار": "imap_data_access.file_validation.ReleaseFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار": "imap_data_access.file_validation.ScienceFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_جينيرات_فروم_ينبوتس": "imap_data_access.file_validation.ScienceFilePath.generate_from_inputs",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_فاليدات_فيلينام": "imap_data_access.file_validation.ScienceFilePath.validate_filename",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_كونستروكت_مسار": "imap_data_access.file_validation.ScienceFilePath.construct_path",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_هل_فاليد_ريبوينتينج": "imap_data_access.file_validation.ScienceFilePath.is_valid_repointing",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_هل_فاليد_فور_بدء_تاريخ": "imap_data_access.file_validation.ScienceFilePath.is_valid_for_start_date",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_هل_فاليد_كر": "imap_data_access.file_validation.ScienceFilePath.is_valid_cr",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_يكستراكت_فيلينام_كومبونينتس": "imap_data_access.file_validation.ScienceFilePath.extract_filename_components",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_فيرسيون": "imap_data_access.file_validation.Version",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_فيرسيون_فروم_فيرسيون": "imap_data_access.file_validation.Version.from_version",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_فيرسيون_فيرسيون_ريجيكس": "imap_data_access.file_validation.Version.version_regex",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_فيرسيون_هل_فاليد_سينك_فيرسيون": "imap_data_access.file_validation.Version.is_valid_science_version",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_فيرسيون_هل_فاليد_فيرسيون": "imap_data_access.file_validation.Version.is_valid_version",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_فيرسيون_هل_فاليد_فيرسيون_مينور_فقط": "imap_data_access.file_validation.Version.is_valid_version_minor_only",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_كادينك_ملف_مسار": "imap_data_access.file_validation.CadenceFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_كويكلوك_ملف_مسار": "imap_data_access.file_validation.QuicklookFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_يماب_ملف_مسار": "imap_data_access.file_validation.ImapFilePath",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_يماب_ملف_مسار_كونستروكت_مسار": "imap_data_access.file_validation.ImapFilePath.construct_path",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_يماب_ملف_مسار_هل_فاليد_تاريخ": "imap_data_access.file_validation.ImapFilePath.is_valid_date",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_يماب_ملف_مسار_هل_فاليد_فور_بدء_تاريخ": "imap_data_access.file_validation.ImapFilePath.is_valid_for_start_date",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_يماب_ملف_مسار_هل_فاليد_فيرسيون": "imap_data_access.file_validation.ImapFilePath.is_valid_version",
    "آي_ماب_داتا_أكسس_وتيلس_ريليس_نوع": "imap_data_access.utils.ReleaseType",
    "آي_ماب_داتا_أكسس_ويبودا_جلب_باكيت_بيناري_بيانات_سكتيم": "imap_data_access.webpoda.get_packet_binary_data_sctime",
    "آي_ماب_داتا_أكسس_ويبودا_جلب_باكيت_تيميس_يرت": "imap_data_access.webpoda.get_packet_times_ert",
    "آي_ماب_داتا_أكسس_ويبودا_جلب_ريبوينت_ملف": "imap_data_access.webpoda.get_repoint_file",
    "آي_ماب_داتا_أكسس_ويبودا_دونلود_ديلي_بيانات": "imap_data_access.webpoda.download_daily_data",
    "آي_ماب_داتا_أكسس_ويبودا_دونلود_ريبوينتينج_بيانات": "imap_data_access.webpoda.download_repointing_data",
    "آي_ماب_داتا_أكسس_ويبودا_فورمات_حجم": "imap_data_access.webpoda.format_size",
    "آي_ماب_داتا_أكسس_ويبودا_كومبار_فيليس": "imap_data_access.webpoda.compare_files",
    "آي_ماب_داتا_أكسس_ويبودا_ملف_هاش": "imap_data_access.webpoda.file_hash",
    "آي_ماب_داتا_أكسس_يو_IMAP_بيانات_اكسيس_خطأ": "imap_data_access.io.IMAPDataAccessError",
    "آي_ماب_داتا_أكسس_يو_دونلود": "imap_data_access.io.download",
    "آي_ماب_داتا_أكسس_يو_ريبروسيس": "imap_data_access.io.reprocess",
    "آي_ماب_داتا_أكسس_يو_ريليس": "imap_data_access.io.release",
    "آي_ماب_داتا_أكسس_يو_سبيك_كويري": "imap_data_access.io.spice_query",
    "آي_ماب_داتا_أكسس_يو_كويري": "imap_data_access.io.query",
    "آي_ماب_داتا_أكسس_يو_وبلود": "imap_data_access.io.upload",
}

IMAP_DATA_ACCESS_CONSTS = {
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بيانات_نوع_SPICE": "imap_data_access.dependencies.nodes.DataType.SPICE",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بيانات_نوع_SPIN": "imap_data_access.dependencies.nodes.DataType.SPIN",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بيانات_نوع_انسيلاري": "imap_data_access.dependencies.nodes.DataType.ANCILLARY",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بيانات_نوع_ريبوينت": "imap_data_access.dependencies.nodes.DataType.REPOINT",
    "آي_ماب_داتا_أكسس_ديبيندينسيس_نوديس_بيانات_نوع_كوليكتيون": "imap_data_access.dependencies.nodes.DataType.COLLECTION",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار_VALID_فيرسيون_باتيرن": "imap_data_access.file_validation.AncillaryFilePath.VALID_VERSION_PATTERN",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_انسيلاري_ملف_مسار_فيلينام_كونفينتيون": "imap_data_access.file_validation.AncillaryFilePath.FILENAME_CONVENTION",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_VALID_فيرسيون_باتيرن": "imap_data_access.file_validation.ScienceFilePath.VALID_VERSION_PATTERN",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_سينك_ملف_مسار_فيلينام_كونفينتيون": "imap_data_access.file_validation.ScienceFilePath.FILENAME_CONVENTION",
    "آي_ماب_داتا_أكسس_ملف_فاليداتيون_يماب_ملف_مسار_VALID_فيرسيون_باتيرن": "imap_data_access.file_validation.ImapFilePath.VALID_VERSION_PATTERN",
    "آي_ماب_داتا_أكسس_ويبودا_سيستيم_ID": "imap_data_access.webpoda.SYSTEM_ID",
    "آي_ماب_داتا_أكسس_ويبودا_ويبودا_APID_URL": "imap_data_access.webpoda.WEBPODA_APID_URL",
}

IMPORT_MODULES = ['imap_data_access', 'imap_data_access.cli', 'imap_data_access.dependencies.config', 'imap_data_access.dependencies.coverage', 'imap_data_access.dependencies.map_windows', 'imap_data_access.dependencies.nodes', 'imap_data_access.dependencies.validation', 'imap_data_access.file_validation', 'imap_data_access.io', 'imap_data_access.processing_input', 'imap_data_access.repoint', 'imap_data_access.utils', 'imap_data_access.webpoda']
IMPORT_CHECK = r"(?<![\w.])(?:imap_data_access)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMAP_DATA_ACCESS_HELP = [
    "# imap_data_access - مكتبة imap_data_access للغة APL",
]

_IMAP_DATA_ACCESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imap_data_access_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMAP_DATA_ACCESS_CONSTS:
        return IMAP_DATA_ACCESS_CONSTS[word]
    if word in IMAP_DATA_ACCESS_FUNCS:
        return IMAP_DATA_ACCESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMAP_DATA_ACCESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMAP_DATA_ACCESS_TOKEN.sub(_imap_data_access_replace, text)
