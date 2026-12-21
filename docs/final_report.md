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

## 1. المقدمة وصياغة المشكلة والقيود الهندسية (<bdi dir="ltr">Introduction, Problem Definition &amp; Constraints</bdi>)

### 1.1 المقدمة (<bdi dir="ltr">Introduction</bdi>)

تُعدّ أنظمة التعرف الآلي على لوحات السيارات (<bdi dir="ltr">ALPR</bdi>) ركيزةً أساسية في تطبيقات المرور الذكية، وإدارة المواقف، والأمن الحضري، وتحصيل الرسوم الإلكترونية. غير أن الصور الملتقطة في البيئات الميدانية الفعلية نادراً ما تكون مثالية؛ فهي تعاني من تشوش الحركة (<bdi dir="ltr">Motion Blur</bdi>) الناتج عن سرعة المركبة وزمن التعريض، ومن انخفاض الإضاءة الليلية، والوهج غير المتجانس، وضوضاء المستشعر والضغط (<bdi dir="ltr">JPEG Artifacts</bdi>). يدرس هذا المشروع بصورة منهجية قدرة خوارزميات معالجة الصور الكلاسيكية (في مجالات الشدة والمكان والتردد) والمسارات الهجينة متعددة المراحل على استعادة بنية الحروف ومقروئيتها على داتاسيت <bdi dir="ltr"><strong>LPBlur</strong></bdi> الواقعية دون الاعتماد على نماذج تعلّم عميق ثقيلة.

### 1.2 صياغة المشكلة والقيود الهندسية (<bdi dir="ltr">Problem Definition &amp; Project Constraints</bdi>)

تهدف المسألة إلى إيجاد تحويل رمادي قابل للتكرار <bdi dir="ltr"><code>T(·)</code></bdi> يعظّم وضوح الحروف وتباينها أمام الخلفية مع تقليص الضوضاء والتموّجات المصطنعة، وذلك وفق خمسة ضوابط هندسية صارمة:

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

2. **تعديل الهيستوجرام التكيفي محدود التباين (<bdi dir="ltr"><code>CLAHE</code></bdi>):** تعديل محلي على شبكة مربعات (<bdi dir="ltr"><code>tile_grid_size = (8, 8)</code></bdi>) مع قص ذروات التكرارات عند <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi> وإعادة توزيع الفائض بالتساوي قبل حساب <bdi dir="ltr">CDF</bdi> المحلي والاستيفاء الثنائي بين المربعات (<bdi dir="ltr">Section 3, Slide 37</bdi>):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$h'_t(k) = \min\!\left(h_t(k),\,\beta\right) + \frac{1}{L}\sum_{j=0}^{L-1}\max\!\left(0,\,h_t(j) - \beta\right), \qquad s_{t,k} = \operatorname{round}\!\left(255 \sum_{j=0}^{k} \frac{h'_t(j)}{N_t}\right)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

   حيث <bdi dir="ltr"><code>h_t(k)</code></bdi> تكرار المستوى <bdi dir="ltr"><code>k</code></bdi> داخل المربع <bdi dir="ltr"><code>t</code></bdi> البالغ عدده <bdi dir="ltr"><code>N_t</code></bdi> بكسل، و<bdi dir="ltr"><code>β</code></bdi> عتبة القص المقابلة لـ <bdi dir="ltr"><code>clip_limit</code></bdi>، و<bdi dir="ltr"><code>L = 256</code></bdi>؛ وتُدمج المخرجات بالاستيفاء الثنائي الخطي (<bdi dir="ltr">Bilinear Interpolation</bdi>) لتجنب حدود المربعات المرئية.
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

6. **التنعيم المكاني (<bdi dir="ltr"><code>Gaussian Filtering</code></bdi> و<bdi dir="ltr"><code>Median Filtering</code></bdi>):** (<bdi dir="ltr">Section 4 &amp; 6; Book §3.2.2, §5.6.1</bdi>)
   - **مرشح غاوس (<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>):** التفاف خطي بنواة متناظرة مطبَّعة وحشو حدود متكرر (<bdi dir="ltr"><code>BORDER_REPLICATE</code></bdi>):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$G(x,y) = \frac{1}{2\pi\sigma^2}\exp\!\left(-\frac{x^2 + y^2}{2\sigma^2}\right), \qquad \hat{f}(x,y) = \sum_{u=-a}^{a}\sum_{v=-a}^{a}\tilde{G}(u,v)\,f(x-u,\,y-v)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

   حيث <bdi dir="ltr"><code>G̃(u,v)</code></bdi> النواة المطبّعة مجموعها <bdi dir="ltr"><code>1</code></bdi>، و<bdi dir="ltr"><code>a = (k - 1)/2</code></bdi> (مع <bdi dir="ltr"><code>k = 5, σ = 1.0</code></bdi>).
   - **المرشح الوسطي (<bdi dir="ltr"><code>Median Filtering</code></bdi>):** مرشح رتبي لاخطي (<bdi dir="ltr"><code>cv2.medianBlur</code></bdi>) يستبدل كل بكسل بوسيط النافذة <bdi dir="ltr"><code>S_{xy}</code></bdi> لإخماد الضوضاء النبضية وتكسّر الضغط مع الحفاظ على الحواف (<bdi dir="ltr"><code>k = 5</code></bdi> منفرداً و<bdi dir="ltr"><code>k = 3</code></bdi> في المسار الهجين):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$\hat{f}(x,y) = \operatorname{median}_{(s,t)\in S_{xy}}\left\{f(s,t)\right\}$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">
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

قيّمت الخطوة الثالثة ([<bdi dir="ltr"><code>scripts/03_run_evaluation.py</code></bdi>](../scripts/03_run_evaluation.py)) جميع الطرق الإحدى عشرة لمرة واحدة على <bdi dir="ltr"><code>test_split.csv</code></bdi> (<bdi dir="ltr"><code>n = 600</code></bdi>). وتحقق التطابق التام في اختبارات الهوية لمقاييس <bdi dir="ltr">MSE</bdi> و<bdi dir="ltr">PSNR</bdi> و<bdi dir="ltr">SSIM</bdi> في [<bdi dir="ltr"><code>src/metrics.py</code></bdi>](../src/metrics.py) محققةً <bdi dir="ltr"><code>MSE = 0.0</code></bdi>، <bdi dir="ltr"><code>PSNR = 100.0</code></bdi>، و<bdi dir="ltr"><code>SSIM = 1.0</code></bdi> وفق الصياغات الرياضية المعتمدة (<bdi dir="ltr"><code>L_max = 255</code></bdi>، و<bdi dir="ltr"><code>C1 = (0.01×255)²</code></bdi>، و<bdi dir="ltr"><code>C2 = (0.03×255)²</code></bdi>، ونافذة غاوسية <bdi dir="ltr"><code>σ = 1.5</code></bdi> مع قص حدود <bdi dir="ltr"><code>pad = 5</code></bdi> بكسل):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$\text{MSE} = \frac{1}{MN}\sum_{x=0}^{M-1}\sum_{y=0}^{N-1}\left[f(x,y) - \hat{f}(x,y)\right]^2, \qquad \text{PSNR} = 10\log_{10}\!\left(\frac{L_{\max}^2}{\text{MSE}}\right)$$

$$\text{SSIM}(f,\hat{f}) = \frac{(2\mu_f\mu_{\hat{f}} + C_1)(2\sigma_{f\hat{f}} + C_2)}{(\mu_f^2 + \mu_{\hat{f}}^2 + C_1)(\sigma_f^2 + \sigma_{\hat{f}}^2 + C_2)}$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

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

### 5.1 معدل الخطأ ومعدل التعرف على الحروف (<bdi dir="ltr">CER &amp; CRR Analysis — Bonus Evaluation</bdi>)

تم حساب معدل خطأ الحروف (<bdi dir="ltr"><strong>CER</strong></bdi>) ومعدل التعرف على الحروف (<bdi dir="ltr"><strong>CRR</strong></bdi>) باستخدام نفس دالة التطبيع في [<bdi dir="ltr"><code>scripts/04_ocr_evaluation.py</code></bdi>](../scripts/04_ocr_evaluation.py) (<bdi dir="ltr"><code>re.sub(r"[\s·•.\-:：]+", "", text).upper()</code></bdi>، وتحقق تطابق صفري مع <bdi dir="ltr"><code>char_sim</code></bdi> بفرق أقصى <bdi dir="ltr"><code>0.00e+00</code></bdi>) عبر السكربت التحليلي المستقل [<bdi dir="ltr"><code>scripts/05_rubric_cer_crr_correlation.py</code></bdi>](../scripts/05_rubric_cer_crr_correlation.py)، وحُفظت النتائج الكاملة (<bdi dir="ltr"><code>44</code></bdi> صفاً عبر كل الفئات مع المتوسطات الدقيقة والكلية) في [<bdi dir="ltr"><code>outputs/tables/ocr_cer_crr_supplementary.csv</code></bdi>](../outputs/tables/ocr_cer_crr_supplementary.csv):

</div>

<div dir="ltr" style="text-align: center; margin: 10px 0;">

$$\text{CER}(p, r) = \frac{d_{\text{Lev}}\!\left(\text{norm}(p),\,\text{norm}(r)\right)}{|\text{norm}(r)|}, \qquad \text{CRR}(p, r) = \max\!\left(0,\; 1 - \text{CER}(p, r)\right)$$

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

*(العلاقة بمقياس <bdi dir="ltr"><code>char_sim</code></bdi> المحفوظ: يُطبّع <bdi dir="ltr"><code>char_sim</code></bdi> مسافة ليفنشتاين على <bdi dir="ltr"><code>max(|p|, |r|)</code></bdi>، بينما يقسم <bdi dir="ltr"><code>CER</code></bdi> القياسي على طول المرجع <bdi dir="ltr"><code>|r|</code></bdi> فقط.)*

### جدول 7: مقارنة <bdi dir="ltr">CER</bdi> و<bdi dir="ltr">CRR</bdi> الإجمالية وفي <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>ocr_cer_crr_supplementary.csv</code></bdi>)

| الطريقة (<bdi dir="ltr">Method</bdi>) | عام: <bdi dir="ltr"><code>CER_acc / CRR_acc</code></bdi> (<bdi dir="ltr"><code>n=593</code></bdi>) | عام: <bdi dir="ltr"><code>CER_raw / CRR_raw</code></bdi> | عام: <bdi dir="ltr"><code>CRR_raw_alnum</code></bdi> | <bdi dir="ltr"><code>low_light</code></bdi>: <bdi dir="ltr"><code>CER_acc / CRR_acc</code></bdi> (<bdi dir="ltr"><code>n=199</code></bdi>) | <bdi dir="ltr"><code>low_light</code></bdi>: <bdi dir="ltr"><code>CER_raw / CRR_raw</code></bdi> |
| :--- | :---: | :---: | :---: | :---: | :---: |
| <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> | <bdi dir="ltr"><code>0.9021 / 0.0979</code></bdi> | <bdi dir="ltr"><code>0.8124 / 0.1876</code></bdi> | <bdi dir="ltr"><code>0.2005</code></bdi> | <bdi dir="ltr"><code>0.9074 / 0.0926</code></bdi> | <bdi dir="ltr"><code>0.8181 / 0.1819</code></bdi> |
| <bdi dir="ltr"><code>Histogram Equalization</code></bdi> | <bdi dir="ltr"><code>0.9059 / 0.0941</code></bdi> | <bdi dir="ltr"><code>0.8137 / 0.1863</code></bdi> | <bdi dir="ltr"><code>0.1983</code></bdi> | <bdi dir="ltr"><code>0.9103 / 0.0897</code></bdi> | <bdi dir="ltr"><code>0.8085 / 0.1915</code></bdi> |
| **<bdi dir="ltr"><code>CLAHE</code></bdi>** | <bdi dir="ltr"><code>0.9104 / 0.0896</code></bdi> | **<bdi dir="ltr"><code>0.8089 / 0.1911</code></bdi>** | **<bdi dir="ltr"><code>0.2040</code></bdi>** | <bdi dir="ltr"><code>0.9095 / 0.0905</code></bdi> | **<bdi dir="ltr"><code>0.8044 / 0.1956</code></bdi>** |
| <bdi dir="ltr"><code>Gamma Correction</code></bdi> | <bdi dir="ltr"><code>0.9032 / 0.0968</code></bdi> | <bdi dir="ltr"><code>0.8272 / 0.1728</code></bdi> | <bdi dir="ltr"><code>0.1844</code></bdi> | <bdi dir="ltr"><code>0.9067 / 0.0933</code></bdi> | <bdi dir="ltr"><code>0.8348 / 0.1652</code></bdi> |
| <bdi dir="ltr"><code>Unsharp Masking</code></bdi> | <bdi dir="ltr"><code>0.9028 / 0.0972</code></bdi> | <bdi dir="ltr"><code>0.8155 / 0.1845</code></bdi> | <bdi dir="ltr"><code>0.1960</code></bdi> | <bdi dir="ltr"><code>0.9088 / 0.0912</code></bdi> | <bdi dir="ltr"><code>0.8232 / 0.1768</code></bdi> |
| <bdi dir="ltr"><code>Wiener Filtering</code></bdi> | <bdi dir="ltr"><code>0.9047 / 0.0953</code></bdi> | <bdi dir="ltr"><code>0.8293 / 0.1707</code></bdi> | <bdi dir="ltr"><code>0.1794</code></bdi> | <bdi dir="ltr"><code>0.9095 / 0.0905</code></bdi> | <bdi dir="ltr"><code>0.8342 / 0.1658</code></bdi> |
| **<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>** | **<bdi dir="ltr"><code>0.9011 / 0.0989</code></bdi>** | <bdi dir="ltr"><code>0.8153 / 0.1847</code></bdi> | <bdi dir="ltr"><code>0.1953</code></bdi> | <bdi dir="ltr"><code>0.9088 / 0.0912</code></bdi> | <bdi dir="ltr"><code>0.8203 / 0.1797</code></bdi> |
| <bdi dir="ltr"><code>Median Filtering</code></bdi> | <bdi dir="ltr"><code>0.9029 / 0.0971</code></bdi> | <bdi dir="ltr"><code>0.8098 / 0.1902</code></bdi> | <bdi dir="ltr"><code>0.2020</code></bdi> | <bdi dir="ltr"><code>0.9095 / 0.0905</code></bdi> | <bdi dir="ltr"><code>0.8111 / 0.1889</code></bdi> |
| <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> | <bdi dir="ltr"><code>0.9152 / 0.0848</code></bdi> | <bdi dir="ltr"><code>0.8127 / 0.1873</code></bdi> | <bdi dir="ltr"><code>0.1990</code></bdi> | <bdi dir="ltr"><code>0.9103 / 0.0897</code></bdi> | <bdi dir="ltr"><code>0.8048 / 0.1952</code></bdi> |
| <bdi dir="ltr"><code>Wiener + CLAHE</code></bdi> | <bdi dir="ltr"><code>0.9140 / 0.0860</code></bdi> | <bdi dir="ltr"><code>0.8275 / 0.1725</code></bdi> | <bdi dir="ltr"><code>0.1837</code></bdi> | <bdi dir="ltr"><code>0.9131 / 0.0869</code></bdi> | <bdi dir="ltr"><code>0.8291 / 0.1709</code></bdi> |
| **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>** | <bdi dir="ltr"><code>0.9095 / 0.0905</code></bdi> | <bdi dir="ltr"><code>0.8143 / 0.1857</code></bdi> | <bdi dir="ltr"><code>0.1983</code></bdi> | **<bdi dir="ltr"><code>0.9009 / 0.0991</code></bdi>** | <bdi dir="ltr"><code>0.8054 / 0.1946</code></bdi> |

---

## 6. الفحص البصري لـ <bdi dir="ltr"><code>12</code></bdi> لوحة اختبار طبقية (<bdi dir="ltr">Qualitative Visual Inspection</bdi>)

حُفظت ألواح المقارنة البصرية لاثنتي عشرة لوحة اختبار (<bdi dir="ltr"><code>4</code></bdi> لكل فئة إضاءة) في:
- [<bdi dir="ltr"><code>03_visual_comparison_classical_part1.png</code></bdi>](../outputs/figures/03_visual_comparison_classical_part1.png) (اللوحات 1–6: <bdi dir="ltr"><code>grab2319.jpg</code></bdi>، <bdi dir="ltr"><code>grab9467.jpg</code></bdi>، <bdi dir="ltr"><code>grab5646.jpg</code></bdi>، <bdi dir="ltr"><code>grab3277.jpg</code></bdi>، <bdi dir="ltr"><code>grab334.jpg</code></bdi>، <bdi dir="ltr"><code>grab938.jpg</code></bdi>)
- [<bdi dir="ltr"><code>03_visual_comparison_classical_part2.png</code></bdi>](../outputs/figures/03_visual_comparison_classical_part2.png) (اللوحات 7–12: <bdi dir="ltr"><code>grab8903.jpg</code></bdi>، <bdi dir="ltr"><code>grab10050.jpg</code></bdi>، <bdi dir="ltr"><code>grab2669.jpg</code></bdi>، <bdi dir="ltr"><code>grab635.jpg</code></bdi>، <bdi dir="ltr"><code>grab251.jpg</code></bdi>، <bdi dir="ltr"><code>grab4362.jpg</code></bdi>)
- [<bdi dir="ltr"><code>03_visual_comparison_hybrid_part1.png</code></bdi>](../outputs/figures/03_visual_comparison_hybrid_part1.png) و[<bdi dir="ltr"><code>03_visual_comparison_hybrid_part2.png</code></bdi>](../outputs/figures/03_visual_comparison_hybrid_part2.png)

### جدول 8: تصنيف اللوحات البصرية الـ <bdi dir="ltr"><code>12</code></bdi> حسب أثر التحسين (<bdi dir="ltr">Significant / Limited / Degradation</bdi>)

| فئة الحالة (<bdi dir="ltr">Rubric Category</bdi>) | اللوحة (<bdi dir="ltr">Plate</bdi>) | شريحة الإضاءة (<bdi dir="ltr">Condition</bdi>) | المرجع الكمي والأثر البصري الموثّق (<bdi dir="ltr">PSNR / SSIM / OCR</bdi>) |
| :--- | :--- | :---: | :--- |
| **تحسّن ملحوظ (<bdi dir="ltr">Significant Improvement</bdi>)** | <bdi dir="ltr"><code>grab4362.jpg</code></bdi> | <bdi dir="ltr"><code>bright_glare</code></bdi> | رفع <bdi dir="ltr"><code>raw_alnum_sim</code></bdi> من <bdi dir="ltr"><code>0.86</code></bdi> إلى **<bdi dir="ltr"><code>1.00</code></bdi>** عبر <bdi dir="ltr"><code>CLAHE</code></bdi> و<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> (<bdi dir="ltr"><code>20.54 dB / 0.703</code></bdi>). |
| **تحسّن ملحوظ (<bdi dir="ltr">Significant Improvement</bdi>)** | <bdi dir="ltr"><code>grab635.jpg</code></bdi> | <bdi dir="ltr"><code>bright_glare</code></bdi> | رفع <bdi dir="ltr"><code>raw CRR</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى **<bdi dir="ltr"><code>0.29</code></bdi>** (<bdi dir="ltr"><code>raw_alnum = 0.33</code></bdi>) مع <bdi dir="ltr"><code>CLAHE</code></bdi> و<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> *(ملاحظة: يسبّب <bdi dir="ltr"><code>HE</code></bdi> تشبّعاً يهبط بـ <bdi dir="ltr"><code>PSNR</code></bdi> إلى <bdi dir="ltr"><code>13.93 dB</code></bdi>)* . |
| **تحسّن ملحوظ (<bdi dir="ltr">Significant Improvement</bdi>)** | <bdi dir="ltr"><code>grab2669.jpg</code></bdi> | <bdi dir="ltr"><code>bright_glare</code></bdi> | رفع <bdi dir="ltr"><code>raw CRR</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى **<bdi dir="ltr"><code>0.25</code></bdi>** (<bdi dir="ltr"><code>raw_alnum = 0.29</code></bdi>) مع <bdi dir="ltr"><code>CLAHE</code></bdi> والمسار الهجين *(ملاحظة: يظهر رنين أفقي مع <bdi dir="ltr"><code>Wiener</code></bdi>)* . |
| **تحسّن ملحوظ (<bdi dir="ltr">Significant Improvement</bdi>)** | <bdi dir="ltr"><code>grab5646.jpg</code></bdi> | <bdi dir="ltr"><code>low_light</code></bdi> | إبراز بصري واضح للحروف المعتمة واسترداد <bdi dir="ltr"><code>raw CRR</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى **<bdi dir="ltr"><code>0.14</code></bdi>** (<bdi dir="ltr"><code>raw_alnum = 0.17</code></bdi>) عبر <bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>24.54 dB</code></bdi>) مقابل <bdi dir="ltr"><code>32.70 dB</code></bdi> معتمة للـ <bdi dir="ltr"><code>Baseline</code></bdi>. |
| **تحسّن ملحوظ (<bdi dir="ltr">Significant Improvement</bdi>)** | <bdi dir="ltr"><code>grab334.jpg</code></bdi> | <bdi dir="ltr"><code>normal_light</code></bdi> | استرداد جزئي عبر <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> فقط (<bdi dir="ltr"><code>raw CRR: 0.00 &rarr; 0.14</code></bdi>، <bdi dir="ltr"><code>raw_alnum = 0.17</code></bdi>، <bdi dir="ltr"><code>17.54 dB</code></bdi>). |
| **تحسّن محدود / استقرار (<bdi dir="ltr">Limited Improvement</bdi>)** | <bdi dir="ltr"><code>grab2319.jpg</code></bdi> | <bdi dir="ltr"><code>low_light</code></bdi> | تفتيح بصري واضح عبر <bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>19.24 dB</code></bdi>) و<bdi dir="ltr"><code>Gamma 0.55</code></bdi> (<bdi dir="ltr"><code>13.70 dB</code></bdi>)، وزيادة طفيفة في <bdi dir="ltr"><code>PSNR/SSIM</code></bdi> لـ <bdi dir="ltr"><code>Gaussian</code></bdi> (<bdi dir="ltr"><code>22.66 dB / 0.680</code></bdi>)، لكن شدة التشوش تُبقي <bdi dir="ltr"><code>OCR = 0.00</code></bdi>. |
| **تحسّن محدود / استقرار (<bdi dir="ltr">Limited Improvement</bdi>)** | <bdi dir="ltr"><code>grab3277.jpg</code></bdi> | <bdi dir="ltr"><code>low_light</code></bdi> | رفع بصري من خلفية معتمة (<bdi dir="ltr"><code>35.09 dB / 0.947</code></bdi>) عبر <bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>26.87 dB</code></bdi>) و<bdi dir="ltr"><code>Gamma 0.55</code></bdi> (<bdi dir="ltr"><code>15.07 dB</code></bdi>) مع ثبات <bdi dir="ltr"><code>OCR = 0.00</code></bdi> بسبب التشوش الحاد. |
| **تحسّن محدود / استقرار (<bdi dir="ltr">Limited Improvement</bdi>)** | <bdi dir="ltr"><code>grab9467.jpg</code></bdi> | <bdi dir="ltr"><code>low_light</code></bdi> | تحسن طفيف لـ <bdi dir="ltr"><code>Gaussian/Median</code></bdi> (<bdi dir="ltr"><code>27.16 dB / 0.829</code></bdi> مقابل <bdi dir="ltr"><code>27.15 dB / 0.825</code></bdi>) مع إضاءة أوضح لـ <bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>23.81 dB</code></bdi>) دون وصول <bdi dir="ltr"><code>OCR</code></bdi> لقراءة صحيحة. |
| **تحسّن محدود / استقرار (<bdi dir="ltr">Limited Improvement</bdi>)** | <bdi dir="ltr"><code>grab251.jpg</code></bdi> | <bdi dir="ltr"><code>bright_glare</code></bdi> | المدخل الأساسي مقروء أصلاً (<bdi dir="ltr"><code>CRR = 1.00</code></bdi> عند <bdi dir="ltr"><code>19.02 dB</code></bdi>)؛ يحافظ <bdi dir="ltr"><code>Gaussian</code></bdi> و<bdi dir="ltr"><code>Gamma</code></bdi> و<bdi dir="ltr"><code>Wiener</code></bdi> على التطابق التام (<bdi dir="ltr"><code>1.00</code></bdi>) دون مكسب إضافي، بينما تخفّض <bdi dir="ltr"><code>HE/CLAHE/Median</code></bdi> القراءة إلى <bdi dir="ltr"><code>0.86</code></bdi>. |
| **تدهور أو آثار تشويه (<bdi dir="ltr">Degradation / Artifacts</bdi>)** | <bdi dir="ltr"><code>grab10050.jpg</code></bdi> | <bdi dir="ltr"><code>normal_light</code></bdi> | تشبّع مفرط وبقع بيضاء مع <bdi dir="ltr"><code>Histogram Equalization</code></bdi> تهبط بـ <bdi dir="ltr"><code>PSNR</code></bdi> من <bdi dir="ltr"><code>23.40 dB</code></bdi> إلى **<bdi dir="ltr"><code>10.41 dB</code></bdi>** (<bdi dir="ltr"><code>SSIM: 0.765 &rarr; 0.416</code></bdi>). |
| **تدهور أو آثار تشويه (<bdi dir="ltr">Degradation / Artifacts</bdi>)** | <bdi dir="ltr"><code>grab8903.jpg</code></bdi> | <bdi dir="ltr"><code>normal_light</code></bdi> | تموّجات رنين أفقية واضحة مع <bdi dir="ltr"><code>Wiener</code></bdi> الثابت (<bdi dir="ltr"><code>21.44 &rarr; 21.31 dB</code></bdi>، <bdi dir="ltr"><code>SSIM: 0.628 &rarr; 0.617</code></bdi>) وانهيار <bdi dir="ltr"><code>HE</code></bdi> (<bdi dir="ltr"><code>12.43 dB / 0.419</code></bdi>). |
| **تدهور أو آثار تشويه (<bdi dir="ltr">Degradation / Artifacts</bdi>)** | <bdi dir="ltr"><code>grab938.jpg</code></bdi> | <bdi dir="ltr"><code>normal_light</code></bdi> | تنخفض قراءة الـ <bdi dir="ltr"><code>OCR</code></bdi> عن الأساس (<bdi dir="ltr"><code>CRR = 0.71</code></bdi> عند <bdi dir="ltr"><code>19.04 dB</code></bdi>) إلى <bdi dir="ltr"><code>0.57</code></bdi> مع أغلب الطرق و<bdi dir="ltr"><code>0.43</code></bdi> مع <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>، رغم احتفاظ الأخير بخلفية أنظف (<bdi dir="ltr"><code>SSIM = 0.641</code></bdi> مقابل <bdi dir="ltr"><code>0.635</code></bdi> لـ <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>). |

---

## 7. المناقشة التحليلية وعلاقة <bdi dir="ltr">PSNR / SSIM</bdi> بمقروئية الحروف (<bdi dir="ltr">Discussion &amp; Correlation Analysis</bdi>)

للاختبار الإحصائي الصارم لما إذا كانت تحسينات <bdi dir="ltr">PSNR</bdi> و<bdi dir="ltr">SSIM</bdi> تنعكس فعلياً على جودة قراءة الحروف، حُسبت معاملات الارتباط الخطي (<bdi dir="ltr">Pearson <code>r</code></bdi>) والرتبي (<bdi dir="ltr">Spearman <code>ρ</code></bdi>) مع القيم الاحتمالية (<bdi dir="ltr">two-tailed <code>p</code></bdi>) عبر [<bdi dir="ltr"><code>scripts/05_rubric_cer_crr_correlation.py</code></bdi>](../scripts/05_rubric_cer_crr_correlation.py) وحُفظت بالكامل في [<bdi dir="ltr"><code>outputs/tables/psnr_ssim_ocr_correlation.csv</code></bdi>](../outputs/tables/psnr_ssim_ocr_correlation.csv).

### جدول 9: ارتباط <bdi dir="ltr">PSNR / SSIM</bdi> بمقاييس <bdi dir="ltr">OCR</bdi> (<bdi dir="ltr">Method-Level <code>n=11</code> &amp; Image-Level</bdi>)

| المستوى والنطاق (<bdi dir="ltr">Level / Scope</bdi>) | <bdi dir="ltr"><code>PSNR vs detected</code></bdi> (<bdi dir="ltr"><code>r / ρ</code></bdi>) | <bdi dir="ltr"><code>PSNR vs CRR_acc</code></bdi> (<bdi dir="ltr"><code>r / ρ</code></bdi>) | <bdi dir="ltr"><code>PSNR vs CRR_raw</code></bdi> (<bdi dir="ltr"><code>r / ρ</code></bdi>) | <bdi dir="ltr"><code>SSIM vs CRR_raw</code></bdi> (<bdi dir="ltr"><code>r / ρ</code></bdi>) |
| :--- | :---: | :---: | :---: | :---: |
| **الطرق — عام (<bdi dir="ltr"><code>n=11</code></bdi>)** | <bdi dir="ltr"><code>-0.0798 / +0.3570</code></bdi> | <bdi dir="ltr"><code>+0.1256 / +0.6727*</code></bdi> | <bdi dir="ltr"><code>+0.1406 / +0.2273</code></bdi> | <bdi dir="ltr"><code>+0.0815 / +0.2364</code></bdi> |
| **الطرق — <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>n=11</code></bdi>)** | **<bdi dir="ltr"><code>-0.4038 / -0.5227</code></bdi>** | <bdi dir="ltr"><code>+0.0127 / +0.3364</code></bdi> | **<bdi dir="ltr"><code>-0.1083 / -0.0091</code></bdi>** | **<bdi dir="ltr"><code>-0.1242 / +0.0091</code></bdi>** |
| **الطرق — <bdi dir="ltr"><code>normal_light</code></bdi> (<bdi dir="ltr"><code>n=11</code></bdi>)** | <bdi dir="ltr"><code>-0.2133 / +0.3095</code></bdi> | <bdi dir="ltr"><code>-0.1445 / +0.4000</code></bdi> | <bdi dir="ltr"><code>-0.0469 / +0.0545</code></bdi> | <bdi dir="ltr"><code>-0.0576 / +0.1909</code></bdi> |
| **الطرق — <bdi dir="ltr"><code>bright_glare</code></bdi> (<bdi dir="ltr"><code>n=11</code></bdi>)** | <bdi dir="ltr"><code>+0.1225 / +0.7403**</code></bdi> | <bdi dir="ltr"><code>+0.1495 / +0.7182*</code></bdi> | **<bdi dir="ltr"><code>+0.6075* / +0.8091**</code></bdi>** | **<bdi dir="ltr"><code>+0.6740* / +0.8091**</code></bdi>** |
| **الصور — عام (<bdi dir="ltr"><code>N=6,523</code></bdi>)** | <bdi dir="ltr"><code>+0.0058 / +0.0434</code></bdi> | <bdi dir="ltr"><code>+0.0206 / +0.0486</code></bdi> | <bdi dir="ltr"><code>-0.0064 / -0.0002</code></bdi> | <bdi dir="ltr"><code>+0.0095 / -0.0154</code></bdi> |
| **الصور — <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>N=2,189</code></bdi>)** | **<bdi dir="ltr"><code>-0.0472 / -0.0666</code></bdi>** | **<bdi dir="ltr"><code>-0.0380 / -0.0614</code></bdi>** | **<bdi dir="ltr"><code>-0.0751 / -0.1327</code></bdi>** | **<bdi dir="ltr"><code>-0.0902 / -0.1620</code></bdi>** |
| **الصور — <bdi dir="ltr"><code>normal_light</code></bdi> (<bdi dir="ltr"><code>N=2,200</code></bdi>)** | <bdi dir="ltr"><code>+0.0580 / +0.0811</code></bdi> | <bdi dir="ltr"><code>+0.0725 / +0.0865</code></bdi> | <bdi dir="ltr"><code>+0.0319 / +0.0032</code></bdi> | <bdi dir="ltr"><code>+0.0728 / +0.0029</code></bdi> |
| **الصور — <bdi dir="ltr"><code>bright_glare</code></bdi> (<bdi dir="ltr"><code>N=2,134</code></bdi>)** | <bdi dir="ltr"><code>+0.1636 / +0.1941</code></bdi> | <bdi dir="ltr"><code>+0.1838 / +0.2004</code></bdi> | <bdi dir="ltr"><code>+0.1505 / +0.1330</code></bdi> | <bdi dir="ltr"><code>+0.1540 / +0.1069</code></bdi> |

*(ملاحظة الدلالة على مستوى الطرق <bdi dir="ltr"><code>n=11</code></bdi>: <bdi dir="ltr"><code>*</code></bdi> تعني <bdi dir="ltr"><code>p &lt; 0.05</code></bdi>، و<bdi dir="ltr"><code>**</code></bdi> تعني <bdi dir="ltr"><code>p &lt; 0.01</code></bdi>؛ وفي <bdi dir="ltr"><code>bright_glare</code></bdi> بلغ <bdi dir="ltr"><code>SSIM vs detected: ρ = +0.8230 (p = 0.0019)</code></bdi> و<bdi dir="ltr"><code>SSIM vs CRR_acc: ρ = +0.7636 (p = 0.0062)</code></bdi>.)*

- **التفسير العلمي لمفارقة الإضاءة المنخفضة (<bdi dir="ltr">Low-Light PSNR Paradox</bdi>):** بينما يتوافق <bdi dir="ltr">PSNR/SSIM</bdi> إحصائياً مع قراءة <bdi dir="ltr">OCR</bdi> في شريحة <bdi dir="ltr"><code>bright_glare</code></bdi> (<bdi dir="ltr"><code>ρ = +0.8091, p = 0.0026</code></bdi>) لأن التشويه السطوعي هناك يطمس الحروف فعلاً، فإن العلاقة تنعكس في <bdi dir="ltr"><code>low_light</code></bdi> لأن المرجع الحاد معتم أصلاً (<bdi dir="ltr"><code>&mu;_sharp = 42.89</code></bdi>)؛ فيُعاقب كل تفتيح مفيد بقيمة <bdi dir="ltr">MSE</bdi> مرتفعة.
- **أمثلة عملية من <bdi dir="ltr"><code>test_split</code></bdi> تثبت المفارقة:**
  - **<bdi dir="ltr"><code>grab3345.jpg</code></bdi> (<bdi dir="ltr"><code>ref = 苏U6F255</code></bdi>):** سجل <bdi dir="ltr"><code>Baseline</code></bdi> <bdi dir="ltr"><code>39.09 dB / 0.965</code></bdi> لكنه فشل تماماً (<bdi dir="ltr"><code>CRR_acc = 0.00</code></bdi>)؛ بينما قفزت <bdi dir="ltr"><code>Gamma (0.55)</code></bdi> (<bdi dir="ltr"><code>15.48 dB</code></bdi>، <bdi dir="ltr"><code>-23.61 dB</code></bdi>)، و<bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>29.08 dB</code></bdi>)، و<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> (<bdi dir="ltr"><code>29.15 dB</code></bdi>) جميعها إلى **<bdi dir="ltr"><code>CRR_acc = 0.57</code></bdi>** (<bdi dir="ltr"><code>CER = 0.43</code></bdi>).
  - **<bdi dir="ltr"><code>grab6108.jpg</code></bdi> (<bdi dir="ltr"><code>ref = 苏E7MF38</code></bdi>) و<bdi dir="ltr"><code>grab5477.jpg</code></bdi> (<bdi dir="ltr"><code>ref = 皖P31T06</code></bdi>):** انتقلتا من <bdi dir="ltr"><code>CRR_acc = 0.00</code></bdi> إلى **<bdi dir="ltr"><code>0.57</code></bdi>** مع <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> رغم هبوط <bdi dir="ltr">PSNR</bdi> بمقدار <bdi dir="ltr"><code>-4.73 dB</code></bdi> و<bdi dir="ltr"><code>-4.30 dB</code></bdi>.
  - **<bdi dir="ltr"><code>grab5646.jpg</code></bdi> (لوحة مقارنة بصرية):** هبطت مع <bdi dir="ltr"><code>CLAHE</code></bdi> من <bdi dir="ltr"><code>32.70</code></bdi> إلى <bdi dir="ltr"><code>24.54 dB</code></bdi> مع تحسن <bdi dir="ltr"><code>raw CRR</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى <bdi dir="ltr"><code>0.14</code></bdi> (<bdi dir="ltr"><code>raw_alnum = 0.17</code></bdi>).
- **التحليل التفصيلي لمزايا الطرق وأنماط الفشل والقيود:** متوفر بالكامل في [<bdi dir="ltr"><code>docs/discussion_advantages_limitations.md</code></bdi>](discussion_advantages_limitations.md) (بما يشمل أثر ترتيب <bdi dir="ltr"><code>Median</code></bdi> قبل <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>، وقيود نواة <bdi dir="ltr"><code>Wiener</code></bdi> الثابتة غير العمياء، وانهيار <bdi dir="ltr"><code>HE</code></bdi> في الوهج).

---

## 8. الخلاصة والتوصيات (<bdi dir="ltr">Conclusions &amp; Recommendations</bdi>)

1. **لا يوجد مرشح واحد يهيمن على كل الظروف:** يتفوق التنعيم الطفيف (<bdi dir="ltr"><code>Gaussian</code></bdi> / <bdi dir="ltr"><code>Median</code></bdi>) في الدقة البكسلية العامة (<bdi dir="ltr"><code>23.06 dB</code></bdi>، <bdi dir="ltr"><code>0.701</code></bdi> <bdi dir="ltr">SSIM</bdi>) وفي قبول الـ <bdi dir="ltr">OCR</bdi> في الإضاءة المعتدلة (<bdi dir="ltr"><code>17.50%</code></bdi>)، بينما يظل التباين التكيفي (<bdi dir="ltr"><code>CLAHE</code></bdi> و<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>) أساسياً في الإضاءة المنخفضة (<bdi dir="ltr"><code>16.08%</code></bdi> قبول <bdi dir="ltr">OCR</bdi> و<bdi dir="ltr"><code>CRR_acc = 0.0991</code></bdi> و<bdi dir="ltr"><code>2.01%</code></bdi> <bdi dir="ltr"><code>alnum_exact_match</code></bdi>).
2. **التوجيه الموصى به حسب ظروف الإضاءة (<bdi dir="ltr"><code>Condition-Aware Routing</code></bdi>):** استخدام بوابة متوسطة الشدة قبل التحسين: توجيه مدخلات <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>&mu; &lt; 65</code></bdi>) إلى **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>** (<bdi dir="ltr"><code>median_kernel = 3</code></bdi>، <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>sigma = 1.0</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi>)، وتوجيه لوحات الإضاءة المعتدلة والوهج (<bdi dir="ltr"><code>&mu; &ge; 65</code></bdi>) إلى **<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>** المحافظ (<bdi dir="ltr"><code>5 × 5</code></bdi>، <bdi dir="ltr"><code>σ = 1.0</code></bdi>) أو **<bdi dir="ltr"><code>CLAHE</code></bdi>** الخفيف (<bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>) مع تجنب <bdi dir="ltr"><code>Histogram Equalization</code></bdi> العام ومرشح <bdi dir="ltr"><code>Wiener</code></bdi> الثابت.
3. **اكتمال المخرجات القابلة للتكرار:** جميع الأكواد المعيارية ([<bdi dir="ltr"><code>src/</code></bdi>](../src/)، [<bdi dir="ltr"><code>scripts/01..05</code></bdi>](../scripts/))، والإعدادات المثبتة ([<bdi dir="ltr"><code>config.py</code></bdi>](../config.py))، والنوتبوك المنفّذ ([<bdi dir="ltr"><code>notebooks/LPBlur_Enhancement_Project.ipynb</code></bdi>](../notebooks/LPBlur_Enhancement_Project.ipynb))، والجداول ([<bdi dir="ltr"><code>outputs/tables/</code></bdi>](../outputs/tables/))، والرسوم البيانية ([<bdi dir="ltr"><code>outputs/figures/</code></bdi>](../outputs/figures/))، والتقارير ([<bdi dir="ltr"><code>docs/</code></bdi>](../docs/)) محقّقة ومتكاملة.

---

## 9. المراجع (<bdi dir="ltr">References</bdi>)

1. **Gong, H., et al. (2024).** *A Dataset and Model for Realistic License Plate Deblurring (LPBlur / LPDGAN).* Proceedings of the International Joint Conference on Artificial Intelligence (<bdi dir="ltr">IJCAI 2024</bdi>).
2. **ITU-R Recommendation BT.601-7 (2011).** *Studio encoding parameters of digital television for standard 4:3 and wide-screen 16:9 aspect ratios.* International Telecommunication Union (Luminance weights <bdi dir="ltr"><code>Y = 0.299R + 0.587G + 0.114B</code></bdi>).
3. **Gonzalez, R. C., &amp; Woods, R. E. (2018).** *Digital Image Processing* (4th ed.). Pearson — Chapters 3 &amp; 5 (Histogram Processing, Spatial Filtering, Unsharp Masking, Median &amp; Wiener Restoration), aligned with Course Lectures 3 &amp; 7 and Practical Sections 1–7 (<bdi dir="ltr">BFCAI</bdi>).
4. **Zuiderveld, K. (1994).** *Contrast Limited Adaptive Histogram Equalization (CLAHE).* In P. S. Heckbert (Ed.), *Graphics Gems IV*, pp. 474–485. Academic Press.
5. **Wang, Z., Bovik, A. C., Sheikh, H. R., &amp; Simoncelli, E. P. (2004).** *Image Quality Assessment: From Error Visibility to Structural Similarity.* IEEE Transactions on Image Processing, <bdi dir="ltr"><code>13(4), 600–612</code></bdi>.
6. **RapidAI / RapidOCR (<bdi dir="ltr"><code>rapidocr-onnxruntime 1.2.3</code></bdi>).** Lightweight ONNX Runtime inference engine based on PaddleOCR PP-OCR recognition models (direct sequence mode, <bdi dir="ltr"><code>use_text_det=False</code></bdi>, <bdi dir="ltr"><code>use_angle_cls=False</code></bdi>).

---

*كود وتوثيق هذا المشروع مرخّصان بموجب رخصة <bdi dir="ltr">MIT</bdi> ([<bdi dir="ltr"><code>LICENSE</code></bdi>](../LICENSE)) — حقوق النشر &copy; <bdi dir="ltr">2026</bdi> لفريق مشروع <bdi dir="ltr">LPBlur</bdi> (<bdi dir="ltr">BFCAI</bdi>) تحت إشراف د. وفاء شلش (<bdi dir="ltr">Dr. Wafaa Shalash</bdi>) وم. يحيى حمزة (<bdi dir="ltr">Eng. Yahya Hamza</bdi>)؛ ولا تغطي الرخصة ملكية صور داتاسيت <bdi dir="ltr"><code>LPBlur Dataset</code></bdi> التابعة لمؤلفيها الأصليين.*

</div>
