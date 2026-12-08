"""مولّد تلقائياً — مكتبة notion_bulk_export لـ APL.

مكتبة notion_bulk_export للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية notion_bulk_export، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOTION_BULK_EXPORT_FUNCS = {
    "نوتيون_بولك_يكسبورت_بروبيرتي_بارسير_بارس_بروبيرتي": "notion_bulk_export.property_parser.parse_property",
    "نوتيون_بولك_يكسبورت_بروبيرتي_بارسير_بارس_كل_بروبيرتيس": "notion_bulk_export.property_parser.parse_all_properties",
    "نوتيون_بولك_يكسبورت_بروبيرتي_بارسير_جلب_باج_تيتل": "notion_bulk_export.property_parser.get_page_title",
    "نوتيون_بولك_يكسبورت_بلوك_بارسير_بلوكس_إلى_نص": "notion_bulk_export.block_parser.blocks_to_text",
    "نوتيون_بولك_يكسبورت_بلوك_بارسير_ريندير_بلوك": "notion_bulk_export.block_parser.render_block",
    "نوتيون_بولك_يكسبورت_كلي_مين": "notion_bulk_export.cli.main",
    "نوتيون_بولك_يكسبورت_نوتيون_ابي_نوتيون_API": "notion_bulk_export.notion_api.NotionAPI",
    "نوتيون_بولك_يكسبورت_نوتيون_ابي_نوتيون_API_بوست": "notion_bulk_export.notion_api.NotionAPI.post",
    "نوتيون_بولك_يكسبورت_نوتيون_ابي_نوتيون_API_جلب": "notion_bulk_export.notion_api.NotionAPI.get",
    "نوتيون_بولك_يكسبورت_نوتيون_ابي_نوتيون_API_جلب_بلوك_تشيلدرين": "notion_bulk_export.notion_api.NotionAPI.get_block_children",
    "نوتيون_بولك_يكسبورت_نوتيون_ابي_نوتيون_API_كويري_داتاباس": "notion_bulk_export.notion_api.NotionAPI.query_database",
    "نوتيون_بولك_يكسبورت_يكسبورتير_نوتيون_يكسبورتير": "notion_bulk_export.exporter.NotionExporter",
    "نوتيون_بولك_يكسبورت_يكسبورتير_نوتيون_يكسبورتير_شغّل": "notion_bulk_export.exporter.NotionExporter.run",
}

NOTION_BULK_EXPORT_CONSTS = {
    "نوتيون_بولك_يكسبورت_نوتيون_ابي_نوتيون_API_BASE": "notion_bulk_export.notion_api.NOTION_API_BASE",
    "نوتيون_بولك_يكسبورت_نوتيون_ابي_نوتيون_فيرسيون": "notion_bulk_export.notion_api.NOTION_VERSION",
    "نوتيون_بولك_يكسبورت_يكسبورتير_تشيكبوينت_ينتيرفال": "notion_bulk_export.exporter.CHECKPOINT_INTERVAL",
}

IMPORT_MODULES = ['notion_bulk_export', 'notion_bulk_export.block_parser', 'notion_bulk_export.cli', 'notion_bulk_export.exporter', 'notion_bulk_export.notion_api', 'notion_bulk_export.property_parser']
IMPORT_CHECK = r"(?<![\w.])(?:notion_bulk_export)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOTION_BULK_EXPORT_HELP = [
    "# notion_bulk_export - مكتبة notion_bulk_export للغة APL",
]

_NOTION_BULK_EXPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _notion_bulk_export_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOTION_BULK_EXPORT_CONSTS:
        return NOTION_BULK_EXPORT_CONSTS[word]
    if word in NOTION_BULK_EXPORT_FUNCS:
        return NOTION_BULK_EXPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOTION_BULK_EXPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOTION_BULK_EXPORT_TOKEN.sub(_notion_bulk_export_replace, text)
