<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

# التقرير الأكاديمي النهائي — تحسين صور لوحات السيارات الرمادية لرفع دقة التعرف على الحروف (<bdi dir="ltr">LPBlur</bdi>)
### مشروع مقرر معالجة الصور الرقمية (<bdi dir="ltr">Digital Image Processing Course Final Project</bdi>)

---

## البيانات المؤسسية ومعلومات المشروع (<bdi dir="ltr">Institutional &amp; Project Metadata</bdi>)

| البيان (<bdi dir="ltr">Field</bdi>) | التفاصيل (<bdi dir="ltr">Specification</bdi>) |
| :--- | :--- |
| **المؤسسة الأكاديمية (<bdi dir="ltr">Institution</bdi>)** | كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (<bdi dir="ltr">BFCAI</bdi>) |
| **الفرقة والقسم (<bdi dir="ltr">Level &amp; Dept.</bdi>)** | الفرقة الثالثة — قسم الذكاء الاصطناعي (<bdi dir="ltr">Artificial Intelligence Department</bdi>) |
| **الإشراف الأكاديمي (<bdi dir="ltr">Academic Supervision</bdi>)** | د. وفاء شلش (<bdi dir="ltr">Dr. Wafaa Shalash</bdi>) • م. يحيى حمزة (<bdi dir="ltr">Eng. Yahya Hamza</bdi>) |
| **الترخيص (<bdi dir="ltr">License</bdi>)** | رخصة <bdi dir="ltr">MIT</bdi> لكود وتوثيق المشروع فقط — [<bdi dir="ltr"><code>LICENSE</code></bdi>](../LICENSE) (<bdi dir="ltr">2026 LPBlur Project Team, BFCAI</bdi>)؛ ولا تشمل ملكية بيانات <bdi dir="ltr"><code>LPBlur Dataset</code></bdi> |
| **الداتاسيت (<bdi dir="ltr">Dataset</bdi>)** | <bdi dir="ltr"><strong>LPBlur</strong></bdi> (<bdi dir="ltr"><code>LPBlur Dataset/blur</code></bdi> و<bdi dir="ltr"><code>LPBlur Dataset/sharp</code></bdi>، <bdi dir="ltr"><code>10,408</code></bdi> زوجاً، <bdi dir="ltr"><code>350 × 150</code></bdi> بكسل) |
| **قاعدة التحويل الرمادي (<bdi dir="ltr">Grayscale Rule</bdi>)** | تحويل السطوع القياسي <bdi dir="ltr"><strong>ITU-R BT.601</strong></bdi> (<bdi dir="ltr"><code>Y = 0.299R + 0.587G + 0.114B</code></bdi>) بشكل متطابق على المدخلات والمراجع الحادة |
| **عزل التقسيمات (<bdi dir="ltr">Data Split Isolation</bdi>)** | تقسيم طبقي معزول: <bdi dir="ltr"><code>tuning_split</code></bdi> (<bdi dir="ltr"><code>n = 150</code></bdi>؛ <bdi dir="ltr"><code>50</code></bdi> لكل فئة) مقابل <bdi dir="ltr"><code>test_split</code></bdi> (<bdi dir="ltr"><code>n = 600</code></bdi>؛ <bdi dir="ltr"><code>200</code></bdi> لكل فئة؛ تداخل <bdi dir="ltr"><code>0</code></bdi>) |
| **الطرق المقيّمة (<bdi dir="ltr">Methods Evaluated</bdi>)** | 6 تقنيات كلاسيكية + 3 مسارات هجينة متعددة المراحل + <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> (الإجمالي <bdi dir="ltr"><code>11</code></bdi>) |
| **مقاييس التقييم (<bdi dir="ltr">Evaluation Metrics</bdi>)** | مقاييس مرجعية (<bdi dir="ltr"><strong>PSNR</strong></bdi>، <bdi dir="ltr"><strong>SSIM</strong></bdi>، <bdi dir="ltr"><strong>MSE</strong></bdi>) + مقروئية الـ <bdi dir="ltr"><strong>OCR</strong></bdi> عبر <bdi dir="ltr"><code>RapidOCR</code></bdi> (<bdi dir="ltr"><code>n = 593 / 600</code></bdi> لوحة صالحة) |

### فريق العمل (<bdi dir="ltr">Project Team</bdi>)

| # | الاسم (بالعربية) | الاسم بالإنجليزية (<bdi dir="ltr">Name</bdi>) | السكشن (<bdi dir="ltr">Section</bdi>) | رقم الكشف (<bdi dir="ltr">Roster No.</bdi>) |
| :---: | :--- | :--- | :---: | :---: |
| <bdi dir="ltr">1</bdi> | محمد اكرم عبد المجيد محمد عبد الحميد | <bdi dir="ltr">Mohamed Akram Abd El-Mageed</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">5</bdi> |
| <bdi dir="ltr">2</bdi> | محمد تامر محمد على الشيخ | <bdi dir="ltr">Mohamed Tamer Mohamed Elsheikh</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">6</bdi> |
| <bdi dir="ltr">3</bdi> | محمد صبحى ابراهيم على عيد | <bdi dir="ltr">Mohamed Sobhy Ibrahim Ali</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">10</bdi> |
| <bdi dir="ltr">4</bdi> | محمود محمد محمود محمد ابراهيم | <bdi dir="ltr">Mahmoud Mohamed Mahmoud</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">14</bdi> |
| <bdi dir="ltr">5</bdi> | مريم محمد محمد لطفى صالح | <bdi dir="ltr">Mariam Mohamed Mohamed Lotfy</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">16</bdi> |
| <bdi dir="ltr">6</bdi> | هبه الله محمد على فارس | <bdi dir="ltr">Heba Allah Mohamed Ali Fares</bdi> | سكشن <bdi dir="ltr">4</bdi> (<bdi dir="ltr">Section 4</bdi>) | <bdi dir="ltr">5</bdi> |

---

## الملخص التنفيذي (<bdi dir="ltr">Abstract</bdi>)

تعاني صور لوحات السيارات الملتقطة في المشاهد المرورية الحقيقية من تدهور مركّب يجمع بين تشوش الحركة (<bdi dir="ltr">Motion Blur</bdi>)، وضعف الإضاءة المحيطة، والوهج غير المتجانس، وضوضاء المستشعر والضغط. يصمّم هذا المشروع ويضبط ويقيّم منظومة معيارية من خوارزميات التحسين والاستعادة الكلاسيكية للصور الرمادية — إلى جانب ثلاثة مسارات هجينة — على عينة طبقية معزولة تضم <bdi dir="ltr"><code>750</code></bdi> زوجاً مستخلصة من داتاسيت <bdi dir="ltr"><strong>LPBlur</strong></bdi> البالغة <bdi dir="ltr"><code>10,408</code></bdi> زوج متطابق. تم تحويل الصور المشوشة والمراجع الحادة معاً وبنفس الدقة باستخدام أوزان <bdi dir="ltr">ITU-R BT.601</bdi> بدقة <bdi dir="ltr"><code>float64</code></bdi>، وضُبطت جميع المعاملات (<bdi dir="ltr"><code>81</code></bdi> تركيبة مرشحة) حصرياً على <bdi dir="ltr"><code>tuning_split</code></bdi> (<bdi dir="ltr"><code>150</code></bdi> زوجاً) قبل التقييم لمرة واحدة على <bdi dir="ltr"><code>test_split</code></bdi> المعزولة (<bdi dir="ltr"><code>600</code></bdi> زوج: <bdi dir="ltr"><code>200</code></bdi> <bdi dir="ltr"><code>low_light</code></bdi>، و<bdi dir="ltr"><code>200</code></bdi> <bdi dir="ltr"><code>normal_light</code></bdi>، و<bdi dir="ltr"><code>200</code></bdi> <bdi dir="ltr"><code>bright_glare</code></bdi>).

اقترن التقييم الكمي بمقاييس <bdi dir="ltr">MSE</bdi> و<bdi dir="ltr">PSNR</bdi> و<bdi dir="ltr">SSIM</bdi> مع الفحص البصري لـ <bdi dir="ltr"><code>12</code></bdi> لوحة اختبار طبقية وتقييم مقروئية النصوص عملياً عبر <bdi dir="ltr"><strong>RapidOCR</strong></bdi> (<bdi dir="ltr"><code>593 / 600</code></bdi> لوحة صالحة). أظهرت النتائج التجريبية أنه بينما تتصدر فلاتر التنعيم الطفيف الدقة البكسلية العامة واستقرار القراءة في الإضاءة المعتدلة (<bdi dir="ltr"><code>Median Filtering</code></bdi>: <bdi dir="ltr"><code>23.0661 dB</code></bdi> <bdi dir="ltr">PSNR</bdi>؛ <bdi dir="ltr"><code>Gaussian Filtering</code></bdi>: <bdi dir="ltr"><code>0.7015</code></bdi> <bdi dir="ltr">SSIM</bdi> و<bdi dir="ltr"><code>15.68%</code></bdi> قبول <bdi dir="ltr">OCR</bdi> إجمالي)، فإنها لا تعالج التعتيم الشديد. وفي شريحة <bdi dir="ltr"><code>low_light</code></bdi>، تُنتج مقارنة البكسل ضد مرجع معتم **مفارقة <bdi dir="ltr">PSNR</bdi>** (<bdi dir="ltr"><code>Baseline</code></bdi> عند <bdi dir="ltr"><code>29.95 dB</code></bdi> رغم ضعف وضوح الحروف)؛ وهنا يحسم <bdi dir="ltr">OCR</bdi> المفارقة بتصدر <bdi dir="ltr"><strong><code>Median + CLAHE + Unsharp</code></strong></bdi> **المركز الأول في جميع مقاييس القبول المعتمدة في <bdi dir="ltr"><code>low_light</code></bdi>** (<bdi dir="ltr"><code>16.08%</code></bdi> قبول مقابل <bdi dir="ltr"><code>13.57%</code></bdi> للـ <bdi dir="ltr">Baseline</bdi>، و<bdi dir="ltr"><code>char_sim = 0.0991</code></bdi>، و<bdi dir="ltr"><code>alnum_char_sim = 0.1019</code></bdi>)، وحلول <bdi dir="ltr"><code>Gamma Correction</code></bdi> (<bdi dir="ltr"><code>gamma = 0.55</code></bdi>) ثانياً (<bdi dir="ltr"><code>char_sim = 0.0933</code></bdi> مع مضاعفة التطابق التام)، بينما يحقق <bdi dir="ltr"><code>CLAHE</code></bdi> أعلى تشابه خام إجمالي (<bdi dir="ltr"><code>0.1911</code></bdi>) وأعلى ثقة خام (<bdi dir="ltr"><code>0.2503</code></bdi>). في المقابل، تُضعف <bdi dir="ltr"><code>Histogram Equalization</code></bdi> (<bdi dir="ltr"><code>11.3577 dB</code></bdi> <bdi dir="ltr">PSNR</bdi>) ومرشح <bdi dir="ltr"><code>Wiener Filtering</code></bdi> الثابت (<bdi dir="ltr"><code>0.1708</code></bdi> تشابه <bdi dir="ltr">OCR</bdi> خام) جودة القراءة بسبب تشبّع الخلفية وتموّجات الرنين الناتجة عن عدم تطابق <bdi dir="ltr">PSF</bdi>.

---

## 1. صياغة المشكلة والقيود الهندسية (<bdi dir="ltr">Problem Formulation &amp; Project Constraints</bdi>)

تعتمد أنظمة التعرف الآلي على لوحات السيارات (<bdi dir="ltr">ALPR</bdi>) على وضوح حدود الحروف، والتباين الحاد بين الحرف والخلفية، وانخفاض الضوضاء، إلا أن الصور المرورية الميدانية غالباً ما تتدهور بفعل تشوش الحركة والإضاءة القاسية. ووفق متطلبات المشروع، تم الالتزام بخمسة ضوابط هندسية صارمة:

1. **المعالجة الرمادية الإلزامية (<bdi dir="ltr">Mandatory Grayscale Processing</bdi>):** تحويل الصور المشوشة والمراجع الحادة معاً قبل أي معالجة أو تقييم عبر دالة <bdi dir="ltr"><strong>ITU-R BT.601</strong></bdi> في [<bdi dir="ltr"><code>src/data_loader.py</code></bdi>](../src/data_loader.py):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$Y = \operatorname{clip}\!\left(\operatorname{round}(0.299\,R + 0.587\,G + 0.114\,B),\; 0,\; 255\right)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

   تُحسب هذه المعادلة بدقة مضاعفة (<bdi dir="ltr"><code>float64</code></bdi>) للطرفين لمنع أي تحيز في سلم الإضاءة.
2. **حجم العينة الاختبارية (<bdi dir="ltr">≥ 500 Pairs Required</bdi>):** تغطي <bdi dir="ltr"><code>test_split</code></bdi> <bdi dir="ltr"><code>600</code></bdi> زوج اختبار (<bdi dir="ltr"><code>200</code></bdi> في كلٍ من <bdi dir="ltr"><code>low_light</code></bdi> و<bdi dir="ltr"><code>normal_light</code></bdi> و<bdi dir="ltr"><code>bright_glare</code></bdi>).
3. **أولوية الطرق الكلاسيكية (<bdi dir="ltr">Classical Course Methods First</bdi>):** تنفيذ ست تقنيات كلاسيكية من مقرر المادة (<bdi dir="ltr">Sections 1–7</bdi> و<bdi dir="ltr">Lectures 3 &amp; 7</bdi>) في [<bdi dir="ltr"><code>src/enhancement.py</code></bdi>](../src/enhancement.py)، مع ثلاثة مسارات هجينة (<bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>، <bdi dir="ltr"><code>Wiener + CLAHE</code></bdi>، <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>).
4. **منع تسريب البيانات (<bdi dir="ltr">Strict Zero-Leakage Data Hygiene</bdi>):** حصر ضبط المعاملات في [<bdi dir="ltr"><code>outputs/manifests/tuning_split.csv</code></bdi>](../outputs/manifests/tuning_split.csv) (<bdi dir="ltr"><code>n = 150</code></bdi>)، وتثبيتها في [<bdi dir="ltr"><code>config.py</code></bdi>](../config.py) (<bdi dir="ltr"><code>LOCKED_PARAMS</code></bdi>) و[<bdi dir="ltr"><code>outputs/tables/locked_params.json</code></bdi>](../outputs/tables/locked_params.json)، قبل التقييم الوحيد على [<bdi dir="ltr"><code>outputs/manifests/test_split.csv</code></bdi>](../outputs/manifests/test_split.csv) (<bdi dir="ltr"><code>n = 600</code></bdi>).
5. **تكامل التقييم الكمي والبصري والـ <bdi dir="ltr">OCR</bdi>:** حساب <bdi dir="ltr">PSNR</bdi> و<bdi dir="ltr">SSIM</bdi> و<bdi dir="ltr">MSE</bdi> عبر [<bdi dir="ltr"><code>src/metrics.py</code></bdi>](../src/metrics.py)، وفحص <bdi dir="ltr"><code>12</code></bdi> لوحة بصرية (<bdi dir="ltr"><code>outputs/figures/03_*.png</code></bdi>)، واختبار مقروئية الحروف عبر [<bdi dir="ltr"><code>scripts/04_ocr_evaluation.py</code></bdi>](../scripts/04_ocr_evaluation.py).

---

## 2. فحص الداتاسيت والتحويل الرمادي والتقسيم الطبقي (<bdi dir="ltr">Dataset Audit &amp; Split Stratification</bdi>)

فهرست الخطوة الأولى ([<bdi dir="ltr"><code>scripts/01_prepare_and_analyze_dataset.py</code></bdi>](../scripts/01_prepare_and_analyze_dataset.py)) داتاسيت <bdi dir="ltr"><strong>LPBlur</strong></bdi> المحلية وتحققت من تطابق <bdi dir="ltr"><code>10,408</code></bdi> زوج <bdi dir="ltr"><code>.jpg</code></bdi> بأبعاد <bdi dir="ltr"><code>150 × 350</code></bdi> بكسل (<bdi dir="ltr"><code>0</code></bdi> ملفات مفردة). ونظراً لخلو المجلدات الأصلية من تصنيفات الإضاءة، استُخدم متوسط شدة الرمادي للصورة المشوشة <bdi dir="ltr"><code>blur_mean</code></bdi> فقط للتصنيف الطبقي دون الاطلاع على المراجع الحادة (<bdi dir="ltr"><code>RANDOM_SEED = 42</code></bdi>):

- **فئة <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>blur_mean &lt; 65.0</code></bdi>):** <bdi dir="ltr"><code>3,283</code></bdi> زوجاً إجمالاً ← <bdi dir="ltr"><code>50</code></bdi> <bdi dir="ltr">tuning</bdi> و<bdi dir="ltr"><code>200</code></bdi> <bdi dir="ltr">test</bdi>.
- **فئة <bdi dir="ltr"><code>normal_light</code></bdi> (<bdi dir="ltr"><code>65.0 &le; blur_mean &lt; 135.0</code></bdi>):** <bdi dir="ltr"><code>4,602</code></bdi> زوجاً إجمالاً ← <bdi dir="ltr"><code>50</code></bdi> <bdi dir="ltr">tuning</bdi> و<bdi dir="ltr"><code>200</code></bdi> <bdi dir="ltr">test</bdi>.
- **فئة <bdi dir="ltr"><code>bright_glare</code></bdi> (<bdi dir="ltr"><code>blur_mean &ge; 135.0</code></bdi>):** <bdi dir="ltr"><code>2,523</code></bdi> زوجاً إجمالاً ← <bdi dir="ltr"><code>50</code></bdi> <bdi dir="ltr">tuning</bdi> و<bdi dir="ltr"><code>200</code></bdi> <bdi dir="ltr">test</bdi>.

ثبت برمجياً وجود **<bdi dir="ltr"><code>0</code></bdi> ملف مشترك** بين <bdi dir="ltr"><code>tuning_split.csv</code></bdi> (<bdi dir="ltr"><code>150</code></bdi>) و<bdi dir="ltr"><code>test_split.csv</code></bdi> (<bdi dir="ltr"><code>600</code></bdi>). ويلخص الجدول 1 إحصائيات الشدة والتباين (<bdi dir="ltr">Std</bdi>) وحدّة الحواف (<bdi dir="ltr">Laplacian Variance</bdi>) وأداء الخط الأساسي من [<bdi dir="ltr"><code>outputs/tables/dataset_summary.csv</code></bdi>](../outputs/tables/dataset_summary.csv).

### جدول 1: إحصائيات الإضاءة والتدهور الأساسي في الداتاسيت (<bdi dir="ltr">Mean ± Std</bdi>)

| المجموعة (<bdi dir="ltr">Split</bdi>) | فئة الإضاءة (<bdi dir="ltr">Condition</bdi>) | الأزواج (<bdi dir="ltr">Pairs</bdi>) | <bdi dir="ltr">Blur Mean</bdi> | <bdi dir="ltr">Sharp Mean</bdi> | <bdi dir="ltr">Blur Std</bdi> | <bdi dir="ltr">Blur LapVar</bdi> | <bdi dir="ltr">Sharp LapVar</bdi> | <bdi dir="ltr">Baseline PSNR (dB)</bdi> | <bdi dir="ltr">Baseline SSIM</bdi> |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| <bdi dir="ltr">Tuning</bdi> | <bdi dir="ltr"><code>low_light</code></bdi> | <bdi dir="ltr">50</bdi> | <bdi dir="ltr"><code>44.75 ± 12.70</code></bdi> | <bdi dir="ltr"><code>46.17 ± 13.12</code></bdi> | <bdi dir="ltr"><code>19.28 ± 8.46</code></bdi> | <bdi dir="ltr"><code>4.17 ± 1.85</code></bdi> | <bdi dir="ltr"><code>6.21 ± 3.50</code></bdi> | <bdi dir="ltr"><code>29.3000 ± 4.3233</code></bdi> | <bdi dir="ltr"><code>0.8419 ± 0.0895</code></bdi> |
| <bdi dir="ltr">Tuning</bdi> | <bdi dir="ltr"><code>normal_light</code></bdi> | <bdi dir="ltr">50</bdi> | <bdi dir="ltr"><code>97.74 ± 19.95</code></bdi> | <bdi dir="ltr"><code>100.51 ± 19.76</code></bdi> | <bdi dir="ltr"><code>42.94 ± 13.01</code></bdi> | <bdi dir="ltr"><code>7.29 ± 3.11</code></bdi> | <bdi dir="ltr"><code>18.24 ± 9.09</code></bdi> | <bdi dir="ltr"><code>20.8607 ± 2.9411</code></bdi> | <bdi dir="ltr"><code>0.6515 ± 0.0941</code></bdi> |
| <bdi dir="ltr">Tuning</bdi> | <bdi dir="ltr"><code>bright_glare</code></bdi> | <bdi dir="ltr">50</bdi> | <bdi dir="ltr"><code>160.00 ± 15.11</code></bdi> | <bdi dir="ltr"><code>160.90 ± 14.74</code></bdi> | <bdi dir="ltr"><code>56.94 ± 10.99</code></bdi> | <bdi dir="ltr"><code>9.95 ± 4.02</code></bdi> | <bdi dir="ltr"><code>23.66 ± 10.31</code></bdi> | <bdi dir="ltr"><code>18.7492 ± 1.5381</code></bdi> | <bdi dir="ltr"><code>0.6060 ± 0.0675</code></bdi> |
| <bdi dir="ltr">Test</bdi> | <bdi dir="ltr"><code>low_light</code></bdi> | <bdi dir="ltr">200</bdi> | <bdi dir="ltr"><code>41.64 ± 13.83</code></bdi> | <bdi dir="ltr"><code>42.89 ± 14.36</code></bdi> | <bdi dir="ltr"><code>17.27 ± 8.58</code></bdi> | <bdi dir="ltr"><code>3.63 ± 1.39</code></bdi> | <bdi dir="ltr"><code>6.04 ± 4.60</code></bdi> | <bdi dir="ltr"><code>29.9469 ± 5.2550</code></bdi> | <bdi dir="ltr"><code>0.8432 ± 0.1066</code></bdi> |
| <bdi dir="ltr">Test</bdi> | <bdi dir="ltr"><code>normal_light</code></bdi> | <bdi dir="ltr">200</bdi> | <bdi dir="ltr"><code>99.14 ± 21.37</code></bdi> | <bdi dir="ltr"><code>102.15 ± 21.66</code></bdi> | <bdi dir="ltr"><code>43.83 ± 14.00</code></bdi> | <bdi dir="ltr"><code>7.81 ± 3.76</code></bdi> | <bdi dir="ltr"><code>19.01 ± 8.33</code></bdi> | <bdi dir="ltr"><code>20.5083 ± 2.7522</code></bdi> | <bdi dir="ltr"><code>0.6410 ± 0.0814</code></bdi> |
| <bdi dir="ltr">Test</bdi> | <bdi dir="ltr"><code>bright_glare</code></bdi> | <bdi dir="ltr">200</bdi> | <bdi dir="ltr"><code>163.65 ± 20.01</code></bdi> | <bdi dir="ltr"><code>164.97 ± 19.00</code></bdi> | <bdi dir="ltr"><code>54.84 ± 12.15</code></bdi> | <bdi dir="ltr"><code>9.59 ± 4.46</code></bdi> | <bdi dir="ltr"><code>23.90 ± 10.21</code></bdi> | <bdi dir="ltr"><code>18.6720 ± 2.0168</code></bdi> | <bdi dir="ltr"><code>0.6115 ± 0.0876</code></bdi> |

توثّق الرسوم البيانية [<bdi dir="ltr"><code>01_dataset_distributions.png</code></bdi>](../outputs/figures/01_dataset_distributions.png) و[<bdi dir="ltr"><code>01_blur_vs_sharp_samples.png</code></bdi>](../outputs/figures/01_blur_vs_sharp_samples.png) توزيعات الشدة والهيستوجرام؛ ويُلاحظ في جميع الشرائح هبوط حاد في <bdi dir="ltr"><code>Laplacian Variance</code></bdi> بنسبة تقارب <bdi dir="ltr">40–60%</bdi> بفعل التشوش وتقلّص التشتت التبايني (<bdi dir="ltr"><code>Blur Std</code></bdi> مقارنةً بـ <bdi dir="ltr"><code>Sharp Std</code></bdi>).

---

## 3. منهجية التحسين والمعاملات المثبّتة (<bdi dir="ltr">Enhancement Methodology &amp; Locked Parameters</bdi>)

### 3.1 الصياغات الكلاسيكية والمسارات الهجينة (<bdi dir="ltr">Classical &amp; Hybrid Formulations</bdi>)

1. **معادلة الهيستوجرام العام (<bdi dir="ltr"><code>Histogram Equalization</code></bdi>):** تحويل جدول بحث عبر دالة التوزيع التراكمي <bdi dir="ltr">CDF</bdi> باستخدام <bdi dir="ltr"><code>np.bincount</code></bdi> و<bdi dir="ltr"><code>np.cumsum</code></bdi> (السكشن 3):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$s_k = \operatorname{round}\!\left(255 \sum_{j=0}^{k} \frac{n_j}{MN}\right)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

2. **تعديل الهيستوجرام التكيفي محدود التباين (<bdi dir="ltr"><code>CLAHE</code></bdi>):** تعديل محلي على شبكة مربعات (<bdi dir="ltr"><code>tile_grid_size</code></bdi>) مع قص الذروات عند <bdi dir="ltr"><code>clip_limit</code></bdi> والاستيفاء الثنائي بين المربعات (<bdi dir="ltr">Section 3, Slide 37</bdi>).
3. **التحويل الأسي / جاما (<bdi dir="ltr"><code>Gamma Correction</code></bdi>):** تحويل بكسلي <bdi dir="ltr">LUT</bdi> بقيمة <bdi dir="ltr"><code>gamma &lt; 1</code></bdi> لتوسيع النطاق الداكن (<bdi dir="ltr">Section 3, Slide 20</bdi>):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$s = \operatorname{round}\!\left(255 \cdot \left(\frac{r}{255}\right)^{\gamma}\right)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

4. **تحديد الحواف بالماسك غير الحاد (<bdi dir="ltr"><code>Unsharp Masking</code></bdi>):** تعزيز الترددات العالية باستخدام <bdi dir="ltr"><code>BORDER_REPLICATE</code></bdi> (<bdi dir="ltr">Lecture 3, Slides 30–34; Book §3.2.7</bdi>):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$\hat{f} = \operatorname{clip}\!\left(f + k\,(f - G_\sigma * f),\; 0,\; 255\right)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

5. **استعادة التردد بمرشح فينر (<bdi dir="ltr"><code>Wiener Filtering</code></bdi>):** استرجاع عكسي منظّم في مجال <bdi dir="ltr">2D FFT</bdi> مع حشو حواف متماثل (<bdi dir="ltr"><code>edge</code> padding</bdi>) لمنع التموجات الدائرية عند الحواف (<bdi dir="ltr">Lecture 7; Book §5.8–5.9; Section 5, Slide 41</bdi>)، ويدعم دوال <bdi dir="ltr">PSF</bdi> الخطية للحركة والغاوسية:

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$\hat{F}(u,v) = \frac{H^*(u,v)}{|H(u,v)|^2 + K}\,G(u,v)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

6. **التنعيم المكاني (<bdi dir="ltr"><code>Gaussian Filtering</code></bdi> و<bdi dir="ltr"><code>Median Filtering</code></bdi>):** التفاف غاوسي متناظر مع <bdi dir="ltr"><code>BORDER_REPLICATE</code></bdi> وفلتر وسطي لاخطي عبر <bdi dir="ltr"><code>cv2.medianBlur</code></bdi> (<bdi dir="ltr">Section 4 &amp; 6; Book §3.2.2, §5.6.1</bdi>).
7. **المسارات الهجينة (<bdi dir="ltr">Hybrid Pipelines</bdi>):**
   - **<bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>:** استعادة التباين المحلي يتبعها تحديد الحواف.
   - **<bdi dir="ltr"><code>Wiener + CLAHE</code></bdi>:** استعادة ترددية يتبعها تحسين تباين محلي.
   - **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>:** تنقية أولية خفيفة (<bdi dir="ltr"><code>3 × 3</code></bdi>) للحد من الضوضاء قبل <bdi dir="ltr"><code>CLAHE</code></bdi> و<bdi dir="ltr"><code>Unsharp Masking</code></bdi>.

### 3.2 بروتوكول ضبط المعاملات على <bdi dir="ltr"><code>tuning_split</code></bdi> فقط

نفّذت الخطوة الثانية ([<bdi dir="ltr"><code>scripts/02_tune_parameters.py</code></bdi>](../scripts/02_tune_parameters.py)) مسحاً شاملاً لـ **<bdi dir="ltr"><code>81</code></bdi> تركيبة معاملات** حصرياً على <bdi dir="ltr"><code>tuning_split.csv</code></bdi> (<bdi dir="ltr"><code>n = 150</code></bdi>؛ محفوظة في [<bdi dir="ltr"><code>outputs/tables/tuning_results.csv</code></bdi>](../outputs/tables/tuning_results.csv)):

- **ضبط <bdi dir="ltr"><code>Gamma Correction</code></bdi> وفق <bdi dir="ltr">Option A</bdi>:** بدلاً من اختيار أضعف قيمة <bdi dir="ltr"><code>0.85</code></bdi> للبقاء قرب البكسلات المعتمة، قُيّمت قيم <bdi dir="ltr"><code>{0.45, 0.55, 0.65, 0.75, 0.85}</code></bdi> على شريحة <bdi dir="ltr"><code>low_light</code></bdi> فقط (<bdi dir="ltr"><code>n = 50</code></bdi>) بوزن <bdi dir="ltr"><code>2*rank(low_light_ssim_mean) + rank(low_light_std_mean) + rank(low_light_lap_var_mean)</code></bdi>:

| <bdi dir="ltr"><code>gamma</code></bdi> | <bdi dir="ltr"><code>low_light</code> SSIM</bdi> | <bdi dir="ltr"><code>low_light</code> Std</bdi> | <bdi dir="ltr"><code>low_light</code> LapVar</bdi> | <bdi dir="ltr">Overall SSIM</bdi> | <bdi dir="ltr">Overall PSNR (dB)</bdi> | درجة <bdi dir="ltr">Option A</bdi> |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| <bdi dir="ltr"><code>0.45</code></bdi> | <bdi dir="ltr"><code>0.5486</code></bdi> | <bdi dir="ltr"><code>23.4751</code></bdi> | <bdi dir="ltr"><code>8.1694</code></bdi> | <bdi dir="ltr"><code>0.5508</code></bdi> | <bdi dir="ltr"><code>12.4544</code></bdi> | <bdi dir="ltr"><code>11.0</code></bdi> |
| **<bdi dir="ltr"><code>0.55</code></bdi>** | **<bdi dir="ltr"><code>0.6234</code></bdi>** | **<bdi dir="ltr"><code>23.5495</code></bdi>** | **<bdi dir="ltr"><code>7.5451</code></bdi>** | **<bdi dir="ltr"><code>0.5937</code></bdi>** | **<bdi dir="ltr"><code>14.4487</code></bdi>** | **<bdi dir="ltr"><code>13.0</code> (المختارة)</bdi>** |
| <bdi dir="ltr"><code>0.65</code></bdi> | <bdi dir="ltr"><code>0.6984</code></bdi> | <bdi dir="ltr"><code>23.0941</code></bdi> | <bdi dir="ltr"><code>6.9524</code></bdi> | <bdi dir="ltr"><code>0.6335</code></bdi> | <bdi dir="ltr"><code>16.5550</code></bdi> | <bdi dir="ltr"><code>12.0</code></bdi> |
| <bdi dir="ltr"><code>0.75</code></bdi> | <bdi dir="ltr"><code>0.7655</code></bdi> | <bdi dir="ltr"><code>22.2596</code></bdi> | <bdi dir="ltr"><code>6.2820</code></bdi> | <bdi dir="ltr"><code>0.6665</code></bdi> | <bdi dir="ltr"><code>18.7529</code></bdi> | <bdi dir="ltr"><code>12.0</code></bdi> |
| <bdi dir="ltr"><code>0.85</code></bdi> | <bdi dir="ltr"><code>0.8153</code></bdi> | <bdi dir="ltr"><code>21.1021</code></bdi> | <bdi dir="ltr"><code>5.4869</code></bdi> | <bdi dir="ltr"><code>0.6895</code></bdi> | <bdi dir="ltr"><code>20.9861</code></bdi> | <bdi dir="ltr"><code>12.0</code></bdi> |

- **بقية الطرق:** اختيرت عبر تعظيم <bdi dir="ltr"><code>rank(ssim_mean) + rank(psnr_mean)</code></bdi> على كامل الـ <bdi dir="ltr"><code>150</code></bdi> زوج ضبط.

### جدول 2: المعاملات المثبّتة (<bdi dir="ltr"><code>config.py</code> / <code>locked_params.json</code></bdi>)

| مفتاح الطريقة (<bdi dir="ltr">Method Key</bdi>) | المعاملات المثبّتة (<bdi dir="ltr">Locked Parameters</bdi>) |
| :--- | :--- |
| <bdi dir="ltr"><code>clahe</code></bdi> | <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>tile_grid_size = (8, 8)</code></bdi> |
| <bdi dir="ltr"><code>gamma</code></bdi> | <bdi dir="ltr"><code>gamma = 0.55</code></bdi> |
| <bdi dir="ltr"><code>unsharp</code></bdi> | <bdi dir="ltr"><code>sigma = 0.8</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi> |
| <bdi dir="ltr"><code>wiener</code></bdi> | <bdi dir="ltr"><code>blur_type = "motion"</code></bdi>، <bdi dir="ltr"><code>length = 5</code></bdi>، <bdi dir="ltr"><code>angle = 0.0</code></bdi>، <bdi dir="ltr"><code>sigma = 1.5</code></bdi>، <bdi dir="ltr"><code>K = 0.02</code></bdi> |
| <bdi dir="ltr"><code>gaussian</code></bdi> | <bdi dir="ltr"><code>kernel_size = 5</code></bdi>، <bdi dir="ltr"><code>sigma = 1.0</code></bdi> |
| <bdi dir="ltr"><code>median</code></bdi> | <bdi dir="ltr"><code>kernel_size = 5</code></bdi> |
| <bdi dir="ltr"><code>clahe_unsharp</code></bdi> | <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>tile_grid_size = (8, 8)</code></bdi>، <bdi dir="ltr"><code>sigma = 1.0</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi> |
| <bdi dir="ltr"><code>wiener_clahe</code></bdi> | <bdi dir="ltr"><code>blur_type = "motion"</code></bdi>، <bdi dir="ltr"><code>length = 5</code></bdi>، <bdi dir="ltr"><code>angle = 0.0</code></bdi>، <bdi dir="ltr"><code>sigma = 1.5</code></bdi>، <bdi dir="ltr"><code>K = 0.02</code></bdi>، <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>tile_grid_size = (8, 8)</code></bdi> |
| <bdi dir="ltr"><code>median_clahe_unsharp</code></bdi> | <bdi dir="ltr"><code>median_kernel = 3</code></bdi>، <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>tile_grid_size = (8, 8)</code></bdi>، <bdi dir="ltr"><code>sigma = 1.0</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi> |

---

## 4. التقييم الكمي المرجعي على مجموعة الاختبار (<bdi dir="ltr"><code>test_split</code>, <code>n = 600</code></bdi>)

قيّمت الخطوة الثالثة ([<bdi dir="ltr"><code>scripts/03_run_evaluation.py</code></bdi>](../scripts/03_run_evaluation.py)) جميع الطرق الإحدى عشرة لمرة واحدة على <bdi dir="ltr"><code>test_split.csv</code></bdi> (<bdi dir="ltr"><code>n = 600</code></bdi>). وتحقق التطابق التام في اختبارات الهوية لمقاييس <bdi dir="ltr">MSE</bdi> و<bdi dir="ltr">PSNR</bdi> و<bdi dir="ltr">SSIM</bdi> بنافذة غاوسية (<bdi dir="ltr"><code>σ = 1.5</code></bdi>، <bdi dir="ltr"><code>K1 = 0.01</code></bdi>، <bdi dir="ltr"><code>K2 = 0.03</code></bdi>، مع قص حواف <bdi dir="ltr"><code>5</code></bdi> بكسل) محققةً <bdi dir="ltr"><code>MSE = 0.0</code></bdi>، <bdi dir="ltr"><code>PSNR = 100.0</code></bdi>، و<bdi dir="ltr"><code>SSIM = 1.0</code></bdi>.

### جدول 3: الأداء المرجعي العام على الاختبار المعزول (<bdi dir="ltr"><code>overall_metrics.csv</code>, <code>n = 600</code></bdi>)

| الطريقة (<bdi dir="ltr">Method</bdi>) | <bdi dir="ltr">PSNR Mean ± Std (dB)</bdi> | <bdi dir="ltr">SSIM Mean ± Std</bdi> | <bdi dir="ltr">MSE Mean ± Std</bdi> |
| :--- | :---: | :---: | :---: |
| <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> | <bdi dir="ltr"><code>23.0424 ± 6.1221</code></bdi> | <bdi dir="ltr"><code>0.6985 ± 0.1384</code></bdi> | <bdi dir="ltr"><code>595.4352 ± 485.8149</code></bdi> |
| <bdi dir="ltr"><code>Histogram Equalization</code></bdi> | <bdi dir="ltr"><code>11.3577 ± 3.2871</code></bdi> | <bdi dir="ltr"><code>0.4281 ± 0.1130</code></bdi> | <bdi dir="ltr"><code>6240.7449 ± 4552.1157</code></bdi> |
| <bdi dir="ltr"><code>CLAHE</code></bdi> | <bdi dir="ltr"><code>20.4519 ± 3.4480</code></bdi> | <bdi dir="ltr"><code>0.6549 ± 0.1177</code></bdi> | <bdi dir="ltr"><code>749.7789 ± 467.6719</code></bdi> |
| <bdi dir="ltr"><code>Gamma Correction</code></bdi> | <bdi dir="ltr"><code>14.5281 ± 1.0416</code></bdi> | <bdi dir="ltr"><code>0.5884 ± 0.0684</code></bdi> | <bdi dir="ltr"><code>2351.8768 ± 486.1952</code></bdi> |
| <bdi dir="ltr"><code>Unsharp Masking</code></bdi> | <bdi dir="ltr"><code>23.0314 ± 6.1109</code></bdi> | <bdi dir="ltr"><code>0.6962 ± 0.1385</code></bdi> | <bdi dir="ltr"><code>596.1111 ± 486.2972</code></bdi> |
| <bdi dir="ltr"><code>Wiener Filtering</code></bdi> | <bdi dir="ltr"><code>22.8883 ± 5.9896</code></bdi> | <bdi dir="ltr"><code>0.6854 ± 0.1371</code></bdi> | <bdi dir="ltr"><code>605.7650 ± 487.9093</code></bdi> |
| **<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>** | <bdi dir="ltr"><code>23.0644 ± 6.1528</code></bdi> | **<bdi dir="ltr"><code>0.7015 ± 0.1387</code></bdi>** | **<bdi dir="ltr"><code>594.5623 ± 485.0629</code></bdi>** |
| **<bdi dir="ltr"><code>Median Filtering</code></bdi>** | **<bdi dir="ltr"><code>23.0661 ± 6.1613</code></bdi>** | <bdi dir="ltr"><code>0.7013 ± 0.1390</code></bdi> | <bdi dir="ltr"><code>594.9229 ± 485.5786</code></bdi> |
| <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>20.3876 ± 3.4330</code></bdi> | <bdi dir="ltr"><code>0.6417 ± 0.1147</code></bdi> | <bdi dir="ltr"><code>759.5396 ± 471.8241</code></bdi> |
| <bdi dir="ltr"><code>Wiener + CLAHE</code></bdi> | <bdi dir="ltr"><code>20.4059 ± 3.3389</code></bdi> | <bdi dir="ltr"><code>0.6256 ± 0.1085</code></bdi> | <bdi dir="ltr"><code>750.5549 ± 464.6362</code></bdi> |
| <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>20.4470 ± 3.4753</code></bdi> | <bdi dir="ltr"><code>0.6497 ± 0.1166</code></bdi> | <bdi dir="ltr"><code>752.8387 ± 470.6686</code></bdi> |

### جدول 4: متوسط <bdi dir="ltr">PSNR / SSIM / MSE</bdi> حسب فئة الإضاءة (<bdi dir="ltr"><code>metrics_by_condition.csv</code>, <code>n = 200</code></bdi> لكل فئة)

| الطريقة (<bdi dir="ltr">Method</bdi>) | <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr">PSNR / SSIM / MSE</bdi>) | <bdi dir="ltr"><code>normal_light</code></bdi> (<bdi dir="ltr">PSNR / SSIM / MSE</bdi>) | <bdi dir="ltr"><code>bright_glare</code></bdi> (<bdi dir="ltr">PSNR / SSIM / MSE</bdi>) |
| :--- | :---: | :---: | :---: |
| <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> | <bdi dir="ltr"><code>29.9469 / 0.8432 / 127.90</code></bdi> | <bdi dir="ltr"><code>20.5083 / 0.6410 / 683.65</code></bdi> | <bdi dir="ltr"><code>18.6720 / 0.6115 / 974.75</code></bdi> |
| <bdi dir="ltr"><code>Histogram Equalization</code></bdi> | <bdi dir="ltr"><code>7.6748 / 0.3304 / 11623.19</code></bdi> | <bdi dir="ltr"><code>13.4379 / 0.4985 / 3355.76</code></bdi> | <bdi dir="ltr"><code>12.9604 / 0.4554 / 3743.28</code></bdi> |
| <bdi dir="ltr"><code>CLAHE</code></bdi> | <bdi dir="ltr"><code>23.8535 / 0.7675 / 346.90</code></bdi> | <bdi dir="ltr"><code>19.2699 / 0.6074 / 828.83</code></bdi> | <bdi dir="ltr"><code>18.2322 / 0.5898 / 1073.61</code></bdi> |
| <bdi dir="ltr"><code>Gamma Correction</code></bdi> | <bdi dir="ltr"><code>14.2967 / 0.6069 / 2445.78</code></bdi> | <bdi dir="ltr"><code>13.9538 / 0.5753 / 2634.61</code></bdi> | <bdi dir="ltr"><code>15.3338 / 0.5831 / 1975.24</code></bdi> |
| <bdi dir="ltr"><code>Unsharp Masking</code></bdi> | <bdi dir="ltr"><code>29.9235 / 0.8409 / 128.23</code></bdi> | <bdi dir="ltr"><code>20.5018 / 0.6385 / 684.49</code></bdi> | <bdi dir="ltr"><code>18.6688 / 0.6091 / 975.61</code></bdi> |
| <bdi dir="ltr"><code>Wiener Filtering</code></bdi> | <bdi dir="ltr"><code>29.6759 / 0.8290 / 131.28</code></bdi> | <bdi dir="ltr"><code>20.4122 / 0.6281 / 696.02</code></bdi> | <bdi dir="ltr"><code>18.5769 / 0.5992 / 989.99</code></bdi> |
| <bdi dir="ltr"><code>Gaussian Filtering</code></bdi> | <bdi dir="ltr"><code>30.0034 / 0.8467 / 127.22</code></bdi> | **<bdi dir="ltr"><code>20.5174 / 0.6439 / 682.55</code></bdi>** | **<bdi dir="ltr"><code>18.6724 / 0.6140 / 973.92</code></bdi>** |
| <bdi dir="ltr"><code>Median Filtering</code></bdi> | **<bdi dir="ltr"><code>30.0137 / 0.8468 / 127.14</code></bdi>** | <bdi dir="ltr"><code>20.5158 / 0.6436 / 682.83</code></bdi> | <bdi dir="ltr"><code>18.6689 / 0.6136 / 974.80</code></bdi> |
| <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>23.7745 / 0.7500 / 352.49</code></bdi> | <bdi dir="ltr"><code>19.2083 / 0.5951 / 840.24</code></bdi> | <bdi dir="ltr"><code>18.1799 / 0.5801 / 1085.89</code></bdi> |
| <bdi dir="ltr"><code>Wiener + CLAHE</code></bdi> | <bdi dir="ltr"><code>23.7356 / 0.7270 / 346.52</code></bdi> | <bdi dir="ltr"><code>19.3360 / 0.5820 / 818.46</code></bdi> | <bdi dir="ltr"><code>18.1460 / 0.5677 / 1086.68</code></bdi> |
| <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>23.8873 / 0.7607 / 345.61</code></bdi> | <bdi dir="ltr"><code>19.2433 / 0.6024 / 834.02</code></bdi> | <bdi dir="ltr"><code>18.2103 / 0.5859 / 1078.88</code></bdi> |

تتوفر الرسوم البيانية المجمعة في [<bdi dir="ltr"><code>outputs/figures/03_metrics_summary_chart.png</code></bdi>](../outputs/figures/03_metrics_summary_chart.png).

---

## 5. تقييم مقروئية الحروف عبر <bdi dir="ltr"><code>RapidOCR</code></bdi> (<bdi dir="ltr"><code>n = 593 / 600</code></bdi> لوحة صالحة)

لقياس مقروئية الحروف بمعزل عن انحياز خطأ البكسل، شغّل السكربت [<bdi dir="ltr"><code>scripts/04_ocr_evaluation.py</code></bdi>](../scripts/04_ocr_evaluation.py) محرك <bdi dir="ltr"><strong>RapidOCR</strong></bdi> (<bdi dir="ltr"><code>rapidocr-onnxruntime 1.2.3</code></bdi> مع <bdi dir="ltr"><code>use_text_det=False</code></bdi> و<bdi dir="ltr"><code>use_angle_cls=False</code></bdi>) على كامل مجموعة الاختبار. استُخدمت المراجع الحادة ذات الثقة <bdi dir="ltr"><code>&ge; 0.50</code></bdi> كسلاسل مرجعية، مما أعطى **<bdi dir="ltr"><code>593 / 600</code></bdi> لوحة صالحة** (<bdi dir="ltr"><code>199 / 200</code></bdi> <bdi dir="ltr"><code>low_light</code></bdi>، <bdi dir="ltr"><code>200 / 200</code></bdi> <bdi dir="ltr"><code>normal_light</code></bdi>، <bdi dir="ltr"><code>194 / 200</code></bdi> <bdi dir="ltr"><code>bright_glare</code></bdi>). حُفظت الجداول في [<bdi dir="ltr"><code>outputs/tables/ocr_summary.csv</code></bdi>](../outputs/tables/ocr_summary.csv)، [<bdi dir="ltr"><code>outputs/tables/ocr_by_condition.csv</code></bdi>](../outputs/tables/ocr_by_condition.csv)، [<bdi dir="ltr"><code>outputs/tables/ocr_per_image.csv</code></bdi>](../outputs/tables/ocr_per_image.csv)، والمخطط [<bdi dir="ltr"><code>outputs/figures/04_ocr_comparison.png</code></bdi>](../outputs/figures/04_ocr_comparison.png).

### جدول 5: نتائج <bdi dir="ltr">OCR</bdi> الإجمالية على الاختبار المعزول (<bdi dir="ltr"><code>ocr_summary.csv</code>, <code>n = 593</code></bdi>)

| الطريقة (<bdi dir="ltr">Method</bdi>) | القبول (<bdi dir="ltr"><code>&ge; 0.5</code></bdi>) | تطابق تام (<bdi dir="ltr">Exact</bdi>) | <bdi dir="ltr">Char Sim (&ge; 0.5)</bdi> | <bdi dir="ltr">Alnum Exact</bdi> | <bdi dir="ltr">Alnum Sim (&ge; 0.5)</bdi> | ثقة القبول | <bdi dir="ltr">Raw Char Sim</bdi> | <bdi dir="ltr">Raw Alnum Sim</bdi> | <bdi dir="ltr">Raw Conf</bdi> |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> | <bdi dir="ltr"><code>0.1518</code></bdi> | <bdi dir="ltr"><code>0.0084</code></bdi> | <bdi dir="ltr"><code>0.0979</code></bdi> | <bdi dir="ltr"><code>0.0118</code></bdi> | <bdi dir="ltr"><code>0.1010</code></bdi> | <bdi dir="ltr"><code>0.0970</code></bdi> | <bdi dir="ltr"><code>0.1876</code></bdi> | <bdi dir="ltr"><code>0.2022</code></bdi> | <bdi dir="ltr"><code>0.2314</code></bdi> |
| <bdi dir="ltr"><code>Histogram Equalization</code></bdi> | <bdi dir="ltr"><code>0.1535</code></bdi> | <bdi dir="ltr"><code>0.0034</code></bdi> | <bdi dir="ltr"><code>0.0941</code></bdi> | <bdi dir="ltr"><code>0.0101</code></bdi> | <bdi dir="ltr"><code>0.0976</code></bdi> | <bdi dir="ltr"><code>0.0948</code></bdi> | <bdi dir="ltr"><code>0.1863</code></bdi> | <bdi dir="ltr"><code>0.1998</code></bdi> | <bdi dir="ltr"><code>0.2437</code></bdi> |
| **<bdi dir="ltr"><code>CLAHE</code></bdi>** | <bdi dir="ltr"><code>0.1467</code></bdi> | <bdi dir="ltr"><code>0.0067</code></bdi> | <bdi dir="ltr"><code>0.0896</code></bdi> | **<bdi dir="ltr"><code>0.0135</code></bdi>** | <bdi dir="ltr"><code>0.0926</code></bdi> | <bdi dir="ltr"><code>0.0907</code></bdi> | **<bdi dir="ltr"><code>0.1911</code></bdi>** | **<bdi dir="ltr"><code>0.2054</code></bdi>** | **<bdi dir="ltr"><code>0.2503</code></bdi>** |
| <bdi dir="ltr"><code>Gamma Correction</code></bdi> | <bdi dir="ltr"><code>0.1518</code></bdi> | **<bdi dir="ltr"><code>0.0101</code></bdi>** | <bdi dir="ltr"><code>0.0968</code></bdi> | **<bdi dir="ltr"><code>0.0135</code></bdi>** | <bdi dir="ltr"><code>0.1003</code></bdi> | <bdi dir="ltr"><code>0.0961</code></bdi> | <bdi dir="ltr"><code>0.1728</code></bdi> | <bdi dir="ltr"><code>0.1858</code></bdi> | <bdi dir="ltr"><code>0.2163</code></bdi> |
| <bdi dir="ltr"><code>Unsharp Masking</code></bdi> | <bdi dir="ltr"><code>0.1501</code></bdi> | **<bdi dir="ltr"><code>0.0101</code></bdi>** | <bdi dir="ltr"><code>0.0972</code></bdi> | **<bdi dir="ltr"><code>0.0135</code></bdi>** | <bdi dir="ltr"><code>0.1004</code></bdi> | <bdi dir="ltr"><code>0.0957</code></bdi> | <bdi dir="ltr"><code>0.1845</code></bdi> | <bdi dir="ltr"><code>0.1981</code></bdi> | <bdi dir="ltr"><code>0.2307</code></bdi> |
| <bdi dir="ltr"><code>Wiener Filtering</code></bdi> | <bdi dir="ltr"><code>0.1467</code></bdi> | **<bdi dir="ltr"><code>0.0101</code></bdi>** | <bdi dir="ltr"><code>0.0954</code></bdi> | <bdi dir="ltr"><code>0.0118</code></bdi> | <bdi dir="ltr"><code>0.0969</code></bdi> | <bdi dir="ltr"><code>0.0926</code></bdi> | <bdi dir="ltr"><code>0.1708</code></bdi> | <bdi dir="ltr"><code>0.1811</code></bdi> | <bdi dir="ltr"><code>0.2118</code></bdi> |
| **<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>** | **<bdi dir="ltr"><code>0.1568</code></bdi>** | **<bdi dir="ltr"><code>0.0101</code></bdi>** | **<bdi dir="ltr"><code>0.0989</code></bdi>** | **<bdi dir="ltr"><code>0.0135</code></bdi>** | **<bdi dir="ltr"><code>0.1015</code></bdi>** | **<bdi dir="ltr"><code>0.1003</code></bdi>** | <bdi dir="ltr"><code>0.1847</code></bdi> | <bdi dir="ltr"><code>0.1975</code></bdi> | <bdi dir="ltr"><code>0.2337</code></bdi> |
| <bdi dir="ltr"><code>Median Filtering</code></bdi> | <bdi dir="ltr"><code>0.1535</code></bdi> | <bdi dir="ltr"><code>0.0067</code></bdi> | <bdi dir="ltr"><code>0.0971</code></bdi> | <bdi dir="ltr"><code>0.0101</code></bdi> | <bdi dir="ltr"><code>0.1000</code></bdi> | <bdi dir="ltr"><code>0.0980</code></bdi> | <bdi dir="ltr"><code>0.1902</code></bdi> | <bdi dir="ltr"><code>0.2038</code></bdi> | <bdi dir="ltr"><code>0.2351</code></bdi> |
| <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>0.1383</code></bdi> | <bdi dir="ltr"><code>0.0051</code></bdi> | <bdi dir="ltr"><code>0.0848</code></bdi> | <bdi dir="ltr"><code>0.0101</code></bdi> | <bdi dir="ltr"><code>0.0877</code></bdi> | <bdi dir="ltr"><code>0.0861</code></bdi> | <bdi dir="ltr"><code>0.1873</code></bdi> | <bdi dir="ltr"><code>0.2003</code></bdi> | <bdi dir="ltr"><code>0.2480</code></bdi> |
| <bdi dir="ltr"><code>Wiener + CLAHE</code></bdi> | <bdi dir="ltr"><code>0.1349</code></bdi> | <bdi dir="ltr"><code>0.0067</code></bdi> | <bdi dir="ltr"><code>0.0860</code></bdi> | <bdi dir="ltr"><code>0.0084</code></bdi> | <bdi dir="ltr"><code>0.0887</code></bdi> | <bdi dir="ltr"><code>0.0827</code></bdi> | <bdi dir="ltr"><code>0.1725</code></bdi> | <bdi dir="ltr"><code>0.1849</code></bdi> | <bdi dir="ltr"><code>0.2295</code></bdi> |
| <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>0.1484</code></bdi> | <bdi dir="ltr"><code>0.0051</code></bdi> | <bdi dir="ltr"><code>0.0905</code></bdi> | <bdi dir="ltr"><code>0.0101</code></bdi> | <bdi dir="ltr"><code>0.0939</code></bdi> | <bdi dir="ltr"><code>0.0918</code></bdi> | <bdi dir="ltr"><code>0.1857</code></bdi> | <bdi dir="ltr"><code>0.1995</code></bdi> | <bdi dir="ltr"><code>0.2445</code></bdi> |

### جدول 6: مقاييس <bdi dir="ltr">OCR</bdi> المصنفة حسب الإضاءة (<bdi dir="ltr"><code>ocr_by_condition.csv</code></bdi>)

| الطريقة (<bdi dir="ltr">Method</bdi>) | <bdi dir="ltr"><code>low_light</code> (<code>n=199</code>)</bdi> (<bdi dir="ltr">Det / CharSim / RawSim</bdi>) | <bdi dir="ltr"><code>normal_light</code> (<code>n=200</code>)</bdi> (<bdi dir="ltr">Det / CharSim / RawSim</bdi>) | <bdi dir="ltr"><code>bright_glare</code> (<code>n=194</code>)</bdi> (<bdi dir="ltr">Det / CharSim / RawSim</bdi>) |
| :--- | :---: | :---: | :---: |
| <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> | <bdi dir="ltr"><code>0.1357 / 0.0926 / 0.1819</code></bdi> | <bdi dir="ltr"><code>0.1550 / 0.1074 / 0.2006</code></bdi> | **<bdi dir="ltr"><code>0.1649 / 0.0936</code></bdi>** / <bdi dir="ltr"><code>0.1801</code></bdi> |
| <bdi dir="ltr"><code>Histogram Equalization</code></bdi> | <bdi dir="ltr"><code>0.1457 / 0.0897 / 0.1915</code></bdi> | <bdi dir="ltr"><code>0.1700 / 0.1105</code></bdi> / **<bdi dir="ltr"><code>0.2051</code></bdi>** | <bdi dir="ltr"><code>0.1443 / 0.0817 / 0.1615</code></bdi> |
| <bdi dir="ltr"><code>CLAHE</code></bdi> | <bdi dir="ltr"><code>0.1407 / 0.0905</code></bdi> / **<bdi dir="ltr"><code>0.1956</code></bdi>** | <bdi dir="ltr"><code>0.1500 / 0.0962 / 0.1998</code></bdi> | <bdi dir="ltr"><code>0.1495 / 0.0820 / 0.1775</code></bdi> |
| <bdi dir="ltr"><code>Gamma Correction</code></bdi> | <bdi dir="ltr"><code>0.1407 / 0.0933 / 0.1652</code></bdi> | <bdi dir="ltr"><code>0.1600 / 0.1099 / 0.1855</code></bdi> | <bdi dir="ltr"><code>0.1546 / 0.0870 / 0.1674</code></bdi> |
| <bdi dir="ltr"><code>Unsharp Masking</code></bdi> | <bdi dir="ltr"><code>0.1307 / 0.0912 / 0.1768</code></bdi> | <bdi dir="ltr"><code>0.1600 / 0.1089 / 0.1978</code></bdi> | <bdi dir="ltr"><code>0.1598 / 0.0913 / 0.1786</code></bdi> |
| <bdi dir="ltr"><code>Wiener Filtering</code></bdi> | <bdi dir="ltr"><code>0.1407 / 0.0908 / 0.1662</code></bdi> | <bdi dir="ltr"><code>0.1500 / 0.1045 / 0.1836</code></bdi> | <bdi dir="ltr"><code>0.1495 / 0.0907 / 0.1624</code></bdi> |
| <bdi dir="ltr"><code>Gaussian Filtering</code></bdi> | <bdi dir="ltr"><code>0.1357 / 0.0912 / 0.1797</code></bdi> | **<bdi dir="ltr"><code>0.1750 / 0.1158</code></bdi>** / <bdi dir="ltr"><code>0.1949</code></bdi> | <bdi dir="ltr"><code>0.1598 / 0.0894 / 0.1793</code></bdi> |
| <bdi dir="ltr"><code>Median Filtering</code></bdi> | <bdi dir="ltr"><code>0.1307 / 0.0905 / 0.1889</code></bdi> | <bdi dir="ltr"><code>0.1700 / 0.1124 / 0.2005</code></bdi> | <bdi dir="ltr"><code>0.1598 / 0.0880</code></bdi> / **<bdi dir="ltr"><code>0.1810</code></bdi>** |
| <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>0.1407 / 0.0897 / 0.1952</code></bdi> | <bdi dir="ltr"><code>0.1500 / 0.0941 / 0.1955</code></bdi> | <bdi dir="ltr"><code>0.1237 / 0.0701 / 0.1708</code></bdi> |
| <bdi dir="ltr"><code>Wiener + CLAHE</code></bdi> | <bdi dir="ltr"><code>0.1307 / 0.0869 / 0.1709</code></bdi> | <bdi dir="ltr"><code>0.1450 / 0.0964 / 0.1803</code></bdi> | <bdi dir="ltr"><code>0.1289 / 0.0746 / 0.1662</code></bdi> |
| **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>** | **<bdi dir="ltr"><code>0.1608 / 0.0991</code></bdi>** / <bdi dir="ltr"><code>0.1946</code></bdi> | <bdi dir="ltr"><code>0.1450 / 0.0934 / 0.1919</code></bdi> | <bdi dir="ltr"><code>0.1392 / 0.0788 / 0.1702</code></bdi> |

---

## 6. الفحص البصري لـ <bdi dir="ltr"><code>12</code></bdi> لوحة اختبار طبقية (<bdi dir="ltr">Qualitative Visual Inspection</bdi>)

حُفظت ألواح المقارنة البصرية لاثنتي عشرة لوحة اختبار (<bdi dir="ltr"><code>4</code></bdi> لكل فئة إضاءة) في:
- [<bdi dir="ltr"><code>03_visual_comparison_classical_part1.png</code></bdi>](../outputs/figures/03_visual_comparison_classical_part1.png) (اللوحات 1–6: <bdi dir="ltr"><code>grab2319.jpg</code></bdi>، <bdi dir="ltr"><code>grab9467.jpg</code></bdi>، <bdi dir="ltr"><code>grab5646.jpg</code></bdi>، <bdi dir="ltr"><code>grab3277.jpg</code></bdi>، <bdi dir="ltr"><code>grab3334.jpg</code></bdi>، <bdi dir="ltr"><code>grab938.jpg</code></bdi>)
- [<bdi dir="ltr"><code>03_visual_comparison_classical_part2.png</code></bdi>](../outputs/figures/03_visual_comparison_classical_part2.png) (اللوحات 7–12: <bdi dir="ltr"><code>grab8903.jpg</code></bdi>، <bdi dir="ltr"><code>grab10050.jpg</code></bdi>، <bdi dir="ltr"><code>grab2669.jpg</code></bdi>، <bdi dir="ltr"><code>grab635.jpg</code></bdi>، <bdi dir="ltr"><code>grab251.jpg</code></bdi>، <bdi dir="ltr"><code>grab4362.jpg</code></bdi>)
- [<bdi dir="ltr"><code>03_visual_comparison_hybrid_part1.png</code></bdi>](../outputs/figures/03_visual_comparison_hybrid_part1.png) و[<bdi dir="ltr"><code>03_visual_comparison_hybrid_part2.png</code></bdi>](../outputs/figures/03_visual_comparison_hybrid_part2.png)

أبرز الملاحظات التشخيصية للوحات:
1. **استعادة الوضوح في الإضاءة المنخفضة (<bdi dir="ltr"><code>grab2319.jpg</code></bdi>، <bdi dir="ltr"><code>grab5646.jpg</code></bdi>، <bdi dir="ltr"><code>grab3277.jpg</code></bdi>):** تسجل <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> قيماً ظاهرية مرتفعة (<bdi dir="ltr"><code>22.65 dB / 0.676</code></bdi>، <bdi dir="ltr"><code>32.70 dB / 0.928</code></bdi>، <bdi dir="ltr"><code>35.09 dB / 0.947</code></bdi>) ضد مراجع معتمة بينما تظل النصوص باهتة. يرفع <bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>19.24</code></bdi>، <bdi dir="ltr"><code>24.54</code></bdi>، <bdi dir="ltr"><code>26.87 dB</code></bdi>) و<bdi dir="ltr"><code>Gamma (0.55)</code></bdi> (<bdi dir="ltr"><code>13.70</code></bdi>، <bdi dir="ltr"><code>14.53</code></bdi>، <bdi dir="ltr"><code>15.07 dB</code></bdi>) ملامح الحروف بوضوح، وترتفع قراءة <bdi dir="ltr"><code>grab5646.jpg</code></bdi> في الـ <bdi dir="ltr">OCR</bdi> الخام من <bdi dir="ltr"><code>0.00</code></bdi> إلى <bdi dir="ltr"><code>0.17</code></bdi> مع <bdi dir="ltr"><code>CLAHE</code></bdi>.
2. **فشل التمديد العام (<bdi dir="ltr"><code>Histogram Equalization</code></bdi> — <bdi dir="ltr"><code>grab10050.jpg</code></bdi>، <bdi dir="ltr"><code>grab635.jpg</code></bdi>):** يهبط ضغط <bdi dir="ltr">CDF</bdi> بالـ <bdi dir="ltr">PSNR</bdi> إلى <bdi dir="ltr"><code>10.41 dB</code></bdi> و<bdi dir="ltr"><code>13.93 dB</code></bdi> مولّداً بقع تشبع بيضاء وكتلاً داكنة تطمس الحروف.
3. **آثار رنين <bdi dir="ltr">Wiener</bdi> (<bdi dir="ltr"><code>grab8903.jpg</code></bdi>، <bdi dir="ltr"><code>grab2669.jpg</code></bdi>):** تظهر تموجات أفقية ناتجة عن <bdi dir="ltr">PSF</bdi> الخطي الثابت (<bdi dir="ltr"><code>length = 5, angle = 0°</code></bdi>) تهبط بأداء <bdi dir="ltr"><code>Wiener</code></bdi> دون الـ <bdi dir="ltr">Baseline</bdi> في <bdi dir="ltr"><code>grab8903.jpg</code></bdi> (<bdi dir="ltr"><code>21.31</code></bdi> مقابل <bdi dir="ltr"><code>21.44 dB</code></bdi>) وتخفض الـ <bdi dir="ltr">OCR</bdi> الخام (<bdi dir="ltr"><code>0.1708</code></bdi>).
4. **التآزر الهجين للتنقية والتباين (<bdi dir="ltr"><code>grab938.jpg</code></bdi>، <bdi dir="ltr"><code>grab4362.jpg</code></bdi>):** يحتفظ <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> بحواف أنظف وضوضاء خلفية أقل من <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>؛ وفي <bdi dir="ltr"><code>grab4362.jpg</code></bdi> يرفع التشابه الأبجدي والرقمي الخام من <bdi dir="ltr"><code>0.86</code></bdi> (<bdi dir="ltr"><code>Baseline</code></bdi>) إلى **<bdi dir="ltr"><code>1.00</code></bdi>**، كما يرفع لوحتي <bdi dir="ltr"><code>grab2669.jpg</code></bdi> و<bdi dir="ltr"><code>grab635.jpg</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى <bdi dir="ltr"><code>0.29</code></bdi> و<bdi dir="ltr"><code>0.33</code></bdi>.

---

## 7. الخلاصة والتوصيات (<bdi dir="ltr">Conclusions &amp; Recommendations</bdi>)

1. **لا يوجد مرشح واحد يهيمن على كل الظروف:** يتفوق التنعيم الطفيف (<bdi dir="ltr"><code>Gaussian</code></bdi> / <bdi dir="ltr"><code>Median</code></bdi>) في الدقة البكسلية العامة (<bdi dir="ltr"><code>23.06 dB</code></bdi>، <bdi dir="ltr"><code>0.701</code></bdi> <bdi dir="ltr">SSIM</bdi>) وفي قبول الـ <bdi dir="ltr">OCR</bdi> في الإضاءة المعتدلة (<bdi dir="ltr"><code>17.50%</code></bdi>)، بينما يظل التباين التكيفي (<bdi dir="ltr"><code>CLAHE</code></bdi> و<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>) أساسياً في الإضاءة المنخفضة (<bdi dir="ltr"><code>16.08%</code></bdi> قبول <bdi dir="ltr">OCR</bdi> و<bdi dir="ltr"><code>2.01%</code></bdi> <bdi dir="ltr"><code>alnum_exact_match</code></bdi>).
2. **التوجيه الموصى به حسب ظروف الإضاءة (<bdi dir="ltr"><code>Condition-Aware Routing</code></bdi>):** استخدام بوابة متوسطة الشدة قبل التحسين: توجيه مدخلات <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>&mu; &lt; 65</code></bdi>) إلى **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>** (<bdi dir="ltr"><code>median_kernel = 3</code></bdi>، <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>sigma = 1.0</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi>)، وتوجيه لوحات الإضاءة المعتدلة والوهج (<bdi dir="ltr"><code>&mu; &ge; 65</code></bdi>) إلى **<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>** المحافظ (<bdi dir="ltr"><code>5 × 5</code></bdi>، <bdi dir="ltr"><code>σ = 1.0</code></bdi>) أو **<bdi dir="ltr"><code>CLAHE</code></bdi>** الخفيف (<bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>) مع تجنب <bdi dir="ltr"><code>Histogram Equalization</code></bdi> العام ومرشح <bdi dir="ltr"><code>Wiener</code></bdi> الثابت.
3. **اكتمال المخرجات القابلة للتكرار:** جميع الأكواد المعيارية ([<bdi dir="ltr"><code>src/</code></bdi>](../src/)، [<bdi dir="ltr"><code>scripts/</code></bdi>](../scripts/))، والإعدادات المثبتة ([<bdi dir="ltr"><code>config.py</code></bdi>](../config.py))، والنوتبوك المنفّذ ([<bdi dir="ltr"><code>notebooks/LPBlur_Enhancement_Project.ipynb</code></bdi>](../notebooks/LPBlur_Enhancement_Project.ipynb))، والجداول ([<bdi dir="ltr"><code>outputs/tables/</code></bdi>](../outputs/tables/))، والرسوم البيانية ([<bdi dir="ltr"><code>outputs/figures/</code></bdi>](../outputs/figures/))، والتقارير ([<bdi dir="ltr"><code>docs/</code></bdi>](../docs/)) محقّقة ومتكاملة.

---

*كود وتوثيق هذا المشروع مرخّصان بموجب رخصة <bdi dir="ltr">MIT</bdi> ([<bdi dir="ltr"><code>LICENSE</code></bdi>](../LICENSE)) — حقوق النشر &copy; <bdi dir="ltr">2026</bdi> لفريق مشروع <bdi dir="ltr">LPBlur</bdi> (<bdi dir="ltr">BFCAI</bdi>) تحت إشراف د. وفاء شلش (<bdi dir="ltr">Dr. Wafaa Shalash</bdi>) وم. يحيى حمزة (<bdi dir="ltr">Eng. Yahya Hamza</bdi>)؛ ولا تغطي الرخصة ملكية صور داتاسيت <bdi dir="ltr"><code>LPBlur Dataset</code></bdi> التابعة لمؤلفيها الأصليين.*

</div>
