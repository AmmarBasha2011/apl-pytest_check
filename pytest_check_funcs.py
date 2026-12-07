"""مولّد تلقائياً — مكتبة pytest_check لـ APL.

مكتبة pytest_check للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_check، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_CHECK_FUNCS = {
    "بيتيست_تشيك_بسيودو_تراسيباك_جلب_فول_كونتيكست": "pytest_check.pseudo_traceback.get_full_context",
    "بيتيست_تشيك_بسيودو_تراسيباك_ريفورمات_راو_تراسيباك": "pytest_check.pseudo_traceback.reformat_raw_traceback",
    "بيتيست_تشيك_بلوجين_بيتيست_ادوبتيون": "pytest_check.plugin.pytest_addoption",
    "بيتيست_تشيك_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_check.plugin.pytest_runtest_call",
    "بيتيست_تشيك_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_check.plugin.pytest_runtest_makereport",
    "بيتيست_تشيك_بلوجين_بيتيست_كونفيجور": "pytest_check.plugin.pytest_configure",
    "بيتيست_تشيك_تشيك_ريسيس_تشيك_ريسيس_كونتيكست": "pytest_check.check_raises.CheckRaisesContext",
    "بيتيست_تشيك_تشيك_ريسيس_ريسيس": "pytest_check.check_raises.raises",
    "بيتيست_تشيك_تشيك_سجل_أي_فيلوريس": "pytest_check.check_log.any_failures",
    "بيتيست_تشيك_تشيك_سجل_امسح_فيلوريس": "pytest_check.check_log.clear_failures",
    "بيتيست_تشيك_تشيك_سجل_جلب_فيلوريس": "pytest_check.check_log.get_failures",
    "بيتيست_تشيك_تشيك_سجل_جلب_كسفيليد_فيلور": "pytest_check.check_log.get_xfailed_failure",
    "بيتيست_تشيك_تشيك_سجل_جلب_نوم_فيلوريس": "pytest_check.check_log.get_num_failures",
    "بيتيست_تشيك_تشيك_سجل_سجل_فيلور": "pytest_check.check_log.log_failure",
    "بيتيست_تشيك_تشيك_فونكتيونس_اسيرت_يكوال": "pytest_check.check_functions.assert_equal",
    "بيتيست_تشيك_تشيك_فونكتيونس_الموست_يكوال": "pytest_check.check_functions.almost_equal",
    "بيتيست_تشيك_تشيك_فونكتيونس_بيتوين": "pytest_check.check_functions.between",
    "بيتيست_تشيك_تشيك_فونكتيونس_بيتوين_يكوال": "pytest_check.check_functions.between_equal",
    "بيتيست_تشيك_تشيك_فونكتيونس_تشيك_فونك": "pytest_check.check_functions.check_func",
    "بيتيست_تشيك_تشيك_فونكتيونس_جريتير": "pytest_check.check_functions.greater",
    "بيتيست_تشيك_تشيك_فونكتيونس_جريتير_يكوال": "pytest_check.check_functions.greater_equal",
    "بيتيست_تشيك_تشيك_فونكتيونس_فيل": "pytest_check.check_functions.fail",
    "بيتيست_تشيك_تشيك_فونكتيونس_ليس": "pytest_check.check_functions.less",
    "بيتيست_تشيك_تشيك_فونكتيونس_ليس_يكوال": "pytest_check.check_functions.less_equal",
    "بيتيست_تشيك_تشيك_فونكتيونس_نوت_الموست_يكوال": "pytest_check.check_functions.not_almost_equal",
    "بيتيست_تشيك_تشيك_فونكتيونس_نوت_يكوال": "pytest_check.check_functions.not_equal",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل": "pytest_check.check_functions.is_",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_خطأ": "pytest_check.check_functions.is_false",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_صحيح": "pytest_check.check_functions.is_true",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_لاشيء": "pytest_check.check_functions.is_none",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_نان": "pytest_check.check_functions.is_nan",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت": "pytest_check.check_functions.is_not",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_لاشيء": "pytest_check.check_functions.is_not_none",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_نان": "pytest_check.check_functions.is_not_nan",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_ين": "pytest_check.check_functions.is_not_in",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_نوت_ينستانك": "pytest_check.check_functions.is_not_instance",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_ين": "pytest_check.check_functions.is_in",
    "بيتيست_تشيك_تشيك_فونكتيونس_هل_ينستانك": "pytest_check.check_functions.is_instance",
    "بيتيست_تشيك_تشيك_فونكتيونس_يكوال": "pytest_check.check_functions.equal",
    "بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير": "pytest_check.context_manager.CheckContextManager",
    "بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_استدعاء_عند_فيل": "pytest_check.context_manager.CheckContextManager.call_on_fail",
    "بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_أقصى_تب": "pytest_check.context_manager.CheckContextManager.set_max_tb",
    "بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_أقصى_ريبورت": "pytest_check.context_manager.CheckContextManager.set_max_report",
    "بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_أقصى_فيل": "pytest_check.context_manager.CheckContextManager.set_max_fail",
    "بيتيست_تشيك_كونتيكست_ماناجير_تشيك_كونتيكست_ماناجير_ضبط_نو_تب": "pytest_check.context_manager.CheckContextManager.set_no_tb",
}

PYTEST_CHECK_CONSTS = {
    "بيتيست_تشيك_بسيودو_تراسيباك_COLOR_RED": "pytest_check.pseudo_traceback.COLOR_RED",
    "بيتيست_تشيك_بسيودو_تراسيباك_COLOR_RESET": "pytest_check.pseudo_traceback.COLOR_RESET",
    "بيتيست_تشيك_بلوجين_TYPE_تشيكينج": "pytest_check.plugin.TYPE_CHECKING",
    "بيتيست_تشيك_تشيك_سجل_COLOR_RED": "pytest_check.check_log.COLOR_RED",
    "بيتيست_تشيك_تشيك_سجل_COLOR_RESET": "pytest_check.check_log.COLOR_RESET",
}

IMPORT_MODULES = ['pytest_check', 'pytest_check.check_functions', 'pytest_check.check_log', 'pytest_check.check_raises', 'pytest_check.context_manager', 'pytest_check.plugin', 'pytest_check.pseudo_traceback']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_check)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_CHECK_HELP = [
    "# pytest_check - مكتبة pytest_check للغة APL",
]

_PYTEST_CHECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_check_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_CHECK_CONSTS:
        return PYTEST_CHECK_CONSTS[word]
    if word in PYTEST_CHECK_FUNCS:
        return PYTEST_CHECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_CHECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_CHECK_TOKEN.sub(_pytest_check_replace, text)
