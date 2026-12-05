# مكتبة fastkml للغة APL

مكتبة fastkml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastkml`.

## التثبيت

```
عمار مكتبة تحميل fastkml
```

أو من داخل مشروعك:

```apl
استورد fastkml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastkml`، فلازم تكون متسطبة:

```
pip install fastkml
```

## الكلمات اللي بتضيفها

**189 عنصراً عربياً** (الدوال: 177، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستكمل_أنواع_يليمينت` | `fastkml.types.Element` | دالة |
| `فاستكمل_أنواع_يليمينت_ألحق` | `fastkml.types.Element.append` | دالة |
| `فاستكمل_أنواع_يليمينت_احذف` | `fastkml.types.Element.remove` | دالة |
| `فاستكمل_أنواع_يليمينت_جد` | `fastkml.types.Element.find` | دالة |
| `فاستكمل_أنواع_يليمينت_جلب` | `fastkml.types.Element.get` | دالة |
| `فاستكمل_أنواع_يليمينت_ضبط` | `fastkml.types.Element.set` | دالة |
| `فاستكمل_أنواع_يليمينت_فيندال` | `fastkml.types.Element.findall` | دالة |
| `فاستكمل_إعداد_ريجيستير_ناميسباسيس` | `fastkml.config.register_namespaces` | دالة |
| `فاستكمل_إعداد_ضبط_افتراضي_ناميسباسيس` | `fastkml.config.set_default_namespaces` | دالة |
| `فاستكمل_إعداد_ضبط_يتري_يمبليمينتاتيون` | `fastkml.config.set_etree_implementation` | دالة |
| `فاستكمل_اتوم_اوثور` | `fastkml.atom.Author` | دالة |
| `فاستكمل_اتوم_كونتريبوتور` | `fastkml.atom.Contributor` | دالة |
| `فاستكمل_اتوم_لينك` | `fastkml.atom.Link` | دالة |
| `فاستكمل_بيانات_بيانات` | `fastkml.data.Data` | دالة |
| `فاستكمل_بيانات_ستشيما` | `fastkml.data.Schema` | دالة |
| `فاستكمل_بيانات_ستشيما_ألحق` | `fastkml.data.Schema.append` | دالة |
| `فاستكمل_بيانات_ستشيما_بيانات` | `fastkml.data.SchemaData` | دالة |
| `فاستكمل_بيانات_ستشيما_بيانات_ألحق_بيانات` | `fastkml.data.SchemaData.append_data` | دالة |
| `فاستكمل_بيانات_سيمبل_بيانات` | `fastkml.data.SimpleData` | دالة |
| `فاستكمل_بيانات_سيمبل_فيلد` | `fastkml.data.SimpleField` | دالة |
| `فاستكمل_بيانات_يكستينديد_بيانات` | `fastkml.data.ExtendedData` | دالة |
| `فاستكمل_تيميس_ادجوست_تاريخ_إلى_ريسولوتيون` | `fastkml.times.adjust_date_to_resolution` | دالة |
| `فاستكمل_تيميس_كمل_تاريخ_وقت` | `fastkml.times.KmlDateTime` | دالة |
| `فاستكمل_تيميس_كمل_تاريخ_وقت_بارس` | `fastkml.times.KmlDateTime.parse` | دالة |
| `فاستكمل_تيميس_كمل_تاريخ_وقت_جلب_نس_يد` | `fastkml.times.KmlDateTime.get_ns_id` | دالة |
| `فاستكمل_تيميس_وقت_سبان` | `fastkml.times.TimeSpan` | دالة |
| `فاستكمل_تيميس_وقت_ستامب` | `fastkml.times.TimeStamp` | دالة |
| `فاستكمل_جكس_بيانات_سيمبل_اري_بيانات` | `fastkml.gx.data.SimpleArrayData` | دالة |
| `فاستكمل_جكس_بيانات_سيمبل_اري_فيلد` | `fastkml.gx.data.SimpleArrayField` | دالة |
| `فاستكمل_جكس_تراك_انجل` | `fastkml.gx.track.Angle` | دالة |
| `فاستكمل_جكس_تراك_تراك` | `fastkml.gx.track.Track` | دالة |
| `فاستكمل_جكس_تراك_تراك_عناصر_إلى_جيوميتري` | `fastkml.gx.track.track_items_to_geometry` | دالة |
| `فاستكمل_جكس_تراك_تراك_عنصر` | `fastkml.gx.track.TrackItem` | دالة |
| `فاستكمل_جكس_تراك_تراكس_إلى_جيوميتري` | `fastkml.gx.track.tracks_to_geometry` | دالة |
| `فاستكمل_جكس_تراك_مولتي_تراك` | `fastkml.gx.track.MultiTrack` | دالة |
| `فاستكمل_جيوميتري_إنشاء_كمل_جيوميتري` | `fastkml.geometry.create_kml_geometry` | دالة |
| `فاستكمل_جيوميتري_إنشاء_مولتيجيوميتري` | `fastkml.geometry.create_multigeometry` | دالة |
| `فاستكمل_جيوميتري_اوتير_باونداري_هل` | `fastkml.geometry.OuterBoundaryIs` | دالة |
| `فاستكمل_جيوميتري_اوتير_باونداري_هل_جلب_تاج_اسم` | `fastkml.geometry.OuterBoundaryIs.get_tag_name` | دالة |
| `فاستكمل_جيوميتري_باونداري_هل` | `fastkml.geometry.BoundaryIs` | دالة |
| `فاستكمل_جيوميتري_بوليجون` | `fastkml.geometry.Polygon` | دالة |
| `فاستكمل_جيوميتري_بوينت` | `fastkml.geometry.Point` | دالة |
| `فاستكمل_جيوميتري_سطر_نص` | `fastkml.geometry.LineString` | دالة |
| `فاستكمل_جيوميتري_سوبيليمينت_كورديناتيس_كوارج` | `fastkml.geometry.subelement_coordinates_kwarg` | دالة |
| `فاستكمل_جيوميتري_كورديناتيس` | `fastkml.geometry.Coordinates` | دالة |
| `فاستكمل_جيوميتري_كورديناتيس_جلب_تاج_اسم` | `fastkml.geometry.Coordinates.get_tag_name` | دالة |
| `فاستكمل_جيوميتري_كورديناتيس_سوبيليمينت` | `fastkml.geometry.coordinates_subelement` | دالة |
| `فاستكمل_جيوميتري_لينير_رينج` | `fastkml.geometry.LinearRing` | دالة |
| `فاستكمل_جيوميتري_مولتي_جيوميتري` | `fastkml.geometry.MultiGeometry` | دالة |
| `فاستكمل_جيوميتري_هاندل_ينفاليد_جيوميتري_خطأ` | `fastkml.geometry.handle_invalid_geometry_error` | دالة |
| `فاستكمل_جيوميتري_ينير_باونداري_هل` | `fastkml.geometry.InnerBoundaryIs` | دالة |
| `فاستكمل_جيوميتري_ينير_باونداري_هل_جلب_تاج_اسم` | `fastkml.geometry.InnerBoundaryIs.get_tag_name` | دالة |
| `فاستكمل_ريجيستري_جلب_KW_ارجس` | `fastkml.registry.GetKWArgs` | دالة |
| `فاستكمل_ريجيستري_ريجيستري` | `fastkml.registry.Registry` | دالة |
| `فاستكمل_ريجيستري_ريجيستري_جلب` | `fastkml.registry.Registry.get` | دالة |
| `فاستكمل_ريجيستري_ريجيستري_ريجيستير` | `fastkml.registry.Registry.register` | دالة |
| `فاستكمل_ريجيستري_ريجيستري_عنصر` | `fastkml.registry.RegistryItem` | دالة |
| `فاستكمل_ريجيستري_ضبط_يليمينت` | `fastkml.registry.SetElement` | دالة |
| `فاستكمل_ريجيستري_كوستوم_جلب_KW_ارجس` | `fastkml.registry.CustomGetKWArgs` | دالة |
| `فاستكمل_ستيليس_بالون_ستيل` | `fastkml.styles.BalloonStyle` | دالة |
| `فاستكمل_ستيليس_بولي_ستيل` | `fastkml.styles.PolyStyle` | دالة |
| `فاستكمل_ستيليس_زوج` | `fastkml.styles.Pair` | دالة |
| `فاستكمل_ستيليس_ستيل` | `fastkml.styles.Style` | دالة |
| `فاستكمل_ستيليس_ستيل_طبّق` | `fastkml.styles.StyleMap` | دالة |
| `فاستكمل_ستيليس_ستيل_ورل` | `fastkml.styles.StyleUrl` | دالة |
| `فاستكمل_ستيليس_ستيل_ورل_جلب_تاج_اسم` | `fastkml.styles.StyleUrl.get_tag_name` | دالة |
| `فاستكمل_ستيليس_سطر_ستيل` | `fastkml.styles.LineStyle` | دالة |
| `فاستكمل_ستيليس_لابيل_ستيل` | `fastkml.styles.LabelStyle` | دالة |
| `فاستكمل_ستيليس_هوت_سبوت` | `fastkml.styles.HotSpot` | دالة |
| `فاستكمل_ستيليس_هوت_سبوت_جلب_تاج_اسم` | `fastkml.styles.HotSpot.get_tag_name` | دالة |
| `فاستكمل_ستيليس_يكون_ستيل` | `fastkml.styles.IconStyle` | دالة |
| `فاستكمل_عروض_ريجيون` | `fastkml.views.Region` | دالة |
| `فاستكمل_عروض_كاميرا` | `fastkml.views.Camera` | دالة |
| `فاستكمل_عروض_لات_لون_الت_بوكس` | `fastkml.views.LatLonAltBox` | دالة |
| `فاستكمل_عروض_لود` | `fastkml.views.Lod` | دالة |
| `فاستكمل_عروض_لوك_عند` | `fastkml.views.LookAt` | دالة |
| `فاستكمل_فاليداتور_فاليدات` | `fastkml.validator.validate` | دالة |
| `فاستكمل_فاليداتور_هاندل_فاليداتيون_خطأ` | `fastkml.validator.handle_validation_error` | دالة |
| `فاستكمل_فيتوريس_بلاسيمارك` | `fastkml.features.Placemark` | دالة |
| `فاستكمل_فيتوريس_سنيبيت` | `fastkml.features.Snippet` | دالة |
| `فاستكمل_فيتوريس_نيتورك_لينك` | `fastkml.features.NetworkLink` | دالة |
| `فاستكمل_كمل_KML` | `fastkml.kml.KML` | دالة |
| `فاستكمل_كمل_KML_ألحق` | `fastkml.kml.KML.append` | دالة |
| `فاستكمل_كمل_KML_اكتب` | `fastkml.kml.KML.write` | دالة |
| `فاستكمل_كمل_KML_بارس` | `fastkml.kml.KML.parse` | دالة |
| `فاستكمل_كمل_KML_جلب_تاج_اسم` | `fastkml.kml.KML.get_tag_name` | دالة |
| `فاستكمل_كمل_KML_يتري_يليمينت` | `fastkml.kml.KML.etree_element` | دالة |
| `فاستكمل_كمل_لكسمل_بارس_اند_فاليدات` | `fastkml.kml.lxml_parse_and_validate` | دالة |
| `فاستكمل_كونتينيرس_دوكومينت` | `fastkml.containers.Document` | دالة |
| `فاستكمل_كونتينيرس_دوكومينت_جلب_ستيل_حسب_ورل` | `fastkml.containers.Document.get_style_by_url` | دالة |
| `فاستكمل_كونتينيرس_فولدير` | `fastkml.containers.Folder` | دالة |
| `فاستكمل_لينكس_لينك` | `fastkml.links.Link` | دالة |
| `فاستكمل_لينكس_يكون` | `fastkml.links.Icon` | دالة |
| `فاستكمل_موديل_الياس` | `fastkml.model.Alias` | دالة |
| `فاستكمل_موديل_ريساورك_طبّق` | `fastkml.model.ResourceMap` | دالة |
| `فاستكمل_موديل_سكال` | `fastkml.model.Scale` | دالة |
| `فاستكمل_موديل_لوكاتيون` | `fastkml.model.Location` | دالة |
| `فاستكمل_موديل_موديل` | `fastkml.model.Model` | دالة |
| `فاستكمل_موديل_ورينتاتيون` | `fastkml.model.Orientation` | دالة |
| `فاستكمل_ميكسينس_وقت_ميكسين` | `fastkml.mixins.TimeMixin` | دالة |
| `فاستكمل_نيتورك_لينك_كونترول_نيتورك_لينك_كونترول` | `fastkml.network_link_control.NetworkLinkControl` | دالة |
| `فاستكمل_هيلبيرس_اتريبوت_صحيح_كوارج` | `fastkml.helpers.attribute_int_kwarg` | دالة |
| `فاستكمل_هيلبيرس_اتريبوت_عشري_كوارج` | `fastkml.helpers.attribute_float_kwarg` | دالة |
| `فاستكمل_هيلبيرس_اتريبوت_نص_كوارج` | `fastkml.helpers.attribute_text_kwarg` | دالة |
| `فاستكمل_هيلبيرس_اتريبوت_ينوم_كوارج` | `fastkml.helpers.attribute_enum_kwarg` | دالة |
| `فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت` | `fastkml.helpers.datetime_subelement` | دالة |
| `فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت_قائمة` | `fastkml.helpers.datetime_subelement_list` | دالة |
| `فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت_قائمة_كوارج` | `fastkml.helpers.datetime_subelement_list_kwarg` | دالة |
| `فاستكمل_هيلبيرس_تاريخ_ووقت_سوبيليمينت_كوارج` | `fastkml.helpers.datetime_subelement_kwarg` | دالة |
| `فاستكمل_هيلبيرس_جلب_قيمة` | `fastkml.helpers.get_value` | دالة |
| `فاستكمل_هيلبيرس_جلب_كورد_ارجس` | `fastkml.helpers.get_coord_args` | دالة |
| `فاستكمل_هيلبيرس_جلب_نس` | `fastkml.helpers.get_ns` | دالة |
| `فاستكمل_هيلبيرس_سوبيليمينت_صحيح_كوارج` | `fastkml.helpers.subelement_int_kwarg` | دالة |
| `فاستكمل_هيلبيرس_سوبيليمينت_عشري_كوارج` | `fastkml.helpers.subelement_float_kwarg` | دالة |
| `فاستكمل_هيلبيرس_سوبيليمينت_منطقي_كوارج` | `fastkml.helpers.subelement_bool_kwarg` | دالة |
| `فاستكمل_هيلبيرس_سوبيليمينت_نص_قائمة_كوارج` | `fastkml.helpers.subelement_text_list_kwarg` | دالة |
| `فاستكمل_هيلبيرس_سوبيليمينت_نص_كوارج` | `fastkml.helpers.subelement_text_kwarg` | دالة |
| `فاستكمل_هيلبيرس_سوبيليمينت_ينوم_كوارج` | `fastkml.helpers.subelement_enum_kwarg` | دالة |
| `فاستكمل_هيلبيرس_صحيح_اتريبوت` | `fastkml.helpers.int_attribute` | دالة |
| `فاستكمل_هيلبيرس_صحيح_سوبيليمينت` | `fastkml.helpers.int_subelement` | دالة |
| `فاستكمل_هيلبيرس_عشري_اتريبوت` | `fastkml.helpers.float_attribute` | دالة |
| `فاستكمل_هيلبيرس_عشري_سوبيليمينت` | `fastkml.helpers.float_subelement` | دالة |
| `فاستكمل_هيلبيرس_كسمل_سوبيليمينت` | `fastkml.helpers.xml_subelement` | دالة |
| `فاستكمل_هيلبيرس_كسمل_سوبيليمينت_قائمة` | `fastkml.helpers.xml_subelement_list` | دالة |
| `فاستكمل_هيلبيرس_كسمل_سوبيليمينت_قائمة_كوارج` | `fastkml.helpers.xml_subelement_list_kwarg` | دالة |
| `فاستكمل_هيلبيرس_كسمل_سوبيليمينت_قائمة_مولتي_نس_كوارج` | `fastkml.helpers.xml_subelement_list_multi_ns_kwarg` | دالة |
| `فاستكمل_هيلبيرس_كسمل_سوبيليمينت_كوارج` | `fastkml.helpers.xml_subelement_kwarg` | دالة |
| `فاستكمل_هيلبيرس_كلين_نص` | `fastkml.helpers.clean_string` | دالة |
| `فاستكمل_هيلبيرس_كوردس_سوبيليمينت_قائمة` | `fastkml.helpers.coords_subelement_list` | دالة |
| `فاستكمل_هيلبيرس_كوردس_سوبيليمينت_قائمة_كوارج` | `fastkml.helpers.coords_subelement_list_kwarg` | دالة |
| `فاستكمل_هيلبيرس_منطقي_سوبيليمينت` | `fastkml.helpers.bool_subelement` | دالة |
| `فاستكمل_هيلبيرس_نص_اتريبوت` | `fastkml.helpers.text_attribute` | دالة |
| `فاستكمل_هيلبيرس_نص_سوبيليمينت` | `fastkml.helpers.text_subelement` | دالة |
| `فاستكمل_هيلبيرس_نص_سوبيليمينت_قائمة` | `fastkml.helpers.text_subelement_list` | دالة |
| `فاستكمل_هيلبيرس_نص_سوبيليمينت_كمل` | `fastkml.helpers.text_subelement_kml` | دالة |
| `فاستكمل_هيلبيرس_نود_نص` | `fastkml.helpers.node_text` | دالة |
| `فاستكمل_هيلبيرس_نود_نص_كوارج` | `fastkml.helpers.node_text_kwarg` | دالة |
| `فاستكمل_هيلبيرس_هاندل_خطأ` | `fastkml.helpers.handle_error` | دالة |
| `فاستكمل_هيلبيرس_ينوم_اتريبوت` | `fastkml.helpers.enum_attribute` | دالة |
| `فاستكمل_هيلبيرس_ينوم_سوبيليمينت` | `fastkml.helpers.enum_subelement` | دالة |
| `فاستكمل_وتيلس_جد` | `fastkml.utils.find` | دالة |
| `فاستكمل_وتيلس_جد_كل` | `fastkml.utils.find_all` | دالة |
| `فاستكمل_وتيلس_جلب_كل_اترس` | `fastkml.utils.get_all_attrs` | دالة |
| `فاستكمل_وتيلس_يملك_اتريبوت_قيم` | `fastkml.utils.has_attribute_values` | دالة |
| `فاستكمل_وفيرليس_جراوند_وفيرلي` | `fastkml.overlays.GroundOverlay` | دالة |
| `فاستكمل_وفيرليس_حجم` | `fastkml.overlays.Size` | دالة |
| `فاستكمل_وفيرليس_حجم_جلب_تاج_اسم` | `fastkml.overlays.Size.get_tag_name` | دالة |
| `فاستكمل_وفيرليس_روتاتيون_XY` | `fastkml.overlays.RotationXY` | دالة |
| `فاستكمل_وفيرليس_روتاتيون_XY_جلب_تاج_اسم` | `fastkml.overlays.RotationXY.get_tag_name` | دالة |
| `فاستكمل_وفيرليس_سكرين_XY` | `fastkml.overlays.ScreenXY` | دالة |
| `فاستكمل_وفيرليس_سكرين_XY_جلب_تاج_اسم` | `fastkml.overlays.ScreenXY.get_tag_name` | دالة |
| `فاستكمل_وفيرليس_سكرين_وفيرلي` | `fastkml.overlays.ScreenOverlay` | دالة |
| `فاستكمل_وفيرليس_عرض_فولوم` | `fastkml.overlays.ViewVolume` | دالة |
| `فاستكمل_وفيرليس_فوتو_وفيرلي` | `fastkml.overlays.PhotoOverlay` | دالة |
| `فاستكمل_وفيرليس_لات_لون_بوكس` | `fastkml.overlays.LatLonBox` | دالة |
| `فاستكمل_وفيرليس_وفيرلي_XY` | `fastkml.overlays.OverlayXY` | دالة |
| `فاستكمل_وفيرليس_وفيرلي_XY_جلب_تاج_اسم` | `fastkml.overlays.OverlayXY.get_tag_name` | دالة |
| `فاستكمل_وفيرليس_يماج_بيراميد` | `fastkml.overlays.ImagePyramid` | دالة |
| `فاستكمل_يكسيبتيونس_KML_اكتب_خطأ` | `fastkml.exceptions.KMLWriteError` | دالة |
| `فاستكمل_يكسيبتيونس_KML_بارس_خطأ` | `fastkml.exceptions.KMLParseError` | دالة |
| `فاستكمل_يكسيبتيونس_KML_ستشيما_خطأ` | `fastkml.exceptions.KMLSchemaError` | دالة |
| `فاستكمل_يكسيبتيونس_جيوميتري_خطأ` | `fastkml.exceptions.GeometryError` | دالة |
| `فاستكمل_يكسيبتيونس_فاست_KML_خطأ` | `fastkml.exceptions.FastKMLError` | دالة |
| `فاستكمل_ينومس_التيتود_نمط` | `fastkml.enums.AltitudeMode` | دالة |
| `فاستكمل_ينومس_التيتود_نمط_جلب_نس_يد` | `fastkml.enums.AltitudeMode.get_ns_id` | دالة |
| `فاستكمل_ينومس_بيانات_نوع` | `fastkml.enums.DataType` | دالة |
| `فاستكمل_ينومس_تاريخ_وقت_ريسولوتيون` | `fastkml.enums.DateTimeResolution` | دالة |
| `فاستكمل_ينومس_جريد_وريجين` | `fastkml.enums.GridOrigin` | دالة |
| `فاستكمل_ينومس_ديسبلي_نمط` | `fastkml.enums.DisplayMode` | دالة |
| `فاستكمل_ينومس_ريفريش_نمط` | `fastkml.enums.RefreshMode` | دالة |
| `فاستكمل_ينومس_ريلاكسيد_ينوم` | `fastkml.enums.RelaxedEnum` | دالة |
| `فاستكمل_ينومس_زوج_مفتاح` | `fastkml.enums.PairKey` | دالة |
| `فاستكمل_ينومس_شاب` | `fastkml.enums.Shape` | دالة |
| `فاستكمل_ينومس_عرض_ريفريش_نمط` | `fastkml.enums.ViewRefreshMode` | دالة |
| `فاستكمل_ينومس_فيربوسيتي` | `fastkml.enums.Verbosity` | دالة |
| `فاستكمل_ينومس_كولور_نمط` | `fastkml.enums.ColorMode` | دالة |
| `فاستكمل_ينومس_ونيتس` | `fastkml.enums.Units` | دالة |
| `فاستكمل_إعداد_ATOM` | `fastkml.config.ATOM` | ثابت |
| `فاستكمل_إعداد_GX` | `fastkml.config.GX` | ثابت |
| `فاستكمل_إعداد_GXNS` | `fastkml.config.GXNS` | ثابت |
| `فاستكمل_إعداد_KML` | `fastkml.config.KML` | ثابت |
| `فاستكمل_إعداد_KMLNS` | `fastkml.config.KMLNS` | ثابت |
| `فاستكمل_إعداد_اتومنس` | `fastkml.config.ATOMNS` | ثابت |
| `فاستكمل_جكس_تراك_TYPE_تشيكينج` | `fastkml.gx.track.TYPE_CHECKING` | ثابت |
| `فاستكمل_ريجيستري_TYPE_تشيكينج` | `fastkml.registry.TYPE_CHECKING` | ثابت |
| `فاستكمل_فاليداتور_TYPE_تشيكينج` | `fastkml.validator.TYPE_CHECKING` | ثابت |
| `فاستكمل_فاليداتور_ريكوير_ONE_OF` | `fastkml.validator.REQUIRE_ONE_OF` | ثابت |
| `فاستكمل_فاليداتور_موتوال_يكسكلوسيف` | `fastkml.validator.MUTUAL_EXCLUSIVE` | ثابت |
| `فاستكمل_هيلبيرس_TYPE_تشيكينج` | `fastkml.helpers.TYPE_CHECKING` | ثابت |
