# مكتبة heroku3 للغة APL

مكتبة heroku3 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `heroku3`.

## التثبيت

```
عمار مكتبة تحميل heroku3
```

أو من داخل مشروعك:

```apl
استورد heroku3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `heroku3`، فلازم تكون متسطبة:

```
pip install heroku3
```

## الكلمات اللي بتضيفها

**193 عنصراً عربياً** (الدوال: 192، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيروكو_3_ابي_أقصى_مدى_يكسيديد` | `heroku3.api.MaxRangeExceeded` | دالة |
| `هيروكو_3_ابي_ريسبونس_خطأ` | `heroku3.api.ResponseError` | دالة |
| `هيروكو_3_ابي_معدل_حد_يكسيديد` | `heroku3.api.RateLimitExceeded` | دالة |
| `هيروكو_3_ابي_هيروكو` | `heroku3.api.Heroku` | دالة |
| `هيروكو_3_ابي_هيروكو_إنشاء_اب` | `heroku3.api.Heroku.create_app` | دالة |
| `هيروكو_3_ابي_هيروكو_إنشاء_ابسيتوب` | `heroku3.api.Heroku.create_appsetup` | دالة |
| `هيروكو_3_ابي_هيروكو_اب` | `heroku3.api.Heroku.app` | دالة |
| `هيروكو_3_ابي_هيروكو_ابس` | `heroku3.api.Heroku.apps` | دالة |
| `هيروكو_3_ابي_هيروكو_ادون_سيرفيسيس` | `heroku3.api.Heroku.addon_services` | دالة |
| `هيروكو_3_ابي_هيروكو_ادونس` | `heroku3.api.Heroku.addons` | دالة |
| `هيروكو_3_ابي_هيروكو_اكاونت` | `heroku3.api.Heroku.account` | دالة |
| `هيروكو_3_ابي_هيروكو_تدفق_اب_سجل` | `heroku3.api.Heroku.stream_app_log` | دالة |
| `هيروكو_3_ابي_هيروكو_جلب_اب_سجل` | `heroku3.api.Heroku.get_app_log` | دالة |
| `هيروكو_3_ابي_هيروكو_جلب_ابسيتوب` | `heroku3.api.Heroku.get_appsetup` | دالة |
| `هيروكو_3_ابي_هيروكو_حدّث_ابكونفيج` | `heroku3.api.Heroku.update_appconfig` | دالة |
| `هيروكو_3_ابي_هيروكو_راتيليميت_ريمينينج` | `heroku3.api.Heroku.ratelimit_remaining` | دالة |
| `هيروكو_3_ابي_هيروكو_شغّل_كوماند_عند_اب` | `heroku3.api.Heroku.run_command_on_app` | دالة |
| `هيروكو_3_ابي_هيروكو_فيتوريس` | `heroku3.api.Heroku.features` | دالة |
| `هيروكو_3_ابي_هيروكو_كور` | `heroku3.api.HerokuCore` | دالة |
| `هيروكو_3_ابي_هيروكو_كور_اوثينتيكات` | `heroku3.api.HerokuCore.authenticate` | دالة |
| `هيروكو_3_ابي_هيروكو_لابس` | `heroku3.api.Heroku.labs` | دالة |
| `هيروكو_3_ابي_هيروكو_مفاتيح` | `heroku3.api.Heroku.keys` | دالة |
| `هيروكو_3_ابي_هيروكو_وثاوثوريزاتيون` | `heroku3.api.Heroku.oauthauthorization` | دالة |
| `هيروكو_3_ابي_هيروكو_وثاوثوريزاتيون_إنشاء` | `heroku3.api.Heroku.oauthauthorization_create` | دالة |
| `هيروكو_3_ابي_هيروكو_وثاوثوريزاتيون_احذف` | `heroku3.api.Heroku.oauthauthorization_delete` | دالة |
| `هيروكو_3_ابي_هيروكو_وثاوثوريزاتيونس` | `heroku3.api.Heroku.oauthauthorizations` | دالة |
| `هيروكو_3_ابي_هيروكو_وثتوكين_إنشاء` | `heroku3.api.Heroku.oauthtoken_create` | دالة |
| `هيروكو_3_ابي_هيروكو_وثكلينت` | `heroku3.api.Heroku.oauthclient` | دالة |
| `هيروكو_3_ابي_هيروكو_وثكلينت_إنشاء` | `heroku3.api.Heroku.oauthclient_create` | دالة |
| `هيروكو_3_ابي_هيروكو_وثكلينت_احذف` | `heroku3.api.Heroku.oauthclient_delete` | دالة |
| `هيروكو_3_ابي_هيروكو_وثكلينتس` | `heroku3.api.Heroku.oauthclients` | دالة |
| `هيروكو_3_ابي_هيروكو_ينفويسيس` | `heroku3.api.Heroku.invoices` | دالة |
| `هيروكو_3_رينديزفاوس_رينديزفاوس` | `heroku3.rendezvous.Rendezvous` | دالة |
| `هيروكو_3_رينديزفاوس_رينديزفاوس_بدء` | `heroku3.rendezvous.Rendezvous.start` | دالة |
| `هيروكو_3_رينديزفاوس_ينفاليد_ريسبونس_فروم_رينديز_فاوس` | `heroku3.rendezvous.InvalidResponseFromRendezVous` | دالة |
| `هيروكو_3_ستروكتوريس_SSH_مفتاح_قائمة_ريساورك` | `heroku3.structures.SSHKeyListResource` | دالة |
| `هيروكو_3_ستروكتوريس_دينو_قائمة_ريساورك` | `heroku3.structures.DynoListResource` | دالة |
| `هيروكو_3_ستروكتوريس_دينو_نوع_قائمة_ريساورك` | `heroku3.structures.DynoTypeListResource` | دالة |
| `هيروكو_3_ستروكتوريس_فيلتيريد_قائمة_ريساورك` | `heroku3.structures.FilteredListResource` | دالة |
| `هيروكو_3_ستروكتوريس_فيلتيريد_قائمة_ريساورك_صفّي_فونك` | `heroku3.structures.FilteredListResource.filter_func` | دالة |
| `هيروكو_3_ستروكتوريس_فيلتيريد_مفتاح_قائمة_ريساورك_فاكتوري` | `heroku3.structures.filtered_key_list_resource_factory` | دالة |
| `هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك` | `heroku3.structures.KeyedListResource` | دالة |
| `هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_أضف` | `heroku3.structures.KeyedListResource.add` | دالة |
| `هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_ألحق` | `heroku3.structures.KeyedListResource.append` | دالة |
| `هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_احذف` | `heroku3.structures.KeyedListResource.remove` | دالة |
| `هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_تشانج_كونيكتيون` | `heroku3.structures.KeyedListResource.change_connection` | دالة |
| `هيروكو_3_ستروكتوريس_كيد_قائمة_ريساورك_جلب` | `heroku3.structures.KeyedListResource.get` | دالة |
| `هيروكو_3_كور_تيست_كونيكتيون` | `heroku3.core.test_connection` | دالة |
| `هيروكو_3_كور_فروم_مفتاح` | `heroku3.core.from_key` | دالة |
| `هيروكو_3_موديلس_أساس_ريساورك` | `heroku3.models.BaseResource` | دالة |
| `هيروكو_3_موديلس_أساس_ريساورك_تشانج_كونيكتيون` | `heroku3.models.BaseResource.change_connection` | دالة |
| `هيروكو_3_موديلس_أساس_ريساورك_جديد_فروم_قاموس` | `heroku3.models.BaseResource.new_from_dict` | دالة |
| `هيروكو_3_موديلس_أساس_ريساورك_قاموس` | `heroku3.models.BaseResource.dict` | دالة |
| `هيروكو_3_موديلس_اب_اب` | `heroku3.models.app.App` | دالة |
| `هيروكو_3_موديلس_اب_اب_أضف_دومين` | `heroku3.models.app.App.add_domain` | دالة |
| `هيروكو_3_موديلس_اب_اب_أضف_سني_يندبوينت` | `heroku3.models.app.App.add_sni_endpoint` | دالة |
| `هيروكو_3_موديلس_اب_اب_أضف_كولابوراتور` | `heroku3.models.app.App.add_collaborator` | دالة |
| `هيروكو_3_موديلس_اب_اب_إعداد` | `heroku3.models.app.App.config` | دالة |
| `هيروكو_3_موديلس_اب_اب_إنشاء_بويلد` | `heroku3.models.app.App.create_build` | دالة |
| `هيروكو_3_موديلس_اب_اب_إنشاء_ترانسفير` | `heroku3.models.app.App.create_transfer` | دالة |
| `هيروكو_3_موديلس_اب_اب_إنشاء_ريليس` | `heroku3.models.app.App.create_release` | دالة |
| `هيروكو_3_موديلس_اب_اب_إنشاء_لوجدرين` | `heroku3.models.app.App.create_logdrain` | دالة |
| `هيروكو_3_موديلس_اب_اب_احذف` | `heroku3.models.app.App.delete` | دالة |
| `هيروكو_3_موديلس_اب_اب_احذف_ادون` | `heroku3.models.app.App.remove_addon` | دالة |
| `هيروكو_3_موديلس_اب_اب_احذف_ترانسفير` | `heroku3.models.app.App.delete_transfer` | دالة |
| `هيروكو_3_موديلس_اب_اب_احذف_دومين` | `heroku3.models.app.App.remove_domain` | دالة |
| `هيروكو_3_موديلس_اب_اب_احذف_سني_يندبوينت` | `heroku3.models.app.App.remove_sni_endpoint` | دالة |
| `هيروكو_3_موديلس_اب_اب_احذف_كولابوراتور` | `heroku3.models.app.App.remove_collaborator` | دالة |
| `هيروكو_3_موديلس_اب_اب_احذف_لوجدرين` | `heroku3.models.app.App.remove_logdrain` | دالة |
| `هيروكو_3_موديلس_اب_اب_ادونس` | `heroku3.models.app.App.addons` | دالة |
| `هيروكو_3_موديلس_اب_اب_باتش_ريسيز_فورماتيون_بروسيسيس` | `heroku3.models.app.App.batch_resize_formation_processes` | دالة |
| `هيروكو_3_موديلس_اب_اب_باتش_سكال_فورماتيون_بروسيسيس` | `heroku3.models.app.App.batch_scale_formation_processes` | دالة |
| `هيروكو_3_موديلس_اب_اب_بروسيس_فورماتيون` | `heroku3.models.app.App.process_formation` | دالة |
| `هيروكو_3_موديلس_اب_اب_بويلدباكس` | `heroku3.models.app.App.buildpacks` | دالة |
| `هيروكو_3_موديلس_اب_اب_بويلدس` | `heroku3.models.app.App.builds` | دالة |
| `هيروكو_3_موديلس_اب_اب_تدفق_سجل` | `heroku3.models.app.App.stream_log` | دالة |
| `هيروكو_3_موديلس_اب_اب_ترانسفير` | `heroku3.models.app.AppTransfer` | دالة |
| `هيروكو_3_موديلس_اب_اب_ترانسفير_احذف` | `heroku3.models.app.AppTransfer.delete` | دالة |
| `هيروكو_3_موديلس_اب_اب_ترانسفير_حدّث` | `heroku3.models.app.AppTransfer.update` | دالة |
| `هيروكو_3_موديلس_اب_اب_ترانسفيرس` | `heroku3.models.app.App.transfers` | دالة |
| `هيروكو_3_موديلس_اب_اب_جلب_دومين` | `heroku3.models.app.App.get_domain` | دالة |
| `هيروكو_3_موديلس_اب_اب_جلب_سجل` | `heroku3.models.app.App.get_log` | دالة |
| `هيروكو_3_موديلس_اب_اب_حدّث` | `heroku3.models.app.App.update` | دالة |
| `هيروكو_3_موديلس_اب_اب_حدّث_إعداد` | `heroku3.models.app.App.update_config` | دالة |
| `هيروكو_3_موديلس_اب_اب_حدّث_بويلدباكس` | `heroku3.models.app.App.update_buildpacks` | دالة |
| `هيروكو_3_موديلس_اب_اب_حدّث_سني_يندبوينت` | `heroku3.models.app.App.update_sni_endpoint` | دالة |
| `هيروكو_3_موديلس_اب_اب_حدّث_فيتور` | `heroku3.models.app.App.update_feature` | دالة |
| `هيروكو_3_موديلس_اب_اب_دومينس` | `heroku3.models.app.App.domains` | دالة |
| `هيروكو_3_موديلس_اب_اب_ديسابل_اكم` | `heroku3.models.app.App.disable_acm` | دالة |
| `هيروكو_3_موديلس_اب_اب_ديسابل_فيتور` | `heroku3.models.app.App.disable_feature` | دالة |
| `هيروكو_3_موديلس_اب_اب_ديسابل_مينتينانك_نمط` | `heroku3.models.app.App.disable_maintenance_mode` | دالة |
| `هيروكو_3_موديلس_اب_اب_ديستروي` | `heroku3.models.app.App.destroy` | دالة |
| `هيروكو_3_موديلس_اب_اب_دينوس` | `heroku3.models.app.App.dynos` | دالة |
| `هيروكو_3_موديلس_اب_اب_رولباك` | `heroku3.models.app.App.rollback` | دالة |
| `هيروكو_3_موديلس_اب_اب_ريستارت` | `heroku3.models.app.App.restart` | دالة |
| `هيروكو_3_موديلس_اب_اب_ريسيز_فورماتيون_بروسيس` | `heroku3.models.app.App.resize_formation_process` | دالة |
| `هيروكو_3_موديلس_اب_اب_ريفريش_اكم` | `heroku3.models.app.App.refresh_acm` | دالة |
| `هيروكو_3_موديلس_اب_اب_ريليسيس` | `heroku3.models.app.App.releases` | دالة |
| `هيروكو_3_موديلس_اب_اب_رينام` | `heroku3.models.app.App.rename` | دالة |
| `هيروكو_3_موديلس_اب_اب_سكال_فورماتيون_بروسيس` | `heroku3.models.app.App.scale_formation_process` | دالة |
| `هيروكو_3_موديلس_اب_اب_سلوج` | `heroku3.models.app.App.slug` | دالة |
| `هيروكو_3_موديلس_اب_اب_سني_يندبوينتس` | `heroku3.models.app.App.sni_endpoints` | دالة |
| `هيروكو_3_موديلس_اب_اب_شغّل_كوماند` | `heroku3.models.app.App.run_command` | دالة |
| `هيروكو_3_موديلس_اب_اب_شغّل_كوماند_ديتاتشيد` | `heroku3.models.app.App.run_command_detached` | دالة |
| `هيروكو_3_موديلس_اب_اب_فيتور` | `heroku3.models.app.AppFeature` | دالة |
| `هيروكو_3_موديلس_اب_اب_فيتور_حدّث` | `heroku3.models.app.AppFeature.update` | دالة |
| `هيروكو_3_موديلس_اب_اب_فيتور_ديسابل` | `heroku3.models.app.AppFeature.disable` | دالة |
| `هيروكو_3_موديلس_اب_اب_فيتور_ينابل` | `heroku3.models.app.AppFeature.enable` | دالة |
| `هيروكو_3_موديلس_اب_اب_فيتوريس` | `heroku3.models.app.App.features` | دالة |
| `هيروكو_3_موديلس_اب_اب_كولابوراتورس` | `heroku3.models.app.App.collaborators` | دالة |
| `هيروكو_3_موديلس_اب_اب_كيل_دينو` | `heroku3.models.app.App.kill_dyno` | دالة |
| `هيروكو_3_موديلس_اب_اب_لابس` | `heroku3.models.app.App.labs` | دالة |
| `هيروكو_3_موديلس_اب_اب_لوجدرينس` | `heroku3.models.app.App.logdrains` | دالة |
| `هيروكو_3_موديلس_اب_اب_ينابل_اكم` | `heroku3.models.app.App.enable_acm` | دالة |
| `هيروكو_3_موديلس_اب_اب_ينابل_فيتور` | `heroku3.models.app.App.enable_feature` | دالة |
| `هيروكو_3_موديلس_اب_اب_ينابل_مينتينانك_نمط` | `heroku3.models.app.App.enable_maintenance_mode` | دالة |
| `هيروكو_3_موديلس_اب_اب_ينستال_ادون` | `heroku3.models.app.App.install_addon` | دالة |
| `هيروكو_3_موديلس_اب_سيتوب_اب_سيتوب` | `heroku3.models.app_setup.AppSetup` | دالة |
| `هيروكو_3_موديلس_اب_سيتوب_بوست_ديبلوي` | `heroku3.models.app_setup.PostDeploy` | دالة |
| `هيروكو_3_موديلس_ادون_ادون` | `heroku3.models.addon.Addon` | دالة |
| `هيروكو_3_موديلس_ادون_ادون_احذف` | `heroku3.models.addon.Addon.delete` | دالة |
| `هيروكو_3_موديلس_ادون_ادون_وبجراد` | `heroku3.models.addon.Addon.upgrade` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت` | `heroku3.models.account.Account` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت_أضف_مفتاح` | `heroku3.models.account.Account.add_key` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت_احذف_مفتاح` | `heroku3.models.account.Account.remove_key` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت_تشانج_باسورد` | `heroku3.models.account.Account.change_password` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت_حدّث_فيتور` | `heroku3.models.account.Account.update_feature` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت_ديسابل_فيتور` | `heroku3.models.account.Account.disable_feature` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت_مفاتيح` | `heroku3.models.account.Account.keys` | دالة |
| `هيروكو_3_موديلس_اكاونت_اكاونت_ينابل_فيتور` | `heroku3.models.account.Account.enable_feature` | دالة |
| `هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور` | `heroku3.models.account.feature.AccountFeature` | دالة |
| `هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور_حدّث` | `heroku3.models.account.feature.AccountFeature.update` | دالة |
| `هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور_ديسابل` | `heroku3.models.account.feature.AccountFeature.disable` | دالة |
| `هيروكو_3_موديلس_اكاونت_فيتور_اكاونت_فيتور_ينابل` | `heroku3.models.account.feature.AccountFeature.enable` | دالة |
| `هيروكو_3_موديلس_بريك` | `heroku3.models.Price` | دالة |
| `هيروكو_3_موديلس_بلان` | `heroku3.models.Plan` | دالة |
| `هيروكو_3_موديلس_بويلد_بويلد` | `heroku3.models.build.Build` | دالة |
| `هيروكو_3_موديلس_بويلد_بويلد_تدفق` | `heroku3.models.build.Build.stream` | دالة |
| `هيروكو_3_موديلس_بويلد_بويلد_جلب` | `heroku3.models.build.Build.get` | دالة |
| `هيروكو_3_موديلس_بويلدباك_بويلدباك` | `heroku3.models.buildpack.Buildpack` | دالة |
| `هيروكو_3_موديلس_بويلدباك_ينستالاتيون_بويلدباك_ينستالاتيون` | `heroku3.models.buildpack_installation.BuildpackInstallation` | دالة |
| `هيروكو_3_موديلس_تيم` | `heroku3.models.Team` | دالة |
| `هيروكو_3_موديلس_دومين_دومين` | `heroku3.models.domain.Domain` | دالة |
| `هيروكو_3_موديلس_دومين_دومين_احذف` | `heroku3.models.domain.Domain.remove` | دالة |
| `هيروكو_3_موديلس_دينو_دينو` | `heroku3.models.dyno.Dyno` | دالة |
| `هيروكو_3_موديلس_دينو_دينو_ريستارت` | `heroku3.models.dyno.Dyno.restart` | دالة |
| `هيروكو_3_موديلس_دينو_دينو_كيل` | `heroku3.models.dyno.Dyno.kill` | دالة |
| `هيروكو_3_موديلس_دينو_ريستارت_شغّل_استثناء` | `heroku3.models.dyno.RestartRunException` | دالة |
| `هيروكو_3_موديلس_ريجيون_ريجيون` | `heroku3.models.region.Region` | دالة |
| `هيروكو_3_موديلس_ريليس_ريليس` | `heroku3.models.release.Release` | دالة |
| `هيروكو_3_موديلس_ساورسيبلوب_ساورك_بلوب` | `heroku3.models.sourceblob.SourceBlob` | دالة |
| `هيروكو_3_موديلس_سباك` | `heroku3.models.Space` | دالة |
| `هيروكو_3_موديلس_ستاك` | `heroku3.models.Stack` | دالة |
| `هيروكو_3_موديلس_سل_سيرت_SSL_سيرت` | `heroku3.models.ssl_cert.SSLCert` | دالة |
| `هيروكو_3_موديلس_سلوج_سلوج` | `heroku3.models.slug.Slug` | دالة |
| `هيروكو_3_موديلس_سني_يندبوينت_SNI_يندبوينت` | `heroku3.models.sni_endpoint.SNIEndpoint` | دالة |
| `هيروكو_3_موديلس_فورماتيون_فورماتيون` | `heroku3.models.formation.Formation` | دالة |
| `هيروكو_3_موديلس_فورماتيون_فورماتيون_حدّث` | `heroku3.models.formation.Formation.update` | دالة |
| `هيروكو_3_موديلس_فورماتيون_فورماتيون_ريسيز` | `heroku3.models.formation.Formation.resize` | دالة |
| `هيروكو_3_موديلس_فورماتيون_فورماتيون_سكال` | `heroku3.models.formation.Formation.scale` | دالة |
| `هيروكو_3_موديلس_كولابوراتور_كولابوراتور` | `heroku3.models.collaborator.Collaborator` | دالة |
| `هيروكو_3_موديلس_كولابوراتور_كولابوراتور_احذف` | `heroku3.models.collaborator.Collaborator.remove` | دالة |
| `هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس` | `heroku3.models.configvars.ConfigVars` | دالة |
| `هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_إلى_قاموس` | `heroku3.models.configvars.ConfigVars.to_dict` | دالة |
| `هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_جديد_فروم_قاموس` | `heroku3.models.configvars.ConfigVars.new_from_dict` | دالة |
| `هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_حدّث` | `heroku3.models.configvars.ConfigVars.update` | دالة |
| `هيروكو_3_موديلس_كونفيجفارس_إعداد_فارس_قاموس` | `heroku3.models.configvars.ConfigVars.dict` | دالة |
| `هيروكو_3_موديلس_لوجدرين_سجل_درين` | `heroku3.models.logdrain.LogDrain` | دالة |
| `هيروكو_3_موديلس_لوجدرين_سجل_درين_احذف` | `heroku3.models.logdrain.LogDrain.remove` | دالة |
| `هيروكو_3_موديلس_لوجسيسيون_سجل_سيسيون` | `heroku3.models.logsession.LogSession` | دالة |
| `هيروكو_3_موديلس_لوجسيسيون_سجل_سيسيون_تدفق` | `heroku3.models.logsession.LogSession.stream` | دالة |
| `هيروكو_3_موديلس_لوجسيسيون_سجل_سيسيون_جلب` | `heroku3.models.logsession.LogSession.get` | دالة |
| `هيروكو_3_موديلس_معدل_حد` | `heroku3.models.RateLimit` | دالة |
| `هيروكو_3_موديلس_مفتاح_مفتاح` | `heroku3.models.key.Key` | دالة |
| `هيروكو_3_موديلس_مفتاح_مفتاح_احذف` | `heroku3.models.key.Key.delete` | دالة |
| `هيروكو_3_موديلس_وث_O_اوث_اوثوريزاتيون` | `heroku3.models.oauth.OAuthAuthorization` | دالة |
| `هيروكو_3_موديلس_وث_O_اوث_اوثوريزاتيون_احذف` | `heroku3.models.oauth.OAuthAuthorization.delete` | دالة |
| `هيروكو_3_موديلس_وث_O_اوث_توكين` | `heroku3.models.oauth.OAuthToken` | دالة |
| `هيروكو_3_موديلس_وث_O_اوث_كلينت` | `heroku3.models.oauth.OAuthClient` | دالة |
| `هيروكو_3_موديلس_وث_O_اوث_كلينت_احذف` | `heroku3.models.oauth.OAuthClient.delete` | دالة |
| `هيروكو_3_موديلس_وث_O_اوث_كلينت_حدّث` | `heroku3.models.oauth.OAuthClient.update` | دالة |
| `هيروكو_3_موديلس_وث_اكسيس_توكين` | `heroku3.models.oauth.AccessToken` | دالة |
| `هيروكو_3_موديلس_وث_جرانت` | `heroku3.models.oauth.Grant` | دالة |
| `هيروكو_3_موديلس_وث_ريفريش_توكين` | `heroku3.models.oauth.RefreshToken` | دالة |
| `هيروكو_3_موديلس_وث_سيسيون` | `heroku3.models.oauth.Session` | دالة |
| `هيروكو_3_موديلس_ورجانيزاتيون` | `heroku3.models.Organization` | دالة |
| `هيروكو_3_موديلس_وسير` | `heroku3.models.User` | دالة |
| `هيروكو_3_موديلس_ينفويك_ينفويك` | `heroku3.models.invoice.Invoice` | دالة |
| `هيروكو_3_هيلبيرس_إلى_بيثون` | `heroku3.helpers.to_python` | دالة |
| `هيروكو_3_هيلبيرس_فاليدات_اسم` | `heroku3.helpers.validate_name` | دالة |
| `هيروكو_3_هيلبيرس_هل_كوليكتيون` | `heroku3.helpers.is_collection` | دالة |
| `هيروكو_3_يكسيبتيونس_ينفاليد_اسم_استثناء` | `heroku3.exceptions.InvalidNameException` | دالة |
| `هيروكو_3_ابي_هيروكو_URL` | `heroku3.api.HEROKU_URL` | ثابت |
