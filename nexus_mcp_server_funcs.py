"""مولّد تلقائياً — مكتبة nexus_mcp_server لـ APL.

مكتبة nexus_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nexus_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEXUS_MCP_SERVER_FUNCS = {
    "نيكسوس_مكب_اوث_نيكسوس_كونيكتيون_بارامس": "nexus_mcp.auth.NexusConnectionParams",
    "نيكسوس_مكب_اوث_نيكسوس_كونيكتيون_بارامس_إلى_كريدينتيالس": "nexus_mcp.auth.NexusConnectionParams.to_credentials",
    "نيكسوس_مكب_اوث_نيكسوس_كونيكتيون_بارامس_إنشاء_كلينت": "nexus_mcp.auth.NexusConnectionParams.create_client",
    "نيكسوس_مكب_تولس_يمبليمينتاتيونس_جلب_بيثون_فيرسيونس_يمبل": "nexus_mcp.tools.implementations.get_python_versions_impl",
    "نيكسوس_مكب_تولس_يمبليمينتاتيونس_جلب_دوكير_تاجس_يمبل": "nexus_mcp.tools.implementations.get_docker_tags_impl",
    "نيكسوس_مكب_تولس_يمبليمينتاتيونس_جلب_مافين_فيرسيونس_يمبل": "nexus_mcp.tools.implementations.get_maven_versions_impl",
    "نيكسوس_مكب_تولس_يمبليمينتاتيونس_سيرتش_بيثون_باكاج_يمبل": "nexus_mcp.tools.implementations.search_python_package_impl",
    "نيكسوس_مكب_تولس_يمبليمينتاتيونس_سيرتش_مافين_ارتيفاكت_يمبل": "nexus_mcp.tools.implementations.search_maven_artifact_impl",
    "نيكسوس_مكب_تولس_يمبليمينتاتيونس_قائمة_دوكير_يماجيس_يمبل": "nexus_mcp.tools.implementations.list_docker_images_impl",
    "نيكسوس_مكب_ديبيندينسيس_جلب_نيكسوس_كريدينتيالس": "nexus_mcp.dependencies.get_nexus_credentials",
    "نيكسوس_مكب_ديبيندينسيس_ميسينج_كريدينتيالس_خطأ": "nexus_mcp.dependencies.MissingCredentialsError",
    "نيكسوس_مكب_ديبيندينسيس_ينفاليد_كريدينتيالس_خطأ": "nexus_mcp.dependencies.InvalidCredentialsError",
    "نيكسوس_مكب_سيرفير_جلب_بيثون_فيرسيونس": "nexus_mcp.server.get_python_versions",
    "نيكسوس_مكب_سيرفير_جلب_دوكير_تاجس": "nexus_mcp.server.get_docker_tags",
    "نيكسوس_مكب_سيرفير_جلب_مافين_فيرسيونس": "nexus_mcp.server.get_maven_versions",
    "نيكسوس_مكب_سيرفير_سيرتش_بيثون_باكاج": "nexus_mcp.server.search_python_package",
    "نيكسوس_مكب_سيرفير_سيرتش_مافين_ارتيفاكت": "nexus_mcp.server.search_maven_artifact",
    "نيكسوس_مكب_سيرفير_شغّل_سيرفير": "nexus_mcp.server.run_server",
    "نيكسوس_مكب_سيرفير_قائمة_دوكير_يماجيس": "nexus_mcp.server.list_docker_images",
    "نيكسوس_مكب_سيرفير_هيلث_تشيك": "nexus_mcp.server.health_check",
    "نيكسوس_مكب_مين": "nexus_mcp.main",
    "نيكسوس_مكب_نيكسوس_كلينت_سيرتش_ريسبونس": "nexus_mcp.nexus_client.SearchResponse",
    "نيكسوس_مكب_نيكسوس_كلينت_سيرتش_نتيجة": "nexus_mcp.nexus_client.SearchResult",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_اوث_خطأ": "nexus_mcp.nexus_client.NexusAuthError",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_خطأ": "nexus_mcp.nexus_client.NexusError",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كريدينتيالس": "nexus_mcp.nexus_client.NexusCredentials",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كريدينتيالس_فاليدات_ورل": "nexus_mcp.nexus_client.NexusCredentials.validate_url",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت": "nexus_mcp.nexus_client.NexusClient",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_جلب_كومبونينتس": "nexus_mcp.nexus_client.NexusClient.get_components",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_سيرتش": "nexus_mcp.nexus_client.NexusClient.search",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_سيرتش_كل": "nexus_mcp.nexus_client.NexusClient.search_all",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كونيكتيون_خطأ": "nexus_mcp.nexus_client.NexusConnectionError",
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_نوت_فاوند_خطأ": "nexus_mcp.nexus_client.NexusNotFoundError",
}

NEXUS_MCP_SERVER_CONSTS = {
    "نيكسوس_مكب_نيكسوس_كلينت_نيكسوس_كلينت_API_BASE": "nexus_mcp.nexus_client.NexusClient.API_BASE",
}

IMPORT_MODULES = ['nexus_mcp', 'nexus_mcp.auth', 'nexus_mcp.dependencies', 'nexus_mcp.nexus_client', 'nexus_mcp.server', 'nexus_mcp.tools.implementations']
IMPORT_CHECK = r"(?<![\w.])(?:nexus_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEXUS_MCP_SERVER_HELP = [
    "# nexus_mcp_server - مكتبة nexus_mcp للغة APL",
]

_NEXUS_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nexus_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEXUS_MCP_SERVER_CONSTS:
        return NEXUS_MCP_SERVER_CONSTS[word]
    if word in NEXUS_MCP_SERVER_FUNCS:
        return NEXUS_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEXUS_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEXUS_MCP_SERVER_TOKEN.sub(_nexus_mcp_server_replace, text)
