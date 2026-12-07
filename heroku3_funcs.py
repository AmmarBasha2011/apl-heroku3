"""مولّد تلقائياً — مكتبة heroku3 لـ APL.

مكتبة heroku3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية heroku3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HEROKU3_FUNCS = {
    "هيروكو_3_ابي_أقصى_مدى_يكسيديد": "heroku3.api.MaxRangeExceeded",
    "هيروكو_3_ابي_ريسبونس_خطأ": "heroku3.api.ResponseError",
    "هيروكو_3_ابي_معدل_حد_يكسيديد": "heroku3.api.RateLimitExceeded",
    "هيروكو_3_ابي_هيروكو": "heroku3.api.Heroku",
    "هيروكو_3_ابي_هيروكو_إنشاء_اب": "heroku3.api.Heroku.create_app",
    "هيروكو_3_ابي_هيروكو_إنشاء_ابسيتوب": "heroku3.api.Heroku.create_appsetup",
    "هيروكو_3_ابي_هيروكو_اب": "heroku3.api.Heroku.app",
    "هيروكو_3_ابي_هيروكو_ابس": "heroku3.api.Heroku.apps",
    "هيروكو_3_ابي_هيروكو_ادون_سيرفيسيس": "heroku3.api.Heroku.addon_services",
    "هيروكو_3_ابي_هيروكو_ادونس": "heroku3.api.Heroku.addons",
    "هيروكو_3_ابي_هيروكو_اكاونت": "heroku3.api.Heroku.account",
    "هيروكو_3_ابي_هيروكو_تدفق_اب_سجل": "heroku3.api.Heroku.stream_app_log",
    "هيروكو_3_ابي_هيروكو_جلب_اب_سجل": "heroku3.api.Heroku.get_app_log",
    "هيروكو_3_ابي_هيروكو_جلب_ابسيتوب": "heroku3.api.Heroku.get_appsetup",
    "هيروكو_3_ابي_هيروكو_حدّث_ابكونفيج": "heroku3.api.Heroku.update_appconfig",
    "هيروكو_3_ابي_هيروكو_راتيليميت_ريمينينج": "heroku3.api.Heroku.ratelimit_remaining",
    "هيروكو_3_ابي_هيروكو_شغّل_كوماند_عند_اب": "heroku3.api.Heroku.run_command_on_app",
    "هيروكو_3_ابي_هيروكو_فيتوريس": "heroku3.api.Heroku.features",
    "هيروكو_3_ابي_هيروكو_كور": "heroku3.api.HerokuCore",
    "هيروكو_3_ابي_هيروكو_كور_اوثينتيكات": "heroku3.api.HerokuCore.authenticate",
    "هيروكو_3_ابي_هيروكو_لابس": "heroku3.api.Heroku.labs",
    "هيروكو_3_ابي_هيروكو_مفاتيح": "heroku3.api.Heroku.keys",
    "هيروكو_3_ابي_هيروكو_وثاوثوريزاتيون": "heroku3.api.Heroku.oauthauthorization",
    "هيروكو_3_ابي_هيروكو_وثاوثوريزاتيون_إنشاء": "heroku3.api.Heroku.oauthauthorization_create",
    "هيروكو_3_ابي_هيروكو_وثاوثوريزاتيون_احذف": "heroku3.api.Heroku.oauthauthorization_delete",
    "هيروكو_3_ابي_هيروكو_وثاوثوريزاتيونس": "heroku3.api.Heroku.oauthauthorizations",
    "هيروكو_3_ابي_هيروكو_وثتوكين_إنشاء": "heroku3.api.Heroku.oauthtoken_create",
    "هيروكو_3_ابي_هيروكو_وثكلينت": "heroku3.api.Heroku.oauthclient",
    "هيروكو_3_ابي_هيروكو_وثكلينت_إنشاء": "heroku3.api.Heroku.oauthclient_create",
    "هيروكو_3_ابي_هيروكو_وثكلينت_احذف": "heroku3.api.Heroku.oauthclient_delete",
    "هيروكو_3_ابي_هيروكو_وثكلينتس": "heroku3.api.Heroku.oauthclients",
    "هيروكو_3_ابي_هيروكو_ينفويسيس": "heroku3.api.Heroku.invoices",
    "هيروكو_3_رينديزفاوس_رينديزفاوس": "heroku3.rendezvous.Rendezvous",
    "هيروكو_3_رينديزفاوس_رينديزفاوس_بدء": "heroku3.rendezvous.Rendezvous.start",
    "هيروكو_3_رينديزفاوس_ينفاليد_ريسبونس_فروم_رينديز_فاوس": "heroku3.rendezvous.InvalidResponseFromRendezVous",
    "هيروكو_3_ستروكتوريس_SSH_مفتاح_قائمة_ريساورك": "heroku3.structures.SSHKeyListResource",
    "هيروكو_3_ستروكتوريس_دينو_قائمة_ريساورك": "heroku3.structures.DynoListResource",
    "هيروكو_3_ستروكتوريس_دينو_نوع_قائمة_ريساورك": "heroku3.structures.DynoTypeListResource",
    "هيروكو_3_ستروكتوريس_فيلتيريد_قائمة_ريساورك": "heroku3.structures.FilteredListResource",
    "هيروكو_3_ستروكتوريس_فيلتيريد_قائمة_ريساورك_صفّي_فونك": "heroku3.structures.FilteredListResource.filter_func",
    "هيروكو_3_ستروكتوريس_فيلتيريد_مفتاح_قائمة_ريساورك_فاكتوري": "heroku3.structures.filtered_key_list_resource_factory",
    "هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك": "heroku3.structures.KeyedListResource",
    "هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_أضف": "heroku3.structures.KeyedListResource.add",
    "هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_ألحق": "heroku3.structures.KeyedListResource.append",
    "هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_احذف": "heroku3.structures.KeyedListResource.remove",
    "هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_تشانج_كونيكتيون": "heroku3.structures.KeyedListResource.change_connection",
    "هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_جلب": "heroku3.structures.KeyedListResource.get",
    "هيروكو_3_كور_تيست_كونيكتيون": "heroku3.core.test_connection",
    "هيروكو_3_كور_فروم_مفتاح": "heroku3.core.from_key",
    "هيروكو_3_موديلس_أساس_ريساورك": "heroku3.models.BaseResource",
    "هيروكو_3_موديلس_أساس_ريساورك_تشانج_كونيكتيون": "heroku3.models.BaseResource.change_connection",
    "هيروكو_3_موديلس_أساس_ريساورك_جديد_فروم_قاموس": "heroku3.models.BaseResource.new_from_dict",
    "هيروكو_3_موديلس_أساس_ريساورك_قاموس": "heroku3.models.BaseResource.dict",
    "هيروكو_3_موديلس_اب_اب": "heroku3.models.app.App",
    "هيروكو_3_موديلس_اب_اب_أضف_دومين": "heroku3.models.app.App.add_domain",
    "هيروكو_3_موديلس_اب_اب_أضف_سني_يندبوينت": "heroku3.models.app.App.add_sni_endpoint",
    "هيروكو_3_موديلس_اب_اب_أضف_كولابوراتور": "heroku3.models.app.App.add_collaborator",
    "هيروكو_3_موديلس_اب_اب_إعداد": "heroku3.models.app.App.config",
    "هيروكو_3_موديلس_اب_اب_إنشاء_بويلد": "heroku3.models.app.App.create_build",
    "هيروكو_3_موديلس_اب_اب_إنشاء_ترانسفير": "heroku3.models.app.App.create_transfer",
    "هيروكو_3_موديلس_اب_اب_إنشاء_ريليس": "heroku3.models.app.App.create_release",
    "هيروكو_3_موديلس_اب_اب_إنشاء_لوجدرين": "heroku3.models.app.App.create_logdrain",
    "هيروكو_3_موديلس_اب_اب_احذف": "heroku3.models.app.App.delete",
    "هيروكو_3_موديلس_اب_اب_احذف_ادون": "heroku3.models.app.App.remove_addon",
    "هيروكو_3_موديلس_اب_اب_احذف_ترانسفير": "heroku3.models.app.App.delete_transfer",
    "هيروكو_3_موديلس_اب_اب_احذف_دومين": "heroku3.models.app.App.remove_domain",
    "هيروكو_3_موديلس_اب_اب_احذف_سني_يندبوينت": "heroku3.models.app.App.remove_sni_endpoint",
    "هيروكو_3_موديلس_اب_اب_احذف_كولابوراتور": "heroku3.models.app.App.remove_collaborator",
    "هيروكو_3_موديلس_اب_اب_احذف_لوجدرين": "heroku3.models.app.App.remove_logdrain",
    "هيروكو_3_موديلس_اب_اب_ادونس": "heroku3.models.app.App.addons",
    "هيروكو_3_موديلس_اب_اب_باتش_ريسيز_فورماتيون_بروسيسيس": "heroku3.models.app.App.batch_resize_formation_processes",
    "هيروكو_3_موديلس_اب_اب_باتش_سكال_فورماتيون_بروسيسيس": "heroku3.models.app.App.batch_scale_formation_processes",
    "هيروكو_3_موديلس_اب_اب_بروسيس_فورماتيون": "heroku3.models.app.App.process_formation",
    "هيروكو_3_موديلس_اب_اب_بويلدباكس": "heroku3.models.app.App.buildpacks",
    "هيروكو_3_موديلس_اب_اب_بويلدس": "heroku3.models.app.App.builds",
    "هيروكو_3_موديلس_اب_اب_تدفق_سجل": "heroku3.models.app.App.stream_log",
    "هيروكو_3_موديلس_اب_اب_ترانسفير": "heroku3.models.app.AppTransfer",
    "هيروكو_3_موديلس_اب_اب_ترانسفير_احذف": "heroku3.models.app.AppTransfer.delete",
    "هيروكو_3_موديلس_اب_اب_ترانسفير_حدّث": "heroku3.models.app.AppTransfer.update",
    "هيروكو_3_موديلس_اب_اب_ترانسفيرس": "heroku3.models.app.App.transfers",
    "هيروكو_3_موديلس_اب_اب_جلب_دومين": "heroku3.models.app.App.get_domain",
    "هيروكو_3_موديلس_اب_اب_جلب_سجل": "heroku3.models.app.App.get_log",
    "هيروكو_3_موديلس_اب_اب_حدّث": "heroku3.models.app.App.update",
    "هيروكو_3_موديلس_اب_اب_حدّث_إعداد": "heroku3.models.app.App.update_config",
    "هيروكو_3_موديلس_اب_اب_حدّث_بويلدباكس": "heroku3.models.app.App.update_buildpacks",
    "هيروكو_3_موديلس_اب_اب_حدّث_سني_يندبوينت": "heroku3.models.app.App.update_sni_endpoint",
    "هيروكو_3_موديلس_اب_اب_حدّث_فيتور": "heroku3.models.app.App.update_feature",
    "هيروكو_3_موديلس_اب_اب_دومينس": "heroku3.models.app.App.domains",
    "هيروكو_3_موديلس_اب_اب_ديسابل_اكم": "heroku3.models.app.App.disable_acm",
    "هيروكو_3_موديلس_اب_اب_ديسابل_فيتور": "heroku3.models.app.App.disable_feature",
    "هيروكو_3_موديلس_اب_اب_ديسابل_مينتينانك_نمط": "heroku3.models.app.App.disable_maintenance_mode",
    "هيروكو_3_موديلس_اب_اب_ديستروي": "heroku3.models.app.App.destroy",
    "هيروكو_3_موديلس_اب_اب_دينوس": "heroku3.models.app.App.dynos",
    "هيروكو_3_موديلس_اب_اب_رولباك": "heroku3.models.app.App.rollback",
    "هيروكو_3_موديلس_اب_اب_ريستارت": "heroku3.models.app.App.restart",
    "هيروكو_3_موديلس_اب_اب_ريسيز_فورماتيون_بروسيس": "heroku3.models.app.App.resize_formation_process",
    "هيروكو_3_موديلس_اب_اب_ريفريش_اكم": "heroku3.models.app.App.refresh_acm",
    "هيروكو_3_موديلس_اب_اب_ريليسيس": "heroku3.models.app.App.releases",
    "هيروكو_3_موديلس_اب_اب_رينام": "heroku3.models.app.App.rename",
    "هيروكو_3_موديلس_اب_اب_سكال_فورماتيون_بروسيس": "heroku3.models.app.App.scale_formation_process",
    "هيروكو_3_موديلس_اب_اب_سلوج": "heroku3.models.app.App.slug",
    "هيروكو_3_موديلس_اب_اب_سني_يندبوينتس": "heroku3.models.app.App.sni_endpoints",
    "هيروكو_3_موديلس_اب_اب_شغّل_كوماند": "heroku3.models.app.App.run_command",
    "هيروكو_3_موديلس_اب_اب_شغّل_كوماند_ديتاتشيد": "heroku3.models.app.App.run_command_detached",
    "هيروكو_3_موديلس_اب_اب_فيتور": "heroku3.models.app.AppFeature",
    "هيروكو_3_موديلس_اب_اب_فيتور_حدّث": "heroku3.models.app.AppFeature.update",
    "هيروكو_3_موديلس_اب_اب_فيتور_ديسابل": "heroku3.models.app.AppFeature.disable",
    "هيروكو_3_موديلس_اب_اب_فيتور_ينابل": "heroku3.models.app.AppFeature.enable",
    "هيروكو_3_موديلس_اب_اب_فيتوريس": "heroku3.models.app.App.features",
    "هيروكو_3_موديلس_اب_اب_كولابوراتورس": "heroku3.models.app.App.collaborators",
    "هيروكو_3_موديلس_اب_اب_كيل_دينو": "heroku3.models.app.App.kill_dyno",
    "هيروكو_3_موديلس_اب_اب_لابس": "heroku3.models.app.App.labs",
    "هيروكو_3_موديلس_اب_اب_لوجدرينس": "heroku3.models.app.App.logdrains",
    "هيروكو_3_موديلس_اب_اب_ينابل_اكم": "heroku3.models.app.App.enable_acm",
    "هيروكو_3_موديلس_اب_اب_ينابل_فيتور": "heroku3.models.app.App.enable_feature",
    "هيروكو_3_موديلس_اب_اب_ينابل_مينتينانك_نمط": "heroku3.models.app.App.enable_maintenance_mode",
    "هيروكو_3_موديلس_اب_اب_ينستال_ادون": "heroku3.models.app.App.install_addon",
    "هيروكو_3_موديلس_اب_سيتوب_اب_سيتوب": "heroku3.models.app_setup.AppSetup",
    "هيروكو_3_موديلس_اب_سيتوب_بوست_ديبلوي": "heroku3.models.app_setup.PostDeploy",
    "هيروكو_3_موديلس_ادون_ادون": "heroku3.models.addon.Addon",
    "هيروكو_3_موديلس_ادون_ادون_احذف": "heroku3.models.addon.Addon.delete",
    "هيروكو_3_موديلس_ادون_ادون_وبجراد": "heroku3.models.addon.Addon.upgrade",
    "هيروكو_3_موديلس_اكاونت_اكاونت": "heroku3.models.account.Account",
    "هيروكو_3_موديلس_اكاونت_اكاونت_أضف_مفتاح": "heroku3.models.account.Account.add_key",
    "هيروكو_3_موديلس_اكاونت_اكاونت_احذف_مفتاح": "heroku3.models.account.Account.remove_key",
    "هيروكو_3_موديلس_اكاونت_اكاونت_تشانج_باسورد": "heroku3.models.account.Account.change_password",
    "هيروكو_3_موديلس_اكاونت_اكاونت_حدّث_فيتور": "heroku3.models.account.Account.update_feature",
    "هيروكو_3_موديلس_اكاونت_اكاونت_ديسابل_فيتور": "heroku3.models.account.Account.disable_feature",
    "هيروكو_3_موديلس_اكاونت_اكاونت_مفاتيح": "heroku3.models.account.Account.keys",
    "هيروكو_3_موديلس_اكاونت_اكاونت_ينابل_فيتور": "heroku3.models.account.Account.enable_feature",
    "هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور": "heroku3.models.account.feature.AccountFeature",
    "هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور_حدّث": "heroku3.models.account.feature.AccountFeature.update",
    "هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور_ديسابل": "heroku3.models.account.feature.AccountFeature.disable",
    "هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور_ينابل": "heroku3.models.account.feature.AccountFeature.enable",
    "هيروكو_3_موديلس_بريك": "heroku3.models.Price",
    "هيروكو_3_موديلس_بلان": "heroku3.models.Plan",
    "هيروكو_3_موديلس_بويلد_بويلد": "heroku3.models.build.Build",
    "هيروكو_3_موديلس_بويلد_بويلد_تدفق": "heroku3.models.build.Build.stream",
    "هيروكو_3_موديلس_بويلد_بويلد_جلب": "heroku3.models.build.Build.get",
    "هيروكو_3_موديلس_بويلدباك_بويلدباك": "heroku3.models.buildpack.Buildpack",
    "هيروكو_3_موديلس_بويلدباك_ينستالاتيون_بويلدباك_ينستالاتيون": "heroku3.models.buildpack_installation.BuildpackInstallation",
    "هيروكو_3_موديلس_تيم": "heroku3.models.Team",
    "هيروكو_3_موديلس_دومين_دومين": "heroku3.models.domain.Domain",
    "هيروكو_3_موديلس_دومين_دومين_احذف": "heroku3.models.domain.Domain.remove",
    "هيروكو_3_موديلس_دينو_دينو": "heroku3.models.dyno.Dyno",
    "هيروكو_3_موديلس_دينو_دينو_ريستارت": "heroku3.models.dyno.Dyno.restart",
    "هيروكو_3_موديلس_دينو_دينو_كيل": "heroku3.models.dyno.Dyno.kill",
    "هيروكو_3_موديلس_دينو_ريستارت_شغّل_استثناء": "heroku3.models.dyno.RestartRunException",
    "هيروكو_3_موديلس_ريجيون_ريجيون": "heroku3.models.region.Region",
    "هيروكو_3_موديلس_ريليس_ريليس": "heroku3.models.release.Release",
    "هيروكو_3_موديلس_ساورسيبلوب_ساورك_بلوب": "heroku3.models.sourceblob.SourceBlob",
    "هيروكو_3_موديلس_سباك": "heroku3.models.Space",
    "هيروكو_3_موديلس_ستاك": "heroku3.models.Stack",
    "هيروكو_3_موديلس_سل_سيرت_SSL_سيرت": "heroku3.models.ssl_cert.SSLCert",
    "هيروكو_3_موديلس_سلوج_سلوج": "heroku3.models.slug.Slug",
    "هيروكو_3_موديلس_سني_يندبوينت_SNI_يندبوينت": "heroku3.models.sni_endpoint.SNIEndpoint",
    "هيروكو_3_موديلس_فورماتيون_فورماتيون": "heroku3.models.formation.Formation",
    "هيروكو_3_موديلس_فورماتيون_فورماتيون_حدّث": "heroku3.models.formation.Formation.update",
    "هيروكو_3_موديلس_فورماتيون_فورماتيون_ريسيز": "heroku3.models.formation.Formation.resize",
    "هيروكو_3_موديلس_فورماتيون_فورماتيون_سكال": "heroku3.models.formation.Formation.scale",
    "هيروكو_3_موديلس_كولابوراتور_كولابوراتور": "heroku3.models.collaborator.Collaborator",
    "هيروكو_3_موديلس_كولابوراتور_كولابوراتور_احذف": "heroku3.models.collaborator.Collaborator.remove",
    "هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس": "heroku3.models.configvars.ConfigVars",
    "هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_إلى_قاموس": "heroku3.models.configvars.ConfigVars.to_dict",
    "هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_جديد_فروم_قاموس": "heroku3.models.configvars.ConfigVars.new_from_dict",
    "هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_حدّث": "heroku3.models.configvars.ConfigVars.update",
    "هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_قاموس": "heroku3.models.configvars.ConfigVars.dict",
    "هيروكو_3_موديلس_لوجدرين_سجل_درين": "heroku3.models.logdrain.LogDrain",
    "هيروكو_3_موديلس_لوجدرين_سجل_درين_احذف": "heroku3.models.logdrain.LogDrain.remove",
    "هيروكو_3_موديلس_لوجسيسيون_سجل_سيسيون": "heroku3.models.logsession.LogSession",
    "هيروكو_3_موديلس_لوجسيسيون_سجل_سيسيون_تدفق": "heroku3.models.logsession.LogSession.stream",
    "هيروكو_3_موديلس_لوجسيسيون_سجل_سيسيون_جلب": "heroku3.models.logsession.LogSession.get",
    "هيروكو_3_موديلس_معدل_حد": "heroku3.models.RateLimit",
    "هيروكو_3_موديلس_مفتاح_مفتاح": "heroku3.models.key.Key",
    "هيروكو_3_موديلس_مفتاح_مفتاح_احذف": "heroku3.models.key.Key.delete",
    "هيروكو_3_موديلس_وث_O_اوث_اوثوريزاتيون": "heroku3.models.oauth.OAuthAuthorization",
    "هيروكو_3_موديلس_وث_O_اوث_اوثوريزاتيون_احذف": "heroku3.models.oauth.OAuthAuthorization.delete",
    "هيروكو_3_موديلس_وث_O_اوث_توكين": "heroku3.models.oauth.OAuthToken",
    "هيروكو_3_موديلس_وث_O_اوث_كلينت": "heroku3.models.oauth.OAuthClient",
    "هيروكو_3_موديلس_وث_O_اوث_كلينت_احذف": "heroku3.models.oauth.OAuthClient.delete",
    "هيروكو_3_موديلس_وث_O_اوث_كلينت_حدّث": "heroku3.models.oauth.OAuthClient.update",
    "هيروكو_3_موديلس_وث_اكسيس_توكين": "heroku3.models.oauth.AccessToken",
    "هيروكو_3_موديلس_وث_جرانت": "heroku3.models.oauth.Grant",
    "هيروكو_3_موديلس_وث_ريفريش_توكين": "heroku3.models.oauth.RefreshToken",
    "هيروكو_3_موديلس_وث_سيسيون": "heroku3.models.oauth.Session",
    "هيروكو_3_موديلس_ورجانيزاتيون": "heroku3.models.Organization",
    "هيروكو_3_موديلس_وسير": "heroku3.models.User",
    "هيروكو_3_موديلس_ينفويك_ينفويك": "heroku3.models.invoice.Invoice",
    "هيروكو_3_هيلبيرس_إلى_بيثون": "heroku3.helpers.to_python",
    "هيروكو_3_هيلبيرس_فاليدات_اسم": "heroku3.helpers.validate_name",
    "هيروكو_3_هيلبيرس_هل_كوليكتيون": "heroku3.helpers.is_collection",
    "هيروكو_3_يكسيبتيونس_ينفاليد_اسم_استثناء": "heroku3.exceptions.InvalidNameException",
}

HEROKU3_CONSTS = {
    "هيروكو_3_ابي_هيروكو_URL": "heroku3.api.HEROKU_URL",
}

IMPORT_MODULES = ['heroku3', 'heroku3.api', 'heroku3.core', 'heroku3.exceptions', 'heroku3.helpers', 'heroku3.models', 'heroku3.models.account', 'heroku3.models.account.feature', 'heroku3.models.addon', 'heroku3.models.app', 'heroku3.models.app_setup', 'heroku3.models.build', 'heroku3.models.buildpack', 'heroku3.models.buildpack_installation', 'heroku3.models.collaborator', 'heroku3.models.configvars', 'heroku3.models.domain', 'heroku3.models.dyno', 'heroku3.models.formation', 'heroku3.models.invoice', 'heroku3.models.key', 'heroku3.models.logdrain', 'heroku3.models.logsession', 'heroku3.models.oauth', 'heroku3.models.region', 'heroku3.models.release', 'heroku3.models.slug', 'heroku3.models.sni_endpoint', 'heroku3.models.sourceblob', 'heroku3.models.ssl_cert', 'heroku3.rendezvous', 'heroku3.structures']
IMPORT_CHECK = r"(?<![\w.])(?:heroku3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HEROKU3_HELP = [
    "# heroku3 - مكتبة heroku3 للغة APL",
]

_HEROKU3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _heroku3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HEROKU3_CONSTS:
        return HEROKU3_CONSTS[word]
    if word in HEROKU3_FUNCS:
        return HEROKU3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HEROKU3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HEROKU3_TOKEN.sub(_heroku3_replace, text)
