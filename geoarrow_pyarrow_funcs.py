"""مولّد تلقائياً — مكتبة geoarrow_pyarrow لـ APL.

مكتبة geoarrow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geoarrow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOARROW_PYARROW_FUNCS = {
    "جيورو_أنواع_كرس_إنشاء": "geoarrow.types.crs.create",
    "جيورو_أنواع_كرس_بروج_جسون_كرس": "geoarrow.types.crs.ProjJsonCrs",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_جسون": "geoarrow.types.crs.ProjJsonCrs.to_json",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_جسون_قاموس": "geoarrow.types.crs.ProjJsonCrs.to_json_dict",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_وكت": "geoarrow.types.crs.ProjJsonCrs.to_wkt",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_فروم_جسون": "geoarrow.types.crs.ProjJsonCrs.from_json",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_فروم_جسون_قاموس": "geoarrow.types.crs.ProjJsonCrs.from_json_dict",
    "جيورو_أنواع_كرس_كرس": "geoarrow.types.crs.Crs",
    "جيورو_أنواع_كرس_كرس_إلى_جسون": "geoarrow.types.crs.Crs.to_json",
    "جيورو_أنواع_كرس_كرس_إلى_جسون_قاموس": "geoarrow.types.crs.Crs.to_json_dict",
    "جيورو_أنواع_كرس_كرس_فروم_جسون": "geoarrow.types.crs.Crs.from_json",
    "جيورو_أنواع_كرس_كرس_فروم_جسون_قاموس": "geoarrow.types.crs.Crs.from_json_dict",
    "جيورو_أنواع_كرس_نص_كرس": "geoarrow.types.crs.StringCrs",
    "جيورو_أنواع_كرس_نص_كرس_إلى_جسون": "geoarrow.types.crs.StringCrs.to_json",
    "جيورو_أنواع_كرس_نص_كرس_إلى_جسون_قاموس": "geoarrow.types.crs.StringCrs.to_json_dict",
    "جيورو_أنواع_كرس_نص_كرس_إلى_وكت": "geoarrow.types.crs.StringCrs.to_wkt",
    "جيورو_أنواع_كرس_نص_كرس_فروم_جسون": "geoarrow.types.crs.StringCrs.from_json",
    "جيورو_أنواع_كرس_نص_كرس_فروم_جسون_قاموس": "geoarrow.types.crs.StringCrs.from_json_dict",
    "جيورو_أنواع_كرس_ونسبيسيفيد_كرس": "geoarrow.types.crs.UnspecifiedCrs",
    "جيورو_أنواع_كونستانتس_جيوميتري_نوع": "geoarrow.types.constants.GeometryType",
    "جيورو_أنواع_كونستانتس_ديمينسيونس": "geoarrow.types.constants.Dimensions",
    "جيورو_أنواع_كونستانتس_ديمينسيونس_عدد": "geoarrow.types.constants.Dimensions.count",
    "جيورو_أنواع_كونستانتس_كورد_نوع": "geoarrow.types.constants.CoordType",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم": "geoarrow.types.constants.TypeSpecEnum",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_إنشاء": "geoarrow.types.constants.TypeSpecEnum.create",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كوليسك": "geoarrow.types.constants.TypeSpecEnum.coalesce",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كوليسك_ونسبيسيفيد": "geoarrow.types.constants.TypeSpecEnum.coalesce_unspecified",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كومون": "geoarrow.types.constants.TypeSpecEnum.common",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_هل_سبيسيفيد": "geoarrow.types.constants.TypeSpecEnum.is_specified",
    "جيورو_أنواع_كونستانتس_يدج_نوع": "geoarrow.types.constants.EdgeType",
    "جيورو_أنواع_كونستانتس_ينكودينج": "geoarrow.types.constants.Encoding",
    "جيورو_أنواع_كونستانتس_ينكودينج_هل_سيرياليزيد": "geoarrow.types.constants.Encoding.is_serialized",
    "جيورو_أنواع_نوع_بيارو_بوكس_نوع": "geoarrow.types.type_pyarrow.BoxType",
    "جيورو_أنواع_نوع_بيارو_بوكس_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.BoxType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_بوليجون_نوع": "geoarrow.types.type_pyarrow.PolygonType",
    "جيورو_أنواع_نوع_بيارو_بوليجون_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.PolygonType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_بوينت_نوع": "geoarrow.types.type_pyarrow.PointType",
    "جيورو_أنواع_نوع_بيارو_بوينت_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.PointType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_اتحاد_نوع": "geoarrow.types.type_pyarrow.GeometryUnionType",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_كوليكتيون_اتحاد_نوع": "geoarrow.types.type_pyarrow.GeometryCollectionUnionType",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_إلى_بانداس_دتيب": "geoarrow.types.type_pyarrow.GeometryExtensionType.to_pandas_dtype",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.GeometryExtensionType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_وراب_اري": "geoarrow.types.type_pyarrow.GeometryExtensionType.wrap_array",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_جيوميتري_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_geometry_type",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_ديمينسيونس": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_dimensions",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_كرس": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_crs",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_كورد_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_coord_type",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_ميتاداتا": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_metadata",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_يدج_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_edge_type",
    "جيورو_أنواع_نوع_بيارو_ريجيستير_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.register_extension_types",
    "جيورو_أنواع_نوع_بيارو_ريجيستيريد_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.registered_extension_types",
    "جيورو_أنواع_نوع_بيارو_ستوراج_نوع": "geoarrow.types.type_pyarrow.storage_type",
    "جيورو_أنواع_نوع_بيارو_لينيسترينج_نوع": "geoarrow.types.type_pyarrow.LinestringType",
    "جيورو_أنواع_نوع_بيارو_لينيسترينج_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.LinestringType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوليجون_نوع": "geoarrow.types.type_pyarrow.MultiPolygonType",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوليجون_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.MultiPolygonType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوينت_نوع": "geoarrow.types.type_pyarrow.MultiPointType",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوينت_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.MultiPointType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_مولتي_لينيسترينج_نوع": "geoarrow.types.type_pyarrow.MultiLinestringType",
    "جيورو_أنواع_نوع_بيارو_مولتي_لينيسترينج_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.MultiLinestringType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_وكب_نوع": "geoarrow.types.type_pyarrow.WkbType",
    "جيورو_أنواع_نوع_بيارو_وكت_نوع": "geoarrow.types.type_pyarrow.WktType",
    "جيورو_أنواع_نوع_بيارو_ونريجيستير_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.unregister_extension_types",
    "جيورو_أنواع_نوع_بيارو_ونريجيستيريد_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.unregistered_extension_types",
    "جيورو_أنواع_نوع_بيارو_يكستينسيون_أنواع_ريجيستيريد": "geoarrow.types.type_pyarrow.extension_types_registered",
    "جيورو_أنواع_نوع_بيارو_يكستينسيون_نوع": "geoarrow.types.type_pyarrow.extension_type",
    "جيورو_بيارو_داتاسيت_باركويت_رو_جمّع_جيو_داتاسيت": "geoarrow.pyarrow.dataset.ParquetRowGroupGeoDataset",
    "جيورو_بيارو_داتاسيت_باركويت_رو_جمّع_جيو_داتاسيت_إنشاء": "geoarrow.pyarrow.dataset.ParquetRowGroupGeoDataset.create",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت": "geoarrow.pyarrow.dataset.GeoDataset",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_إلى_تابل": "geoarrow.pyarrow.dataset.GeoDataset.to_table",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_جلب_فراجمينتس": "geoarrow.pyarrow.dataset.GeoDataset.get_fragments",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_صفّي_فراجمينتس": "geoarrow.pyarrow.dataset.GeoDataset.filter_fragments",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_فهرس_فراجمينتس": "geoarrow.pyarrow.dataset.GeoDataset.index_fragments",
    "جيورو_بيارو_داتاسيت_داتاسيت": "geoarrow.pyarrow.dataset.dataset",
    "جيورو_بيارو_يو_اقرأ_بيوجريو_تابل": "geoarrow.pyarrow.io.read_pyogrio_table",
    "جيورو_بيارو_يو_اقرأ_جيوباركويت_تابل": "geoarrow.pyarrow.io.read_geoparquet_table",
    "جيورو_بيارو_يو_اكتب_جيوباركويت_تابل": "geoarrow.pyarrow.io.write_geoparquet_table",
    "جيورو_بيارو_يو_جيوباركويت_ينكودينج_جيورو": "geoarrow.pyarrow.io.geoparquet_encoding_geoarrow",
    "جيورو_ك_أنواع_ارو_إلى_نوع_سبيك": "geoarrow.c.types.arrow_to_type_spec",
    "جيورو_ك_أنواع_نوع_سبيك_إلى_ارو": "geoarrow.c.types.type_spec_to_arrow",
    "جيورو_ك_كيرنيل_اجريجات_فونكتيون": "geoarrow.c.kernel.AggregateFunction",
    "جيورو_ك_كيرنيل_سكالار_فونكتيون": "geoarrow.c.kernel.ScalarFunction",
}

GEOARROW_PYARROW_CONSTS = {
}

IMPORT_MODULES = ['geoarrow', 'geoarrow.c.kernel', 'geoarrow.c.types', 'geoarrow.pyarrow.dataset', 'geoarrow.pyarrow.io', 'geoarrow.types.constants', 'geoarrow.types.crs', 'geoarrow.types.type_pyarrow', 'geoarrow.types.type_spec']
IMPORT_CHECK = r"(?<![\w.])(?:geoarrow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOARROW_PYARROW_HELP = [
    "# geoarrow_pyarrow - مكتبة geoarrow للغة APL",
]

_GEOARROW_PYARROW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geoarrow_pyarrow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOARROW_PYARROW_CONSTS:
        return GEOARROW_PYARROW_CONSTS[word]
    if word in GEOARROW_PYARROW_FUNCS:
        return GEOARROW_PYARROW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOARROW_PYARROW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOARROW_PYARROW_TOKEN.sub(_geoarrow_pyarrow_replace, text)
