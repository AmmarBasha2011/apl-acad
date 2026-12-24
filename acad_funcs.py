"""مولّد تلقائياً — مكتبة acad لـ APL.

مكتبة acad للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية acad، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACAD_FUNCS = {
    "اكاد_كلي_اكاديميك_ماناجير": "acad.cli.AcademicManager",
    "اكاد_كلي_اكاديميك_ماناجير_أضف_كاورس": "acad.cli.AcademicManager.add_course",
    "اكاد_كلي_اكاديميك_ماناجير_إنشاء_بسيت": "acad.cli.AcademicManager.create_pset",
    "اكاد_كلي_اكاديميك_ماناجير_إنشاء_ليكتور": "acad.cli.AcademicManager.create_lecture",
    "اكاد_كلي_اكاديميك_ماناجير_حدّث_كاورس_ميتا": "acad.cli.AcademicManager.update_course_meta",
    "اكاد_كلي_اكاديميك_ماناجير_داشبورد": "acad.cli.AcademicManager.dashboard",
    "اكاد_كلي_اكاديميك_ماناجير_داشبورد_جسون": "acad.cli.AcademicManager.dashboard_json",
    "اكاد_كلي_اكاديميك_ماناجير_سكان_كاورسيس": "acad.cli.AcademicManager.scan_courses",
    "اكاد_كلي_اكاديميك_ماناجير_سيليكت_كاورس": "acad.cli.AcademicManager.select_course",
    "اكاد_كلي_اكاديميك_ماناجير_ضبط_فورمات": "acad.cli.AcademicManager.set_format",
    "اكاد_كلي_اكاديميك_ماناجير_قائمة_كاورسيس": "acad.cli.AcademicManager.list_courses",
    "اكاد_كلي_اكاديميك_ماناجير_كلينوب_كاورس": "acad.cli.AcademicManager.cleanup_course",
    "اكاد_كلي_اكاديميك_ماناجير_معلومات": "acad.cli.AcademicManager.info",
    "اكاد_كلي_اوتبوت_فورمات": "acad.cli.OutputFormat",
    "اكاد_كلي_تاسك_واريور": "acad.cli.TaskWarrior",
    "اكاد_كلي_تاسك_واريور_أضف": "acad.cli.TaskWarrior.add",
    "اكاد_كلي_تاسك_واريور_افيلابل": "acad.cli.TaskWarrior.available",
    "اكاد_كلي_تاسك_واريور_جلب_بيندينج": "acad.cli.TaskWarrior.get_pending",
    "اكاد_كلي_تاسك_واريور_جلب_دوي_سون": "acad.cli.TaskWarrior.get_due_soon",
    "اكاد_كلي_تاسك_واريور_شغّل": "acad.cli.TaskWarrior.run",
    "اكاد_كلي_تاسك_واريور_قائمة_تاسكس": "acad.cli.TaskWarrior.list_tasks",
    "اكاد_كلي_تاسك_واريور_كومبليت": "acad.cli.TaskWarrior.complete",
    "اكاد_كلي_جراد_ماناجير": "acad.cli.GradeManager",
    "اكاد_كلي_جراد_ماناجير_أضف_جراد": "acad.cli.GradeManager.add_grade",
    "اكاد_كلي_جراد_ماناجير_أضف_كاتيجوري": "acad.cli.GradeManager.add_category",
    "اكاد_كلي_جراد_ماناجير_أضف_كاورس": "acad.cli.GradeManager.add_course",
    "اكاد_كلي_جراد_ماناجير_بيرسينتاج_إلى_ليتير": "acad.cli.GradeManager.percentage_to_letter",
    "اكاد_كلي_جراد_ماناجير_حمّل_جراديس": "acad.cli.GradeManager.load_grades",
    "اكاد_كلي_جراد_ماناجير_ساف_جراديس": "acad.cli.GradeManager.save_grades",
    "اكاد_كلي_جراد_ماناجير_شو_كاورس_جراديس": "acad.cli.GradeManager.show_course_grades",
    "اكاد_كلي_جراد_ماناجير_شو_كل_جراديس": "acad.cli.GradeManager.show_all_grades",
    "اكاد_كلي_جراد_ماناجير_قائمة_كاورسيس": "acad.cli.GradeManager.list_courses",
    "اكاد_كلي_جراد_ماناجير_كالكولات_كاورس_جراد": "acad.cli.GradeManager.calculate_course_grade",
    "اكاد_كلي_جراد_ماناجير_ليتير_إلى_بوينتس": "acad.cli.GradeManager.letter_to_points",
    "اكاد_كلي_جراد_ماناجير_يكسبورت_لاتيكس_تابل": "acad.cli.GradeManager.export_latex_table",
    "اكاد_كلي_كاورس_معلومات": "acad.cli.CourseInfo",
    "اكاد_كلي_كاورس_معلومات_إلى_قاموس": "acad.cli.CourseInfo.to_dict",
    "اكاد_كلي_كمد_ينيت": "acad.cli.cmd_init",
    "اكاد_كلي_مين": "acad.cli.main",
}

ACAD_CONSTS = {
}

IMPORT_MODULES = ['acad', 'acad.cli']
IMPORT_CHECK = r"(?<![\w.])(?:acad)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACAD_HELP = [
    "# acad - مكتبة acad للغة APL",
]

_ACAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _acad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACAD_CONSTS:
        return ACAD_CONSTS[word]
    if word in ACAD_FUNCS:
        return ACAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACAD_TOKEN.sub(_acad_replace, text)
