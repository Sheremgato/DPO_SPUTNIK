# Контрольные снимки для четырёх парков Ростова-на-Дону

Проверка 13 декабря 2026 года. Для девяти дат Андрея не подтверждён пригодный независимый снимок более высокого разрешения. Финальную пару дат и версию `reference.gpkg` пока согласовать не удалось.

## Даты Sentinel‑2

Все продукты Андрея найдены в Copernicus STAC. Они относятся к тайлу `T37TEN` и относительной орбите `R121`. Проценты ниже описывают весь тайл. По сообщению Андрея, визуальная проверка SCL не выявила явных облаков в парках. Для приёмки входов Андрей отдельно рассчитывает пригодную площадь внутри каждого парка и общую пригодную площадь пары. [Летний каталог](https://stac.dataspace.copernicus.eu/v1/search?collections=sentinel-2-l2a&bbox=39.65,47.18,39.81,47.32&datetime=2026-08-01T00:00:00Z%2F2026-08-31T23:59:59Z&limit=100&fields=id,properties.datetime,properties.eo:cloud_cover,-assets,-links,-geometry,-bbox) · [Осенний каталог](https://stac.dataspace.copernicus.eu/v1/search?collections=sentinel-2-l2a&bbox=39.65,47.18,39.81,47.32&datetime=2026-09-01T00:00:00Z%2F2026-10-31T23:59:59Z&limit=100&fields=id,properties.datetime,properties.eo:cloud_cover,-assets,-links,-geometry,-bbox)

| Дата | Идентификатор продукта Copernicus без суффикса `.SAFE` | Облачность тайла |
|---|---|---:|
| 17.08.2026 | `S2B_MSIL2A_20260817T081559_N0512_R121_T37TEN_20260817T122121` | 0,00% |
| 22.08.2026 | `S2C_MSIL2A_20260822T081601_N0512_R121_T37TEN_20260822T120711` | 0,00% |
| 24.08.2026 | `S2A_MSIL2A_20260824T082021_N0512_R121_T37TEN_20260824T134110` | 0,00% |
| 01.09.2026 | `S2C_MSIL2A_20260901T081601_N0512_R121_T37TEN_20260901T120514` | 0,00% |
| 03.09.2026 | `S2A_MSIL2A_20260903T082601_N0512_R121_T37TEN_20260903T131912` | 17,56% |
| 11.09.2026 | `S2C_MSIL2A_20260911T081601_N0512_R121_T37TEN_20260911T120815` | 1,14% |
| 13.09.2026 | `S2A_MSIL2A_20260913T082021_N0512_R121_T37TEN_20260913T115558` | 4,07% |
| 11.10.2026 | `S2C_MSIL2A_20261011T081851_N0513_R121_T37TEN_20261011T121258` | 0,37% |
| 26.10.2026 | `S2B_MSIL2A_20261026T082029_N0513_R121_T37TEN_20261026T135941` | 0,08% |

## Что проверено по независимым источникам

Проверенный прямоугольник WGS84 охватывает все контуры и задан как `39.65,47.18,39.81,47.32` в порядке запад, юг, восток, север. В выборке OpenStreetMap пять объектов. Островского — way 73923156, Революции — way 24850683, «Дружба» — relation 2886011, Левобережный — way 583440369. Фонтанная площадь way 266634476 — отдельный соседний объект. При проверке покрытия четыре парка взяты по четырём именованным объектам. Если команда относит площадь к парку Революции, это стоит явно указать в версии границ. [Выборка Overpass Turbo](https://overpass-turbo.eu/s/2ARA) · [Лицензия OSM](https://www.openstreetmap.org/copyright)

| Парк | Фактическая дата съёмки в текущем Esri World Imagery | Исходное разрешение `SRC_RES` | Доля полигона в геометрии источника |
|---|---|---:|---:|
| Островского | 15.04.2025 | 0,50 м | 100% |
| Октябрьской Революции | 15.04.2025 | 0,50 м | 100% |
| «Дружба» | 04.05.2025 | 0,34 м | 100% |
| Левобережный | 15.04.2025 и 04.05.2025 | 0,50 и 0,34 м | 36% и 64% |

Источник этих четырёх строк — Vantor в мозаике Esri. Проценты рассчитаны пересечением полигонов OSM с контурами источников из уровня метаданных `/10`, в метрической проекции EPSG:32637. В охватывающем прямоугольнике есть также записи 15.04.2025 (0,34 м) и 30.04.2025 (0,31 м), которые не пересекают четыре проверенных парка. В архивах Wayback от 05.08, 24.09, 29.10 и 18.11.2026 у записей по району те же `SRC_DATE`. Дата релиза Wayback показывает версию мозаики. Для контроля сезонных дат сравниваем дату съёмки `SRC_DATE`. [Геометрии и атрибуты World Imagery](https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/10/query?geometry=39.65,47.18,39.81,47.32&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&returnGeometry=true&outSR=4326&outFields=%2A&f=json) · [Метаданные Wayback за ноябрь](https://metadata.maptiles.arcgis.com/arcgis/rest/services/World_Imagery_Metadata_2026_r11/MapServer/5/query?geometry=39.65,47.18,39.81,47.32&geometryType=esriGeometryEnvelope&inSR=4326&spatialRel=esriSpatialRelIntersects&returnGeometry=false&outFields=SRC_DATE,SRC_RES&f=pjson)

| Источник | Результат за август–октябрь 2026 г. | Условия доступа и публикации |
|---|---|---|
| OpenAerialMap | 0 сцен в STAC. Старый интерфейс также вернул 0 по району без фильтра дат. | Снимки каталога публикуются по CC BY 4.0 с атрибуцией. |
| CBERS‑4A WPM в INPE | 0 сцен в проверенных коллекциях L2 и L4. | Нет подходящего файла для проверки его условий. |
| NASA CMR, провайдер CSDA | 0 записей по району за период. | Результат относится к указанному провайдеру и выдаче CMR. |
| PlanetScope PSScene | Геопривязанный продукт с пикселем 3 м. Даты и покрытие требуют доступа к Explorer или Data API. | Education and Research Basic допускает публикацию аннотаций без исходных значений пикселей. Условия программы ограничивают публикацию исходных и обработанных растров с этими значениями. |
| GEODES CNES | В 68 открытых коллекциях нет Pléiades и SPOT 6/7. | Pléiades World Heritage распространяется отдельно через DINAMIS по условиям программы. |
| Airbus, Vantor, Роскосмос | Публичный индекс Vantor Open Data не показал выпуска для Ростова. Запросы к Airbus Archive Preview и API Роскосмоса вернули HTTP 403. Наличие сцен в платных или закрытых архивах остаётся открытым. | В случае доступа проверяем лицензию конкретной поставки и право передать материал проверяющему. |

[Запрос OpenAerialMap](https://api.imagery.hotosm.org/stac/search?bbox=39.65,47.18,39.81,47.32&datetime=2026-08-01T00:00:00Z%2F2026-10-31T23:59:59Z&limit=100) · [Лицензия OpenAerialMap](https://openaerialmap.org/about/) · [Запрос INPE](https://data.inpe.br/bdc/stac/v1/search?bbox=39.65,47.18,39.81,47.32&datetime=2026-08-01T00:00:00Z%2F2026-10-31T23:59:59Z&collections=CB4A-WPM-L4-DN-1,CB4A-WPM-L2-DN-1&limit=100) · [Запрос NASA CMR](https://cmr.earthdata.nasa.gov/search/granules.json?bounding_box=39.65,47.18,39.81,47.32&temporal=2026-08-01T00:00:00Z,2026-10-31T23:59:59Z&provider=CSDA&page_size=20)

[Спецификация PlanetScope](https://docs.planet.com/data/imagery/planetscope/) · [Поиск в Planet](https://docs.planet.com/platform/get-started/access-data/search-and-preview/) · [Условия Planet E&R](https://support.planet.com/hc/en-us/articles/22540409084701-Dataset-sharing-guidelines-for-the-Education-and-Research-Basic-program) · [Каталог Vantor Open Data](https://maxar-opendata.s3.amazonaws.com/events/catalog.json) · [Каталог GEODES](https://geodes-portal.cnes.fr/api/stac/collections) · [Pléiades World Heritage](https://dinamis.data-terra.org/en/pleiades-world-heritage/) · [Условия Airbus](https://space-solutions.airbus.com/legal/licences/) · [Геопортал Роскосмоса](https://delivery.gptl.ru/about)

Для Esri обычный слой World Imagery не предназначен для выгрузки офлайн-тайлов. В условиях отдельно разрешена публикация векторных объектов, оцифрованных в перечисленных приложениях ArcGIS. Эти условия не дают общего разрешения перепубликовать исходное изображение. [Условия слоя World Imagery](https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9) · [Правила оцифровки Esri](https://www.arcgis.com/home/item.html?id=8e90a00a0a6845a49262e0b756f57a10)

Для принятия контрольного кадра по каждой дате нужны его ID, время съёмки, продукт и разрешение, пригодное покрытие всех четырёх парков, способ дать проверяющему доступ и разрешение публиковать разметку. После получения доступа к архиву сначала проверяем дни Андрея и соседние даты, а затем фиксируем допустимый разрыв для конкретной пары по состоянию растительности и условиям съёмки.
