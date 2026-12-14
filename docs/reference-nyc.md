# Контрольная разметка Нью-Йорка

Используем сцены Sentinel‑2 L2A T18TWL от 18.03 и 19.07.2022, общую сетку 10 м и EPSG:32618. Точки в четырёх парках отобраны блоками по [протоколу](reference-protocol.md). Основание класса — уверенная доля видимой зелёной растительности от 50%.

Мартовская съёмка NYC OTI проведена 18.03 на Манхэттене, 16.03 в Бронксе и 16.03 или 30.03 в Бруклине. Наблюдения Prospect Park ждут подтверждения конкретной даты. Июльская контрольная съёмка — USDA NAIP от 19.07.2022. [Даты NYC OTI](https://github.com/CityOfNewYork/nyc-planimetrics/blob/main/Capture_Rules.md) · [USDA NAIP](https://planetarycomputer.microsoft.com/dataset/naip)

Растры, манифесты, `candidates.gpkg` и HTML для разметки передаются в отдельном локальном пакете. Откройте HTML в браузере, оцените каждую ячейку и сохраните ответы JSON. Выполните импорт из распакованного пакета с установленным проектом.

```bash
python -m dpo_sputnik.reference_import \
  --candidates annotation/candidates.gpkg \
  --manifest annotation/manifest.json \
  --annotations answers.json \
  --output reference.gpkg
```

Команда сохраняет принятые метки в слое `reference`, журнал всех ячеек в слое `annotation_log`. После фиксации разметки применяйте подбор порога и оценку по [протоколу](reference-protocol.md) с датами весна–лето и соответствующими масками Нью-Йорка.
