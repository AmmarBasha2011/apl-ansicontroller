"""مولّد تلقائياً — مكتبة ansicontroller لـ APL.

مكتبة ANSIController للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ANSIController، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSICONTROLLER_FUNCS = {
    "ANSI_كونترولير_تيرمينال": "ANSIController.Terminal",
    "ANSI_كونترولير_تيرمينال_برينت_بروجريس": "ANSIController.Terminal.print_progress",
    "ANSI_كونترولير_تيرمينال_برينت_تيست": "ANSIController.Terminal.print_test",
    "ANSI_كونترولير_تيرمينال_برينت_ستيليس": "ANSIController.Terminal.print_styles",
    "ANSI_كونترولير_تيرمينال_برينت_كولورس": "ANSIController.Terminal.print_colors",
    "ANSI_كونترولير_تيرمينال_برينت_كولورس_ستيليس": "ANSIController.Terminal.print_colors_styles",
    "ANSI_كونترولير_تيرمينال_برينت_مولتي_كولوريز": "ANSIController.Terminal.print_multi_colorize",
    "ANSI_كونترولير_تيرمينال_برينت_يد_كولورس": "ANSIController.Terminal.print_id_colors",
    "ANSI_كونترولير_تيرمينال_جام": "ANSIController.Terminal.game",
    "ANSI_كونترولير_تيرمينال_جلب_ريسيت": "ANSIController.Terminal.get_reset",
    "ANSI_كونترولير_تيرمينال_جلب_كولور": "ANSIController.Terminal.get_color",
    "ANSI_كونترولير_كونست_هيكس_إلى_رجب": "ANSIController.const.hex_to_rgb",
}

ANSICONTROLLER_CONSTS = {
}

IMPORT_MODULES = ['ANSIController', 'ANSIController.const']
IMPORT_CHECK = r"(?<![\w.])(?:ANSIController)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSICONTROLLER_HELP = [
    "# ansicontroller - مكتبة ANSIController للغة APL",
]

_ANSICONTROLLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansicontroller_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSICONTROLLER_CONSTS:
        return ANSICONTROLLER_CONSTS[word]
    if word in ANSICONTROLLER_FUNCS:
        return ANSICONTROLLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSICONTROLLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSICONTROLLER_TOKEN.sub(_ansicontroller_replace, text)
