"""مولّد تلقائياً — مكتبة container_inspector لـ APL.

مكتبة container_inspector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية container_inspector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTAINER_INSPECTOR_FUNCS = {
    "كونتينير_ينسبيكتور_دوكيرفيل_أضف_يكوالس_ور_ونكنون": "container_inspector.dockerfile.add_equals_or_unknown",
    "كونتينير_ينسبيكتور_دوكيرفيل_اليجنيد_ينستروكتيون_ويث_ديفيرينت_كوماند_خطأ": "container_inspector.dockerfile.AlignedInstructionWithDifferentCommandError",
    "كونتينير_ينسبيكتور_دوكيرفيل_جلب_دوكيرفيل": "container_inspector.dockerfile.get_dockerfile",
    "كونتينير_ينسبيكتور_دوكيرفيل_سطّح_دوكيرفيليس": "container_inspector.dockerfile.flatten_dockerfiles",
    "كونتينير_ينسبيكتور_دوكيرفيل_طابق_يماجيس_2_دوكيرفيليس": "container_inspector.dockerfile.match_images2dockerfiles",
    "كونتينير_ينسبيكتور_دوكيرفيل_طبّق_يماج_إلى_دوكيرفيل": "container_inspector.dockerfile.map_image_to_dockerfile",
    "كونتينير_ينسبيكتور_دوكيرفيل_كانوت_اليجن_يماج_إلى_دوكيرفيل_خطأ": "container_inspector.dockerfile.CannotAlignImageToDockerfileError",
    "كونتينير_ينسبيكتور_دوكيرفيل_كل_سترينجس_ين": "container_inspector.dockerfile.all_strings_in",
    "كونتينير_ينسبيكتور_دوكيرفيل_كلين_كريتيد_حسب": "container_inspector.dockerfile.clean_created_by",
    "كونتينير_ينسبيكتور_دوكيرفيل_كوليكت_دوكيرفيليس": "container_inspector.dockerfile.collect_dockerfiles",
    "كونتينير_ينسبيكتور_دوكيرفيل_نورماليزيد_لير_كوماند": "container_inspector.dockerfile.normalized_layer_command",
    "كونتينير_ينسبيكتور_دوكيرفيل_يماج_إلى_دوكيرفيل_اليجنمينت_خطأ": "container_inspector.dockerfile.ImageToDockerfileAlignmentError",
    "كونتينير_ينسبيكتور_ديسترو_جلب_البين_ديتيلس": "container_inspector.distro.get_alpine_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_بوسيبوكس_ديتيلس": "container_inspector.distro.get_busybox_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_ديبيان_ديتيلس": "container_inspector.distro.get_debian_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_ديستروليس_ديتيلس": "container_inspector.distro.get_distroless_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_ربم_ديتيلس": "container_inspector.distro.get_rpm_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_رهيل_ديتيلس": "container_inspector.distro.get_rhel_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_سوس_ديتيلس": "container_inspector.distro.get_suse_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_سينتوس_ديتيلس": "container_inspector.distro.get_centos_details",
    "كونتينير_ينسبيكتور_ديسترو_جلب_فيدورا_ديتيلس": "container_inspector.distro.get_fedora_details",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو": "container_inspector.distro.Distro",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_إلى_قاموس": "container_inspector.distro.Distro.to_dict",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_جد_فريبسد_ديتيلس": "container_inspector.distro.Distro.find_freebsd_details",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_جد_لينوكس_ديتيلس": "container_inspector.distro.Distro.find_linux_details",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_جد_نوافذ_ديتيلس": "container_inspector.distro.Distro.find_windows_details",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_فروم_روتفس": "container_inspector.distro.Distro.from_rootfs",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_فروم_ملف": "container_inspector.distro.Distro.from_file",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_فروم_وس_ريليس_ملف": "container_inspector.distro.Distro.from_os_release_file",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_كاتيجوريس": "container_inspector.distro.Distro.categories",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_ميرج": "container_inspector.distro.Distro.merge",
    "كونتينير_ينسبيكتور_ديسترو_ديسترو_هل_ديبيان_باسيد": "container_inspector.distro.Distro.is_debian_based",
    "كونتينير_ينسبيكتور_روتفس_جد_روت": "container_inspector.rootfs.find_root",
    "كونتينير_ينسبيكتور_روتفس_جد_وهيتياوتس": "container_inspector.rootfs.find_whiteouts",
    "كونتينير_ينسبيكتور_روتفس_جلب_وهيتيبل_مسار": "container_inspector.rootfs.get_whiteable_path",
    "كونتينير_ينسبيكتور_روتفس_ريبويلد_روتفس": "container_inspector.rootfs.rebuild_rootfs",
    "كونتينير_ينسبيكتور_روتفس_كومبوت_مسار_ديبث": "container_inspector.rootfs.compute_path_depth",
    "كونتينير_ينسبيكتور_روتفس_هل_وهيتياوت_سبيسيال_ماركير": "container_inspector.rootfs.is_whiteout_special_marker",
    "كونتينير_ينسبيكتور_روتفس_هل_وهيتياوت_ماركير": "container_inspector.rootfs.is_whiteout_marker",
    "كونتينير_ينسبيكتور_روتفس_هل_وهيتياوت_وباكوي_ماركير": "container_inspector.rootfs.is_whiteout_opaque_marker",
    "كونتينير_ينسبيكتور_روتفس_ينكونسيستينت_ليرس_خطأ": "container_inspector.rootfs.InconsistentLayersError",
    "كونتينير_ينسبيكتور_كلي_جلب_يماجيس_فروم_دير_ور_تاربال": "container_inspector.cli.get_images_from_dir_or_tarball",
    "كونتينير_ينسبيكتور_هل_يماج_ور_لير_يد": "container_inspector.is_image_or_layer_id",
    "كونتينير_ينسبيكتور_وتيلس_اس_بار_يد": "container_inspector.utils.as_bare_id",
    "كونتينير_ينسبيكتور_وتيلس_جلب_كوماند": "container_inspector.utils.get_command",
    "كونتينير_ينسبيكتور_وتيلس_جلب_لابيلس": "container_inspector.utils.get_labels",
    "كونتينير_ينسبيكتور_وتيلس_حمّل_جسون": "container_inspector.utils.load_json",
    "كونتينير_ينسبيكتور_وتيلس_شا_256_ديجيست": "container_inspector.utils.sha256_digest",
    "كونتينير_ينسبيكتور_وتيلس_لوير_مفاتيح": "container_inspector.utils.lower_keys",
    "كونتينير_ينسبيكتور_وتيلس_هل_ريلاتيف_مسار": "container_inspector.utils.is_relative_path",
    "كونتينير_ينسبيكتور_وتيلس_يكستراكت_تار": "container_inspector.utils.extract_tar",
    "كونتينير_ينسبيكتور_وتيلس_يكستراكت_تار_ويث_سيملينكس": "container_inspector.utils.extract_tar_with_symlinks",
    "كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت": "container_inspector.utils.ExtractEvent",
    "كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_إلى_نص": "container_inspector.utils.ExtractEvent.to_string",
    "كونتينير_ينسبيكتور_يماج_إعداد_ميكسين": "container_inspector.image.ConfigMixin",
    "كونتينير_ينسبيكتور_يماج_إعداد_ميكسين_فروم_إعداد_بيانات": "container_inspector.image.ConfigMixin.from_config_data",
    "كونتينير_ينسبيكتور_يماج_ارتشيف_ميكسين": "container_inspector.image.ArchiveMixin",
    "كونتينير_ينسبيكتور_يماج_ارتشيف_ميكسين_ضبط_شا_256": "container_inspector.image.ArchiveMixin.set_sha256",
    "كونتينير_ينسبيكتور_يماج_اسيجن_هيستوري_إلى_ليرس": "container_inspector.image.assign_history_to_layers",
    "كونتينير_ينسبيكتور_يماج_جلب_تريميد_مسار": "container_inspector.image.get_trimmed_path",
    "كونتينير_ينسبيكتور_يماج_جلب_وسي_بلوب": "container_inspector.image.get_oci_blob",
    "كونتينير_ينسبيكتور_يماج_ريساورك": "container_inspector.image.Resource",
    "كونتينير_ينسبيكتور_يماج_ريساورك_إلى_قاموس": "container_inspector.image.Resource.to_dict",
    "كونتينير_ينسبيكتور_يماج_سطّح_يماجيس_بيانات": "container_inspector.image.flatten_images_data",
    "كونتينير_ينسبيكتور_يماج_لير": "container_inspector.image.Layer",
    "كونتينير_ينسبيكتور_يماج_لير_إلى_قاموس": "container_inspector.image.Layer.to_dict",
    "كونتينير_ينسبيكتور_يماج_لير_جلب_ريساورسيس": "container_inspector.image.Layer.get_resources",
    "كونتينير_ينسبيكتور_يماج_لير_جلب_ينستاليد_باكاجيس": "container_inspector.image.Layer.get_installed_packages",
    "كونتينير_ينسبيكتور_يماج_لير_يكستراكت": "container_inspector.image.Layer.extract",
    "كونتينير_ينسبيكتور_يماج_يماج": "container_inspector.image.Image",
    "كونتينير_ينسبيكتور_يماج_يماج_إلى_قاموس": "container_inspector.image.Image.to_dict",
    "كونتينير_ينسبيكتور_يماج_يماج_جد_فورمات": "container_inspector.image.Image.find_format",
    "كونتينير_ينسبيكتور_يماج_يماج_جلب_اند_ضبط_ديسترو": "container_inspector.image.Image.get_and_set_distro",
    "كونتينير_ينسبيكتور_يماج_يماج_جلب_دوكير_يماجيس_فروم_دير": "container_inspector.image.Image.get_docker_images_from_dir",
    "كونتينير_ينسبيكتور_يماج_يماج_جلب_ليرس_ريساورسيس": "container_inspector.image.Image.get_layers_resources",
    "كونتينير_ينسبيكتور_يماج_يماج_جلب_وسي_يماجيس_فروم_دير": "container_inspector.image.Image.get_oci_images_from_dir",
    "كونتينير_ينسبيكتور_يماج_يماج_جلب_يماجيس_فروم_تاربال": "container_inspector.image.Image.get_images_from_tarball",
    "كونتينير_ينسبيكتور_يماج_يماج_جلب_يماجيس_فروم_دير": "container_inspector.image.Image.get_images_from_dir",
    "كونتينير_ينسبيكتور_يماج_يماج_جلب_ينستاليد_باكاجيس": "container_inspector.image.Image.get_installed_packages",
    "كونتينير_ينسبيكتور_يماج_يماج_سكواش": "container_inspector.image.Image.squash",
    "كونتينير_ينسبيكتور_يماج_يماج_فروم_دوكير_مانيفيست_إعداد": "container_inspector.image.Image.from_docker_manifest_config",
    "كونتينير_ينسبيكتور_يماج_يماج_كلينوب": "container_inspector.image.Image.cleanup",
    "كونتينير_ينسبيكتور_يماج_يماج_يكستراكت": "container_inspector.image.Image.extract",
    "كونتينير_ينسبيكتور_يماج_يماج_يكستراكت_ليرس": "container_inspector.image.Image.extract_layers",
}

CONTAINER_INSPECTOR_CONSTS = {
    "كونتينير_ينسبيكتور_EMPTY_ديجيست": "container_inspector.EMPTY_DIGEST",
    "كونتينير_ينسبيكتور_EMPTY_شا256": "container_inspector.EMPTY_SHA256",
    "كونتينير_ينسبيكتور_LAYER_TAR_FILE": "container_inspector.LAYER_TAR_FILE",
    "كونتينير_ينسبيكتور_دوكيرفيل_TRACE": "container_inspector.dockerfile.TRACE",
    "كونتينير_ينسبيكتور_ديسترو_TRACE": "container_inspector.distro.TRACE",
    "كونتينير_ينسبيكتور_روتفس_TRACE": "container_inspector.rootfs.TRACE",
    "كونتينير_ينسبيكتور_روتفس_وهيتياوت_بريفيكس": "container_inspector.rootfs.WHITEOUT_PREFIX",
    "كونتينير_ينسبيكتور_روتفس_وهيتياوت_سبيسيال_بريفيكس": "container_inspector.rootfs.WHITEOUT_SPECIAL_PREFIX",
    "كونتينير_ينسبيكتور_روتفس_وهيتياوت_وباكوي_بريفيكس": "container_inspector.rootfs.WHITEOUT_OPAQUE_PREFIX",
    "كونتينير_ينسبيكتور_كلي_TRACE": "container_inspector.cli.TRACE",
    "كونتينير_ينسبيكتور_مانيفيست_JSON_FILE": "container_inspector.MANIFEST_JSON_FILE",
    "كونتينير_ينسبيكتور_وتيلس_TRACE": "container_inspector.utils.TRACE",
    "كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_ERROR": "container_inspector.utils.ExtractEvent.ERROR",
    "كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_INFO": "container_inspector.utils.ExtractEvent.INFO",
    "كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_وارنينج": "container_inspector.utils.ExtractEvent.WARNING",
    "كونتينير_ينسبيكتور_يماج_TRACE": "container_inspector.image.TRACE",
    "كونتينير_ينسبيكتور_يماج_مانيفيست_JSON_FILE": "container_inspector.image.MANIFEST_JSON_FILE",
}

IMPORT_MODULES = ['container_inspector', 'container_inspector.cli', 'container_inspector.distro', 'container_inspector.dockerfile', 'container_inspector.image', 'container_inspector.rootfs', 'container_inspector.utils']
IMPORT_CHECK = r"(?<![\w.])(?:container_inspector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTAINER_INSPECTOR_HELP = [
    "# container_inspector - مكتبة container_inspector للغة APL",
]

_CONTAINER_INSPECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _container_inspector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTAINER_INSPECTOR_CONSTS:
        return CONTAINER_INSPECTOR_CONSTS[word]
    if word in CONTAINER_INSPECTOR_FUNCS:
        return CONTAINER_INSPECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTAINER_INSPECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTAINER_INSPECTOR_TOKEN.sub(_container_inspector_replace, text)
