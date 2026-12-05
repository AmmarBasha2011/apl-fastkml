"""مولّد تلقائياً — مكتبة fastkml لـ APL.

مكتبة fastkml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastkml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTKML_FUNCS = {
    "فاستكمل_أنواع_يليمينت": "fastkml.types.Element",
    "فاستكمل_أنواع_يليمينت_ألحق": "fastkml.types.Element.append",
    "فاستكمل_أنواع_يليمينت_احذف": "fastkml.types.Element.remove",
    "فاستكمل_أنواع_يليمينت_جد": "fastkml.types.Element.find",
    "فاستكمل_أنواع_يليمينت_جلب": "fastkml.types.Element.get",
    "فاستكمل_أنواع_يليمينت_ضبط": "fastkml.types.Element.set",
    "فاستكمل_أنواع_يليمينت_فيندال": "fastkml.types.Element.findall",
    "فاستكمل_إعداد_ريجيستير_ناميسباسيس": "fastkml.config.register_namespaces",
    "فاستكمل_إعداد_ضبط_افتراضي_ناميسباسيس": "fastkml.config.set_default_namespaces",
    "فاستكمل_إعداد_ضبط_يتري_يمبليمينتاتيون": "fastkml.config.set_etree_implementation",
    "فاستكمل_اتوم_اوثور": "fastkml.atom.Author",
    "فاستكمل_اتوم_كونتريبوتور": "fastkml.atom.Contributor",
    "فاستكمل_اتوم_لينك": "fastkml.atom.Link",
    "فاستكمل_بيانات_بيانات": "fastkml.data.Data",
    "فاستكمل_بيانات_ستشيما": "fastkml.data.Schema",
    "فاستكمل_بيانات_ستشيما_ألحق": "fastkml.data.Schema.append",
    "فاستكمل_بيانات_ستشيما_بيانات": "fastkml.data.SchemaData",
    "فاستكمل_بيانات_ستشيما_بيانات_ألحق_بيانات": "fastkml.data.SchemaData.append_data",
    "فاستكمل_بيانات_سيمبل_بيانات": "fastkml.data.SimpleData",
    "فاستكمل_بيانات_سيمبل_فيلد": "fastkml.data.SimpleField",
    "فاستكمل_بيانات_يكستينديد_بيانات": "fastkml.data.ExtendedData",
    "فاستكمل_تيميس_ادجوست_تاريخ_إلى_ريسولوتيون": "fastkml.times.adjust_date_to_resolution",
    "فاستكمل_تيميس_كمل_تاريخ_وقت": "fastkml.times.KmlDateTime",
    "فاستكمل_تيميس_كمل_تاريخ_وقت_بارس": "fastkml.times.KmlDateTime.parse",
    "فاستكمل_تيميس_كمل_تاريخ_وقت_جلب_نس_يد": "fastkml.times.KmlDateTime.get_ns_id",
    "فاستكمل_تيميس_وقت_سبان": "fastkml.times.TimeSpan",
    "فاستكمل_تيميس_وقت_ستامب": "fastkml.times.TimeStamp",
    "فاستكمل_جكس_بيانات_سيمبل_اري_بيانات": "fastkml.gx.data.SimpleArrayData",
    "فاستكمل_جكس_بيانات_سيمبل_اري_فيلد": "fastkml.gx.data.SimpleArrayField",
    "فاستكمل_جكس_تراك_انجل": "fastkml.gx.track.Angle",
    "فاستكمل_جكس_تراك_تراك": "fastkml.gx.track.Track",
    "فاستكمل_جكس_تراك_تراك_عناصر_إلى_جيوميتري": "fastkml.gx.track.track_items_to_geometry",
    "فاستكمل_جكس_تراك_تراك_عنصر": "fastkml.gx.track.TrackItem",
    "فاستكمل_جكس_تراك_تراكس_إلى_جيوميتري": "fastkml.gx.track.tracks_to_geometry",
    "فاستكمل_جكس_تراك_مولتي_تراك": "fastkml.gx.track.MultiTrack",
    "فاستكمل_جيوميتري_إنشاء_كمل_جيوميتري": "fastkml.geometry.create_kml_geometry",
    "فاستكمل_جيوميتري_إنشاء_مولتيجيوميتري": "fastkml.geometry.create_multigeometry",
    "فاستكمل_جيوميتري_اوتير_باونداري_هل": "fastkml.geometry.OuterBoundaryIs",
    "فاستكمل_جيوميتري_اوتير_باونداري_هل_جلب_تاج_اسم": "fastkml.geometry.OuterBoundaryIs.get_tag_name",
    "فاستكمل_جيوميتري_باونداري_هل": "fastkml.geometry.BoundaryIs",
    "فاستكمل_جيوميتري_بوليجون": "fastkml.geometry.Polygon",
    "فاستكمل_جيوميتري_بوينت": "fastkml.geometry.Point",
    "فاستكمل_جيوميتري_سطر_نص": "fastkml.geometry.LineString",
    "فاستكمل_جيوميتري_سوبيليمينت_كورديناتيس_كوارج": "fastkml.geometry.subelement_coordinates_kwarg",
    "فاستكمل_جيوميتري_كورديناتيس": "fastkml.geometry.Coordinates",
    "فاستكمل_جيوميتري_كورديناتيس_جلب_تاج_اسم": "fastkml.geometry.Coordinates.get_tag_name",
    "فاستكمل_جيوميتري_كورديناتيس_سوبيليمينت": "fastkml.geometry.coordinates_subelement",
    "فاستكمل_جيوميتري_لينير_رينج": "fastkml.geometry.LinearRing",
    "فاستكمل_جيوميتري_مولتي_جيوميتري": "fastkml.geometry.MultiGeometry",
    "فاستكمل_جيوميتري_هاندل_ينفاليد_جيوميتري_خطأ": "fastkml.geometry.handle_invalid_geometry_error",
    "فاستكمل_جيوميتري_ينير_باونداري_هل": "fastkml.geometry.InnerBoundaryIs",
    "فاستكمل_جيوميتري_ينير_باونداري_هل_جلب_تاج_اسم": "fastkml.geometry.InnerBoundaryIs.get_tag_name",
    "فاستكمل_ريجيستري_جلب_KW_ارجس": "fastkml.registry.GetKWArgs",
    "فاستكمل_ريجيستري_ريجيستري": "fastkml.registry.Registry",
    "فاستكمل_ريجيستري_ريجيستري_جلب": "fastkml.registry.Registry.get",
    "فاستكمل_ريجيستري_ريجيستري_ريجيستير": "fastkml.registry.Registry.register",
    "فاستكمل_ريجيستري_ريجيستري_عنصر": "fastkml.registry.RegistryItem",
    "فاستكمل_ريجيستري_ضبط_يليمينت": "fastkml.registry.SetElement",
    "فاستكمل_ريجيستري_كوستوم_جلب_KW_ارجس": "fastkml.registry.CustomGetKWArgs",
    "فاستكمل_ستيليس_بالون_ستيل": "fastkml.styles.BalloonStyle",
    "فاستكمل_ستيليس_بولي_ستيل": "fastkml.styles.PolyStyle",
    "فاستكمل_ستيليس_زوج": "fastkml.styles.Pair",
    "فاستكمل_ستيليس_ستيل": "fastkml.styles.Style",
    "فاستكمل_ستيليس_ستيل_طبّق": "fastkml.styles.StyleMap",
    "فاستكمل_ستيليس_ستيل_ورل": "fastkml.styles.StyleUrl",
    "فاستكمل_ستيليس_ستيل_ورل_جلب_تاج_اسم": "fastkml.styles.StyleUrl.get_tag_name",
    "فاستكمل_ستيليس_سطر_ستيل": "fastkml.styles.LineStyle",
    "فاستكمل_ستيليس_لابيل_ستيل": "fastkml.styles.LabelStyle",
    "فاستكمل_ستيليس_هوت_سبوت": "fastkml.styles.HotSpot",
    "فاستكمل_ستيليس_هوت_سبوت_جلب_تاج_اسم": "fastkml.styles.HotSpot.get_tag_name",
    "فاستكمل_ستيليس_يكون_ستيل": "fastkml.styles.IconStyle",
    "فاستكمل_عروض_ريجيون": "fastkml.views.Region",
    "فاستكمل_عروض_كاميرا": "fastkml.views.Camera",
    "فاستكمل_عروض_لات_لون_الت_بوكس": "fastkml.views.LatLonAltBox",
    "فاستكمل_عروض_لود": "fastkml.views.Lod",
    "فاستكمل_عروض_لوك_عند": "fastkml.views.LookAt",
    "فاستكمل_فاليداتور_فاليدات": "fastkml.validator.validate",
    "فاستكمل_فاليداتور_هاندل_فاليداتيون_خطأ": "fastkml.validator.handle_validation_error",
    "فاستكمل_فيتوريس_بلاسيمارك": "fastkml.features.Placemark",
    "فاستكمل_فيتوريس_سنيبيت": "fastkml.features.Snippet",
    "فاستكمل_فيتوريس_نيتورك_لينك": "fastkml.features.NetworkLink",
    "فاستكمل_كمل_KML": "fastkml.kml.KML",
    "فاستكمل_كمل_KML_ألحق": "fastkml.kml.KML.append",
    "فاستكمل_كمل_KML_اكتب": "fastkml.kml.KML.write",
    "فاستكمل_كمل_KML_بارس": "fastkml.kml.KML.parse",
    "فاستكمل_كمل_KML_جلب_تاج_اسم": "fastkml.kml.KML.get_tag_name",
    "فاستكمل_كمل_KML_يتري_يليمينت": "fastkml.kml.KML.etree_element",
    "فاستكمل_كمل_لكسمل_بارس_اند_فاليدات": "fastkml.kml.lxml_parse_and_validate",
    "فاستكمل_كونتينيرس_دوكومينت": "fastkml.containers.Document",
    "فاستكمل_كونتينيرس_دوكومينت_جلب_ستيل_حسب_ورل": "fastkml.containers.Document.get_style_by_url",
    "فاستكمل_كونتينيرس_فولدير": "fastkml.containers.Folder",
    "فاستكمل_لينكس_لينك": "fastkml.links.Link",
    "فاستكمل_لينكس_يكون": "fastkml.links.Icon",
    "فاستكمل_موديل_الياس": "fastkml.model.Alias",
    "فاستكمل_موديل_ريساورك_طبّق": "fastkml.model.ResourceMap",
    "فاستكمل_موديل_سكال": "fastkml.model.Scale",
    "فاستكمل_موديل_لوكاتيون": "fastkml.model.Location",
    "فاستكمل_موديل_موديل": "fastkml.model.Model",
    "فاستكمل_موديل_ورينتاتيون": "fastkml.model.Orientation",
    "فاستكمل_ميكسينس_وقت_ميكسين": "fastkml.mixins.TimeMixin",
    "فاستكمل_نيتورك_لينك_كونترول_نيتورك_لينك_كونترول": "fastkml.network_link_control.NetworkLinkControl",
    "فاستكمل_هيلبيرس_اتريبوت_صحيح_كوارج": "fastkml.helpers.attribute_int_kwarg",
    "فاستكمل_هيلبيرس_اتريبوت_عشري_كوارج": "fastkml.helpers.attribute_float_kwarg",
    "فاستكمل_هيلبيرس_اتريبوت_نص_كوارج": "fastkml.helpers.attribute_text_kwarg",
    "فاستكمل_هيلبيرس_اتريبوت_ينوم_كوارج": "fastkml.helpers.attribute_enum_kwarg",
    "فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت": "fastkml.helpers.datetime_subelement",
    "فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت_قائمة": "fastkml.helpers.datetime_subelement_list",
    "فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت_قائمة_كوارج": "fastkml.helpers.datetime_subelement_list_kwarg",
    "فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت_كوارج": "fastkml.helpers.datetime_subelement_kwarg",
    "فاستكمل_هيلبيرس_جلب_قيمة": "fastkml.helpers.get_value",
    "فاستكمل_هيلبيرس_جلب_كورد_ارجس": "fastkml.helpers.get_coord_args",
    "فاستكمل_هيلبيرس_جلب_نس": "fastkml.helpers.get_ns",
    "فاستكمل_هيلبيرس_سوبيليمينت_صحيح_كوارج": "fastkml.helpers.subelement_int_kwarg",
    "فاستكمل_هيلبيرس_سوبيليمينت_عشري_كوارج": "fastkml.helpers.subelement_float_kwarg",
    "فاستكمل_هيلبيرس_سوبيليمينت_منطقي_كوارج": "fastkml.helpers.subelement_bool_kwarg",
    "فاستكمل_هيلبيرس_سوبيليمينت_نص_قائمة_كوارج": "fastkml.helpers.subelement_text_list_kwarg",
    "فاستكمل_هيلبيرس_سوبيليمينت_نص_كوارج": "fastkml.helpers.subelement_text_kwarg",
    "فاستكمل_هيلبيرس_سوبيليمينت_ينوم_كوارج": "fastkml.helpers.subelement_enum_kwarg",
    "فاستكمل_هيلبيرس_صحيح_اتريبوت": "fastkml.helpers.int_attribute",
    "فاستكمل_هيلبيرس_صحيح_سوبيليمينت": "fastkml.helpers.int_subelement",
    "فاستكمل_هيلبيرس_عشري_اتريبوت": "fastkml.helpers.float_attribute",
    "فاستكمل_هيلبيرس_عشري_سوبيليمينت": "fastkml.helpers.float_subelement",
    "فاستكمل_هيلبيرس_كسمل_سوبيليمينت": "fastkml.helpers.xml_subelement",
    "فاستكمل_هيلبيرس_كسمل_سوبيليمينت_قائمة": "fastkml.helpers.xml_subelement_list",
    "فاستكمل_هيلبيرس_كسمل_سوبيليمينت_قائمة_كوارج": "fastkml.helpers.xml_subelement_list_kwarg",
    "فاستكمل_هيلبيرس_كسمل_سوبيليمينت_قائمة_مولتي_نس_كوارج": "fastkml.helpers.xml_subelement_list_multi_ns_kwarg",
    "فاستكمل_هيلبيرس_كسمل_سوبيليمينت_كوارج": "fastkml.helpers.xml_subelement_kwarg",
    "فاستكمل_هيلبيرس_كلين_نص": "fastkml.helpers.clean_string",
    "فاستكمل_هيلبيرس_كوردس_سوبيليمينت_قائمة": "fastkml.helpers.coords_subelement_list",
    "فاستكمل_هيلبيرس_كوردس_سوبيليمينت_قائمة_كوارج": "fastkml.helpers.coords_subelement_list_kwarg",
    "فاستكمل_هيلبيرس_منطقي_سوبيليمينت": "fastkml.helpers.bool_subelement",
    "فاستكمل_هيلبيرس_نص_اتريبوت": "fastkml.helpers.text_attribute",
    "فاستكمل_هيلبيرس_نص_سوبيليمينت": "fastkml.helpers.text_subelement",
    "فاستكمل_هيلبيرس_نص_سوبيليمينت_قائمة": "fastkml.helpers.text_subelement_list",
    "فاستكمل_هيلبيرس_نص_سوبيليمينت_كمل": "fastkml.helpers.text_subelement_kml",
    "فاستكمل_هيلبيرس_نود_نص": "fastkml.helpers.node_text",
    "فاستكمل_هيلبيرس_نود_نص_كوارج": "fastkml.helpers.node_text_kwarg",
    "فاستكمل_هيلبيرس_هاندل_خطأ": "fastkml.helpers.handle_error",
    "فاستكمل_هيلبيرس_ينوم_اتريبوت": "fastkml.helpers.enum_attribute",
    "فاستكمل_هيلبيرس_ينوم_سوبيليمينت": "fastkml.helpers.enum_subelement",
    "فاستكمل_وتيلس_جد": "fastkml.utils.find",
    "فاستكمل_وتيلس_جد_كل": "fastkml.utils.find_all",
    "فاستكمل_وتيلس_جلب_كل_اترس": "fastkml.utils.get_all_attrs",
    "فاستكمل_وتيلس_يملك_اتريبوت_قيم": "fastkml.utils.has_attribute_values",
    "فاستكمل_وفيرليس_جراوند_وفيرلي": "fastkml.overlays.GroundOverlay",
    "فاستكمل_وفيرليس_حجم": "fastkml.overlays.Size",
    "فاستكمل_وفيرليس_حجم_جلب_تاج_اسم": "fastkml.overlays.Size.get_tag_name",
    "فاستكمل_وفيرليس_روتاتيون_XY": "fastkml.overlays.RotationXY",
    "فاستكمل_وفيرليس_روتاتيون_XY_جلب_تاج_اسم": "fastkml.overlays.RotationXY.get_tag_name",
    "فاستكمل_وفيرليس_سكرين_XY": "fastkml.overlays.ScreenXY",
    "فاستكمل_وفيرليس_سكرين_XY_جلب_تاج_اسم": "fastkml.overlays.ScreenXY.get_tag_name",
    "فاستكمل_وفيرليس_سكرين_وفيرلي": "fastkml.overlays.ScreenOverlay",
    "فاستكمل_وفيرليس_عرض_فولوم": "fastkml.overlays.ViewVolume",
    "فاستكمل_وفيرليس_فوتو_وفيرلي": "fastkml.overlays.PhotoOverlay",
    "فاستكمل_وفيرليس_لات_لون_بوكس": "fastkml.overlays.LatLonBox",
    "فاستكمل_وفيرليس_وفيرلي_XY": "fastkml.overlays.OverlayXY",
    "فاستكمل_وفيرليس_وفيرلي_XY_جلب_تاج_اسم": "fastkml.overlays.OverlayXY.get_tag_name",
    "فاستكمل_وفيرليس_يماج_بيراميد": "fastkml.overlays.ImagePyramid",
    "فاستكمل_يكسيبتيونس_KML_اكتب_خطأ": "fastkml.exceptions.KMLWriteError",
    "فاستكمل_يكسيبتيونس_KML_بارس_خطأ": "fastkml.exceptions.KMLParseError",
    "فاستكمل_يكسيبتيونس_KML_ستشيما_خطأ": "fastkml.exceptions.KMLSchemaError",
    "فاستكمل_يكسيبتيونس_جيوميتري_خطأ": "fastkml.exceptions.GeometryError",
    "فاستكمل_يكسيبتيونس_فاست_KML_خطأ": "fastkml.exceptions.FastKMLError",
    "فاستكمل_ينومس_التيتود_نمط": "fastkml.enums.AltitudeMode",
    "فاستكمل_ينومس_التيتود_نمط_جلب_نس_يد": "fastkml.enums.AltitudeMode.get_ns_id",
    "فاستكمل_ينومس_بيانات_نوع": "fastkml.enums.DataType",
    "فاستكمل_ينومس_تاريخ_وقت_ريسولوتيون": "fastkml.enums.DateTimeResolution",
    "فاستكمل_ينومس_جريد_وريجين": "fastkml.enums.GridOrigin",
    "فاستكمل_ينومس_ديسبلي_نمط": "fastkml.enums.DisplayMode",
    "فاستكمل_ينومس_ريفريش_نمط": "fastkml.enums.RefreshMode",
    "فاستكمل_ينومس_ريلاكسيد_ينوم": "fastkml.enums.RelaxedEnum",
    "فاستكمل_ينومس_زوج_مفتاح": "fastkml.enums.PairKey",
    "فاستكمل_ينومس_شاب": "fastkml.enums.Shape",
    "فاستكمل_ينومس_عرض_ريفريش_نمط": "fastkml.enums.ViewRefreshMode",
    "فاستكمل_ينومس_فيربوسيتي": "fastkml.enums.Verbosity",
    "فاستكمل_ينومس_كولور_نمط": "fastkml.enums.ColorMode",
    "فاستكمل_ينومس_ونيتس": "fastkml.enums.Units",
}

FASTKML_CONSTS = {
    "فاستكمل_إعداد_ATOM": "fastkml.config.ATOM",
    "فاستكمل_إعداد_GX": "fastkml.config.GX",
    "فاستكمل_إعداد_GXNS": "fastkml.config.GXNS",
    "فاستكمل_إعداد_KML": "fastkml.config.KML",
    "فاستكمل_إعداد_KMLNS": "fastkml.config.KMLNS",
    "فاستكمل_إعداد_اتومنس": "fastkml.config.ATOMNS",
    "فاستكمل_جكس_تراك_TYPE_تشيكينج": "fastkml.gx.track.TYPE_CHECKING",
    "فاستكمل_ريجيستري_TYPE_تشيكينج": "fastkml.registry.TYPE_CHECKING",
    "فاستكمل_فاليداتور_TYPE_تشيكينج": "fastkml.validator.TYPE_CHECKING",
    "فاستكمل_فاليداتور_ريكوير_ONE_OF": "fastkml.validator.REQUIRE_ONE_OF",
    "فاستكمل_فاليداتور_موتوال_يكسكلوسيف": "fastkml.validator.MUTUAL_EXCLUSIVE",
    "فاستكمل_هيلبيرس_TYPE_تشيكينج": "fastkml.helpers.TYPE_CHECKING",
}

IMPORT_MODULES = ['fastkml', 'fastkml.atom', 'fastkml.config', 'fastkml.containers', 'fastkml.data', 'fastkml.enums', 'fastkml.exceptions', 'fastkml.features', 'fastkml.geometry', 'fastkml.gx.data', 'fastkml.gx.track', 'fastkml.helpers', 'fastkml.kml', 'fastkml.links', 'fastkml.mixins', 'fastkml.model', 'fastkml.network_link_control', 'fastkml.overlays', 'fastkml.registry', 'fastkml.styles', 'fastkml.times', 'fastkml.types', 'fastkml.utils', 'fastkml.validator', 'fastkml.views']
IMPORT_CHECK = r"(?<![\w.])(?:fastkml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTKML_HELP = [
    "# fastkml - مكتبة fastkml للغة APL",
]

_FASTKML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastkml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTKML_CONSTS:
        return FASTKML_CONSTS[word]
    if word in FASTKML_FUNCS:
        return FASTKML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTKML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTKML_TOKEN.sub(_fastkml_replace, text)
