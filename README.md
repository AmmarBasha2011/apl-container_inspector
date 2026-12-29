Last updated: 2026-12-07

# مكتبة container_inspector للغة APL

مكتبة container_inspector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `container_inspector`.

## التثبيت

```
عمار مكتبة تحميل container_inspector
```

أو من داخل مشروعك:

```apl
استورد container_inspector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `container_inspector`، فلازم تكون متسطبة:

```
pip install container-inspector
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 84، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونتينير_ينسبيكتور_دوكيرفيل_أضف_يكوالس_ور_ونكنون` | `container_inspector.dockerfile.add_equals_or_unknown` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_اليجنيد_ينستروكتيون_ويث_ديفيرينت_كوماند_خطأ` | `container_inspector.dockerfile.AlignedInstructionWithDifferentCommandError` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_جلب_دوكيرفيل` | `container_inspector.dockerfile.get_dockerfile` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_سطّح_دوكيرفيليس` | `container_inspector.dockerfile.flatten_dockerfiles` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_طابق_يماجيس_2_دوكيرفيليس` | `container_inspector.dockerfile.match_images2dockerfiles` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_طبّق_يماج_إلى_دوكيرفيل` | `container_inspector.dockerfile.map_image_to_dockerfile` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_كانوت_اليجن_يماج_إلى_دوكيرفيل_خطأ` | `container_inspector.dockerfile.CannotAlignImageToDockerfileError` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_كل_سترينجس_ين` | `container_inspector.dockerfile.all_strings_in` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_كلين_كريتيد_حسب` | `container_inspector.dockerfile.clean_created_by` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_كوليكت_دوكيرفيليس` | `container_inspector.dockerfile.collect_dockerfiles` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_نورماليزيد_لير_كوماند` | `container_inspector.dockerfile.normalized_layer_command` | دالة |
| `كونتينير_ينسبيكتور_دوكيرفيل_يماج_إلى_دوكيرفيل_اليجنمينت_خطأ` | `container_inspector.dockerfile.ImageToDockerfileAlignmentError` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_البين_ديتيلس` | `container_inspector.distro.get_alpine_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_بوسيبوكس_ديتيلس` | `container_inspector.distro.get_busybox_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_ديبيان_ديتيلس` | `container_inspector.distro.get_debian_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_ديستروليس_ديتيلس` | `container_inspector.distro.get_distroless_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_ربم_ديتيلس` | `container_inspector.distro.get_rpm_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_رهيل_ديتيلس` | `container_inspector.distro.get_rhel_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_سوس_ديتيلس` | `container_inspector.distro.get_suse_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_سينتوس_ديتيلس` | `container_inspector.distro.get_centos_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_جلب_فيدورا_ديتيلس` | `container_inspector.distro.get_fedora_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو` | `container_inspector.distro.Distro` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_إلى_قاموس` | `container_inspector.distro.Distro.to_dict` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_جد_فريبسد_ديتيلس` | `container_inspector.distro.Distro.find_freebsd_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_جد_لينوكس_ديتيلس` | `container_inspector.distro.Distro.find_linux_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_جد_نوافذ_ديتيلس` | `container_inspector.distro.Distro.find_windows_details` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_فروم_روتفس` | `container_inspector.distro.Distro.from_rootfs` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_فروم_ملف` | `container_inspector.distro.Distro.from_file` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_فروم_وس_ريليس_ملف` | `container_inspector.distro.Distro.from_os_release_file` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_كاتيجوريس` | `container_inspector.distro.Distro.categories` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_ميرج` | `container_inspector.distro.Distro.merge` | دالة |
| `كونتينير_ينسبيكتور_ديسترو_ديسترو_هل_ديبيان_باسيد` | `container_inspector.distro.Distro.is_debian_based` | دالة |
| `كونتينير_ينسبيكتور_روتفس_جد_روت` | `container_inspector.rootfs.find_root` | دالة |
| `كونتينير_ينسبيكتور_روتفس_جد_وهيتياوتس` | `container_inspector.rootfs.find_whiteouts` | دالة |
| `كونتينير_ينسبيكتور_روتفس_جلب_وهيتيبل_مسار` | `container_inspector.rootfs.get_whiteable_path` | دالة |
| `كونتينير_ينسبيكتور_روتفس_ريبويلد_روتفس` | `container_inspector.rootfs.rebuild_rootfs` | دالة |
| `كونتينير_ينسبيكتور_روتفس_كومبوت_مسار_ديبث` | `container_inspector.rootfs.compute_path_depth` | دالة |
| `كونتينير_ينسبيكتور_روتفس_هل_وهيتياوت_سبيسيال_ماركير` | `container_inspector.rootfs.is_whiteout_special_marker` | دالة |
| `كونتينير_ينسبيكتور_روتفس_هل_وهيتياوت_ماركير` | `container_inspector.rootfs.is_whiteout_marker` | دالة |
| `كونتينير_ينسبيكتور_روتفس_هل_وهيتياوت_وباكوي_ماركير` | `container_inspector.rootfs.is_whiteout_opaque_marker` | دالة |
| `كونتينير_ينسبيكتور_روتفس_ينكونسيستينت_ليرس_خطأ` | `container_inspector.rootfs.InconsistentLayersError` | دالة |
| `كونتينير_ينسبيكتور_كلي_جلب_يماجيس_فروم_دير_ور_تاربال` | `container_inspector.cli.get_images_from_dir_or_tarball` | دالة |
| `كونتينير_ينسبيكتور_هل_يماج_ور_لير_يد` | `container_inspector.is_image_or_layer_id` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_اس_بار_يد` | `container_inspector.utils.as_bare_id` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_جلب_كوماند` | `container_inspector.utils.get_command` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_جلب_لابيلس` | `container_inspector.utils.get_labels` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_حمّل_جسون` | `container_inspector.utils.load_json` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_شا_256_ديجيست` | `container_inspector.utils.sha256_digest` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_لوير_مفاتيح` | `container_inspector.utils.lower_keys` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_هل_ريلاتيف_مسار` | `container_inspector.utils.is_relative_path` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_يكستراكت_تار` | `container_inspector.utils.extract_tar` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_يكستراكت_تار_ويث_سيملينكس` | `container_inspector.utils.extract_tar_with_symlinks` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت` | `container_inspector.utils.ExtractEvent` | دالة |
| `كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_إلى_نص` | `container_inspector.utils.ExtractEvent.to_string` | دالة |
| `كونتينير_ينسبيكتور_يماج_إعداد_ميكسين` | `container_inspector.image.ConfigMixin` | دالة |
| `كونتينير_ينسبيكتور_يماج_إعداد_ميكسين_فروم_إعداد_بيانات` | `container_inspector.image.ConfigMixin.from_config_data` | دالة |
| `كونتينير_ينسبيكتور_يماج_ارتشيف_ميكسين` | `container_inspector.image.ArchiveMixin` | دالة |
| `كونتينير_ينسبيكتور_يماج_ارتشيف_ميكسين_ضبط_شا_256` | `container_inspector.image.ArchiveMixin.set_sha256` | دالة |
| `كونتينير_ينسبيكتور_يماج_اسيجن_هيستوري_إلى_ليرس` | `container_inspector.image.assign_history_to_layers` | دالة |
| `كونتينير_ينسبيكتور_يماج_جلب_تريميد_مسار` | `container_inspector.image.get_trimmed_path` | دالة |
| `كونتينير_ينسبيكتور_يماج_جلب_وسي_بلوب` | `container_inspector.image.get_oci_blob` | دالة |
| `كونتينير_ينسبيكتور_يماج_ريساورك` | `container_inspector.image.Resource` | دالة |
| `كونتينير_ينسبيكتور_يماج_ريساورك_إلى_قاموس` | `container_inspector.image.Resource.to_dict` | دالة |
| `كونتينير_ينسبيكتور_يماج_سطّح_يماجيس_بيانات` | `container_inspector.image.flatten_images_data` | دالة |
| `كونتينير_ينسبيكتور_يماج_لير` | `container_inspector.image.Layer` | دالة |
| `كونتينير_ينسبيكتور_يماج_لير_إلى_قاموس` | `container_inspector.image.Layer.to_dict` | دالة |
| `كونتينير_ينسبيكتور_يماج_لير_جلب_ريساورسيس` | `container_inspector.image.Layer.get_resources` | دالة |
| `كونتينير_ينسبيكتور_يماج_لير_جلب_ينستاليد_باكاجيس` | `container_inspector.image.Layer.get_installed_packages` | دالة |
| `كونتينير_ينسبيكتور_يماج_لير_يكستراكت` | `container_inspector.image.Layer.extract` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج` | `container_inspector.image.Image` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_إلى_قاموس` | `container_inspector.image.Image.to_dict` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جد_فورمات` | `container_inspector.image.Image.find_format` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جلب_اند_ضبط_ديسترو` | `container_inspector.image.Image.get_and_set_distro` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جلب_دوكير_يماجيس_فروم_دير` | `container_inspector.image.Image.get_docker_images_from_dir` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جلب_ليرس_ريساورسيس` | `container_inspector.image.Image.get_layers_resources` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جلب_وسي_يماجيس_فروم_دير` | `container_inspector.image.Image.get_oci_images_from_dir` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جلب_يماجيس_فروم_تاربال` | `container_inspector.image.Image.get_images_from_tarball` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جلب_يماجيس_فروم_دير` | `container_inspector.image.Image.get_images_from_dir` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_جلب_ينستاليد_باكاجيس` | `container_inspector.image.Image.get_installed_packages` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_سكواش` | `container_inspector.image.Image.squash` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_فروم_دوكير_مانيفيست_إعداد` | `container_inspector.image.Image.from_docker_manifest_config` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_كلينوب` | `container_inspector.image.Image.cleanup` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_يكستراكت` | `container_inspector.image.Image.extract` | دالة |
| `كونتينير_ينسبيكتور_يماج_يماج_يكستراكت_ليرس` | `container_inspector.image.Image.extract_layers` | دالة |
| `كونتينير_ينسبيكتور_EMPTY_ديجيست` | `container_inspector.EMPTY_DIGEST` | ثابت |
| `كونتينير_ينسبيكتور_EMPTY_شا256` | `container_inspector.EMPTY_SHA256` | ثابت |
| `كونتينير_ينسبيكتور_LAYER_TAR_FILE` | `container_inspector.LAYER_TAR_FILE` | ثابت |
| `كونتينير_ينسبيكتور_دوكيرفيل_TRACE` | `container_inspector.dockerfile.TRACE` | ثابت |
| `كونتينير_ينسبيكتور_ديسترو_TRACE` | `container_inspector.distro.TRACE` | ثابت |
| `كونتينير_ينسبيكتور_روتفس_TRACE` | `container_inspector.rootfs.TRACE` | ثابت |
| `كونتينير_ينسبيكتور_روتفس_وهيتياوت_بريفيكس` | `container_inspector.rootfs.WHITEOUT_PREFIX` | ثابت |
| `كونتينير_ينسبيكتور_روتفس_وهيتياوت_سبيسيال_بريفيكس` | `container_inspector.rootfs.WHITEOUT_SPECIAL_PREFIX` | ثابت |
| `كونتينير_ينسبيكتور_روتفس_وهيتياوت_وباكوي_بريفيكس` | `container_inspector.rootfs.WHITEOUT_OPAQUE_PREFIX` | ثابت |
| `كونتينير_ينسبيكتور_كلي_TRACE` | `container_inspector.cli.TRACE` | ثابت |
| `كونتينير_ينسبيكتور_مانيفيست_JSON_FILE` | `container_inspector.MANIFEST_JSON_FILE` | ثابت |
| `كونتينير_ينسبيكتور_وتيلس_TRACE` | `container_inspector.utils.TRACE` | ثابت |
| `كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_ERROR` | `container_inspector.utils.ExtractEvent.ERROR` | ثابت |
| `كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_INFO` | `container_inspector.utils.ExtractEvent.INFO` | ثابت |
| `كونتينير_ينسبيكتور_وتيلس_يكستراكت_يفينت_وارنينج` | `container_inspector.utils.ExtractEvent.WARNING` | ثابت |
| `كونتينير_ينسبيكتور_يماج_TRACE` | `container_inspector.image.TRACE` | ثابت |
| `كونتينير_ينسبيكتور_يماج_مانيفيست_JSON_FILE` | `container_inspector.image.MANIFEST_JSON_FILE` | ثابت |
