# مكتبة votingsys للغة APL

مكتبة votingsys للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `votingsys`.

## التثبيت

```
عمار مكتبة تحميل votingsys
```

أو من داخل مشروعك:

```apl
استورد votingsys
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `votingsys`، فلازم تكون متسطبة:

```
pip install votingsys
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 12، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوتينجسيس_بيانات_اجريجاتيون_كومبوت_عدد_اجريجاتيد_داتافرام` | `votingsys.data.aggregation.compute_count_aggregated_dataframe` | دالة |
| `فوتينجسيس_بيانات_رانكينج_هل_فاليد_لينير_رانكينج` | `votingsys.data.ranking.is_valid_linear_ranking` | دالة |
| `فوتينجسيس_وتيلس_تيمينج_تيميبلوك` | `votingsys.utils.timing.timeblock` | دالة |
| `فوتينجسيس_وتيلس_داتافرام_احذف_زيرو_ويغت_روس` | `votingsys.utils.dataframe.remove_zero_weight_rows` | دالة |
| `فوتينجسيس_وتيلس_داتافرام_تشيك_كولومن_ميسينج` | `votingsys.utils.dataframe.check_column_missing` | دالة |
| `فوتينجسيس_وتيلس_داتافرام_تشيك_كولومن_يكسيست` | `votingsys.utils.dataframe.check_column_exist` | دالة |
| `فوتينجسيس_وتيلس_داتافرام_قيمة_عدد` | `votingsys.utils.dataframe.value_count` | دالة |
| `فوتينجسيس_وتيلس_داتافرام_مجموع_ويغتس_حسب_جمّع` | `votingsys.utils.dataframe.sum_weights_by_group` | دالة |
| `فوتينجسيس_وتيلس_داتافرام_ويغتيد_قيمة_عدد` | `votingsys.utils.dataframe.weighted_value_count` | دالة |
| `فوتينجسيس_وتيلس_كاونتير_تشيك_نون_نيجاتيف_عدد` | `votingsys.utils.counter.check_non_negative_count` | دالة |
| `فوتينجسيس_وتيلس_كاونتير_تشيك_نون_يمبتي_عدد` | `votingsys.utils.counter.check_non_empty_count` | دالة |
| `فوتينجسيس_وتيلس_مابينج_جد_أقصى_ين_مابينج` | `votingsys.utils.mapping.find_max_in_mapping` | دالة |
| `فوتينجسيس_وتيلس_تيمينج_TYPE_تشيكينج` | `votingsys.utils.timing.TYPE_CHECKING` | ثابت |
| `فوتينجسيس_وتيلس_كاونتير_TYPE_تشيكينج` | `votingsys.utils.counter.TYPE_CHECKING` | ثابت |
| `فوتينجسيس_وتيلس_مابينج_TYPE_تشيكينج` | `votingsys.utils.mapping.TYPE_CHECKING` | ثابت |
