# مكتبة pytest_check للغة APL

مكتبة pytest_check للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_check`.

## التثبيت

```
عمار مكتبة تحميل pytest_check
```

أو من داخل مشروعك:

```apl
استورد pytest_check
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_check`، فلازم تكون متسطبة:

```
pip install pytest-check
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 45، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_تشيك_بسيودو_تراسيباك_جلب_فول_كونتيكست` | `pytest_check.pseudo_traceback.get_full_context` | دالة |
| `بيتيست_تشيك_بسيودو_تراسيباك_ريفورمات_راو_تراسيباك` | `pytest_check.pseudo_traceback.reformat_raw_traceback` | دالة |
| `بيتيست_تشيك_بلوجين_بيتيست_ادوبتيون` | `pytest_check.plugin.pytest_addoption` | دالة |
| `بيتيست_تشيك_بلوجين_بيتيست_رونتيست_استدعاء` | `pytest_check.plugin.pytest_runtest_call` | دالة |
| `بيتيست_تشيك_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `pytest_check.plugin.pytest_runtest_makereport` | دالة |
| `بيتيست_تشيك_بلوجين_بيتيست_كونفيجور` | `pytest_check.plugin.pytest_configure` | دالة |
| `بيتيست_تشيك_تشيك_ريسيس_تشيك_ريسيس_كونتيكست` | `pytest_check.check_raises.CheckRaisesContext` | دالة |
| `بيتيست_تشيك_تشيك_ريسيس_ريسيس` | `pytest_check.check_raises.raises` | دالة |
| `بيتيست_تشيك_تشيك_سجل_أي_فيلوريس` | `pytest_check.check_log.any_failures` | دالة |
| `بيتيست_تشيك_تشيك_سجل_امسح_فيلوريس` | `pytest_check.check_log.clear_failures` | دالة |
| `بيتيست_تشيك_تشيك_سجل_جلب_فيلوريس` | `pytest_check.check_log.get_failures` | دالة |
| `بيتيست_تشيك_تشيك_سجل_جلب_كسفيليد_فيلور` | `pytest_check.check_log.get_xfailed_failure` | دالة |
| `بيتيست_تشيك_تشيك_سجل_جلب_نوم_فيلوريس` | `pytest_check.check_log.get_num_failures` | دالة |
| `بيتيست_تشيك_تشيك_سجل_سجل_فيلور` | `pytest_check.check_log.log_failure` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_اسيرت_يكوال` | `pytest_check.check_functions.assert_equal` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_الموست_يكوال` | `pytest_check.check_functions.almost_equal` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_بيتوين` | `pytest_check.check_functions.between` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_بيتوين_يكوال` | `pytest_check.check_functions.between_equal` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_تشيك_فونك` | `pytest_check.check_functions.check_func` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_جريتير` | `pytest_check.check_functions.greater` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_جريتير_يكوال` | `pytest_check.check_functions.greater_equal` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_فيل` | `pytest_check.check_functions.fail` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_ليس` | `pytest_check.check_functions.less` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_ليس_يكوال` | `pytest_check.check_functions.less_equal` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_نوت_الموست_يكوال` | `pytest_check.check_functions.not_almost_equal` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_نوت_يكوال` | `pytest_check.check_functions.not_equal` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل` | `pytest_check.check_functions.is_` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_خطأ` | `pytest_check.check_functions.is_false` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_صحيح` | `pytest_check.check_functions.is_true` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_لاشيء` | `pytest_check.check_functions.is_none` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_نان` | `pytest_check.check_functions.is_nan` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت` | `pytest_check.check_functions.is_not` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_لاشيء` | `pytest_check.check_functions.is_not_none` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_نان` | `pytest_check.check_functions.is_not_nan` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_ين` | `pytest_check.check_functions.is_not_in` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_ينستانك` | `pytest_check.check_functions.is_not_instance` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_ين` | `pytest_check.check_functions.is_in` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_هل_ينستانك` | `pytest_check.check_functions.is_instance` | دالة |
| `بيتيست_تشيك_تشيك_فونكتيونس_يكوال` | `pytest_check.check_functions.equal` | دالة |
| `بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير` | `pytest_check.context_manager.CheckContextManager` | دالة |
| `بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_استدعاء_عند_فيل` | `pytest_check.context_manager.CheckContextManager.call_on_fail` | دالة |
| `بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_أقصى_تب` | `pytest_check.context_manager.CheckContextManager.set_max_tb` | دالة |
| `بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_أقصى_ريبورت` | `pytest_check.context_manager.CheckContextManager.set_max_report` | دالة |
| `بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_أقصى_فيل` | `pytest_check.context_manager.CheckContextManager.set_max_fail` | دالة |
| `بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_نو_تب` | `pytest_check.context_manager.CheckContextManager.set_no_tb` | دالة |
| `بيتيست_تشيك_بسيودو_تراسيباك_COLOR_RED` | `pytest_check.pseudo_traceback.COLOR_RED` | ثابت |
| `بيتيست_تشيك_بسيودو_تراسيباك_COLOR_RESET` | `pytest_check.pseudo_traceback.COLOR_RESET` | ثابت |
| `بيتيست_تشيك_بلوجين_TYPE_تشيكينج` | `pytest_check.plugin.TYPE_CHECKING` | ثابت |
| `بيتيست_تشيك_تشيك_سجل_COLOR_RED` | `pytest_check.check_log.COLOR_RED` | ثابت |
| `بيتيست_تشيك_تشيك_سجل_COLOR_RESET` | `pytest_check.check_log.COLOR_RESET` | ثابت |
