<div dir="ltr" align="center" style="margin: 0 0 14px 0;">

<img src="assets/readme_banner.png" alt="LPBlur — Grayscale License Plate Enhancement Banner" width="100%">

<br><br>

![Dataset LPBlur](https://img.shields.io/badge/Dataset-LPBlur%20(10%2C408%20Pairs)-2b6cb0?style=flat-square)
![Grayscale Standard](https://img.shields.io/badge/Grayscale-ITU--R%20BT.601-4a5568?style=flat-square)
![Split Hygiene](https://img.shields.io/badge/Splits-150%20Tuning%20%2F%20600%20Test-2f855a?style=flat-square)
![Tuning Sweep](https://img.shields.io/badge/Tuning-81%20Configs%20Locked-0f766e?style=flat-square)
![OCR Engine](https://img.shields.io/badge/OCR-RapidOCR%20(593%20%2F%20600)-d97706?style=flat-square)
![License: MIT](https://img.shields.io/badge/Code%20%26%20Docs-MIT%20License-805ad5?style=flat-square)

<code>LPBlur: 10,408 Pairs (350×150 px)</code> • <code>ITU-R BT.601</code> • <code>tuning_split: 150</code> • <code>test_split: 600</code> • <code>RapidOCR: 593 / 600 Valid</code> • <code>MIT License</code>

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

# 🚘 تحسين صور لوحات السيارات الرمادية لرفع دقة التعرف على الحروف (<bdi dir="ltr">LPBlur</bdi>)

> **المؤسسة الأكاديمية:** كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (<bdi dir="ltr">Faculty of Computers and Artificial Intelligence — Benha University, BFCAI</bdi>)، الفرقة الثالثة — قسم الذكاء الاصطناعي  
> **الإشراف الأكاديمي (<bdi dir="ltr">Academic Supervision</bdi>):** د. وفاء شلش (<bdi dir="ltr">Dr. Wafaa Shalash</bdi>) • م. يحيى حمزة (<bdi dir="ltr">Eng. Yahya Hamza</bdi>)  
> **الترخيص (<bdi dir="ltr">License</bdi>):** رخصة <bdi dir="ltr">MIT</bdi> في [<bdi dir="ltr"><code>LICENSE</code></bdi>](LICENSE) *(تنطبق على كود وتوثيق المشروع فقط، ولا تشمل حقوق ملكية طرف ثالث لداتاسيت <bdi dir="ltr"><code>LPBlur Dataset</code></bdi>)*

---

## 📑 فهرس التنقل السريع (<bdi dir="ltr">Table of Contents</bdi>)

- [🎯 النظرة التنفيذية والضوابط المنهجية](#overview)
- [👥 فريق العمل والإشراف الأكاديمي](#team)
- [🏗️ معمارية خط المعالجة والتقييم](#architecture)
- [📊 النتائج الكمية ومقروئية الـ OCR](#results)
- [🧭 التوصية التطبيقية والتوجيه حسب الإضاءة](#routing)
- [📁 هيكل المشروع المحلي](#structure)
- [⚙️ التثبيت والتشغيل المحلي](#setup)
- [📚 التوثيق الأكاديمي والنوتبوك](#docs)
- [📜 الترخيص ونطاق الملكية](#license)

---

<a id="overview"></a>

## 🎯 النظرة التنفيذية والضوابط المنهجية (<bdi dir="ltr">Executive Overview &amp; Data Hygiene</bdi>)

يقدّم هذا المشروع منظومة هندسية معيارية لاستعادة وتحسين صور لوحات السيارات المشوشة (<bdi dir="ltr">Motion Blur</bdi>) في ظروف إضاءة ميدانية متباينة (<bdi dir="ltr"><code>low_light</code></bdi>، <bdi dir="ltr"><code>normal_light</code></bdi>، <bdi dir="ltr"><code>bright_glare</code></bdi>) بالاعتماد على الطرق الكلاسيكية والمسارات الهجينة في معالجة الصور الرقمية، مع التحقق المزدوج عبر مقاييس الجودة المرجعية (<bdi dir="ltr">PSNR, SSIM, MSE</bdi>) ومقروئية الحروف الآلية عبر محرك <bdi dir="ltr"><code>RapidOCR</code></bdi>.

| الضابط الهندسي (<bdi dir="ltr">Engineering Rule</bdi>) | آلية التطبيق في المشروع (<bdi dir="ltr">Implementation</bdi>) |
| :--- | :--- |
| **تحويل رمادي إلزامي (<bdi dir="ltr">ITU-R BT.601</bdi>)** | تطبيق المعادلة <bdi dir="ltr"><code>Y = 0.299 R + 0.587 G + 0.114 B</code></bdi> بدقة <bdi dir="ltr"><code>float64</code></bdi> بشكل مطابق للمدخلات المشوشة والمراجع الحادة |
| **عزل صارم للتقسيمات (<bdi dir="ltr">Zero-Leakage Splits</bdi>)** | فصل طبقي (<bdi dir="ltr"><code>RANDOM_SEED = 42</code></bdi>) بين <bdi dir="ltr"><code>tuning_split</code></bdi> (<bdi dir="ltr"><code>150</code></bdi> زوجاً) و<bdi dir="ltr"><code>test_split</code></bdi> (<bdi dir="ltr"><code>600</code></bdi> زوج) بتداخل <bdi dir="ltr"><code>0</code></bdi> |
| **ضبط المعاملات المقفل (<bdi dir="ltr">Locked Tuning</bdi>)** | مسح <bdi dir="ltr"><code>81</code></bdi> إعداداً على <bdi dir="ltr"><code>tuning_split</code></bdi> فقط (مع <bdi dir="ltr"><code>Option A</code></bdi> لـ <bdi dir="ltr"><code>gamma = 0.55</code></bdi> على <bdi dir="ltr"><code>low_light</code></bdi>) وتثبيتها في <bdi dir="ltr"><code>config.py</code></bdi> |
| **تقييم مرجعي + <bdi dir="ltr">OCR</bdi> مستقل** | تقييم <bdi dir="ltr"><code>11</code></bdi> طريقة لمرة واحدة على <bdi dir="ltr"><code>test_split</code></bdi> (<bdi dir="ltr"><code>n = 600</code></bdi>) + فحص <bdi dir="ltr"><code>RapidOCR</code></bdi> (<bdi dir="ltr"><code>593 / 600</code></bdi> لوحة صالحة) |

---

<a id="team"></a>

## 👥 فريق العمل والإشراف الأكاديمي (<bdi dir="ltr">Team Roster &amp; Supervision</bdi>)

**الإشراف الأكاديمي:** **د. وفاء شلش** (<bdi dir="ltr">Dr. Wafaa Shalash</bdi>) • **م. يحيى حمزة** (<bdi dir="ltr">Eng. Yahya Hamza</bdi>) — كلية الحاسبات والذكاء الاصطناعي، جامعة بنها (<bdi dir="ltr">BFCAI</bdi>).

| # | الاسم (بالعربية) | <bdi dir="ltr">Name (English)</bdi> | السكشن (<bdi dir="ltr">Section</bdi>) | رقم الكشف (<bdi dir="ltr">Roster No.</bdi>) |
| :---: | :--- | :--- | :---: | :---: |
| <bdi dir="ltr">1</bdi> | محمد اكرم عبد المجيد محمد عبد الحميد | <bdi dir="ltr">Mohamed Akram Abd El-Mageed</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">5</bdi> |
| <bdi dir="ltr">2</bdi> | محمد تامر محمد على الشيخ | <bdi dir="ltr">Mohamed Tamer Mohamed Elsheikh</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">6</bdi> |
| <bdi dir="ltr">3</bdi> | محمد صبحى ابراهيم على عيد | <bdi dir="ltr">Mohamed Sobhy Ibrahim Ali</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">10</bdi> |
| <bdi dir="ltr">4</bdi> | محمود محمد محمود محمد ابراهيم | <bdi dir="ltr">Mahmoud Mohamed Mahmoud</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">14</bdi> |
| <bdi dir="ltr">5</bdi> | مريم محمد محمد لطفى صالح | <bdi dir="ltr">Mariam Mohamed Mohamed Lotfy</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">16</bdi> |
| <bdi dir="ltr">6</bdi> | هبه الله محمد على فارس | <bdi dir="ltr">Heba Allah Mohamed Ali Fares</bdi> | سكشن <bdi dir="ltr">4</bdi> (<bdi dir="ltr">Section 4</bdi>) | <bdi dir="ltr">5</bdi> |

---

<a id="architecture"></a>

## 🏗️ معمارية خط المعالجة والتقييم (<bdi dir="ltr">Pipeline Architecture</bdi>)

يوضح المخطط التالي تدفّق البيانات المعزول من داتاسيت <bdi dir="ltr"><code>LPBlur Dataset</code></bdi> حتى استخلاص التوجيه التكيفي حسب الإضاءة:

</div>

<div dir="ltr">

```mermaid
flowchart LR
    DS["LPBlur Dataset (10,408 Pairs)"] --> BT["ITU-R BT.601 Grayscale (Blur & Sharp)"]
    BT --> TUN["tuning_split (150 Pairs / 81 Configs)"]
    BT --> TST["test_split (600 Pairs / Zero Leakage)"]
    TUN --> LCK["LOCKED_PARAMS (config.py & locked_params.json)"]
    LCK --> FR["Full-Reference Eval (MSE / PSNR / SSIM)"]
    TST --> FR
    LCK --> OCR["RapidOCR Cropped Evaluation (593 / 600 Valid)"]
    TST --> OCR
    FR --> RTE["Condition-Aware Routing Policy"]
    OCR --> RTE
```

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

---

<a id="results"></a>

## 📊 النتائج الكمية ومقروئية الـ <bdi dir="ltr">OCR</bdi> (<bdi dir="ltr">Evaluation Highlights</bdi>)

| مؤشر التقييم (<bdi dir="ltr">Evaluation Dimension</bdi>) | الطريقة المتصدرة (<bdi dir="ltr">Leading Method</bdi>) | النتيجة المحقّقة (<bdi dir="ltr">Verified Score</bdi>) | التفسير العلمي (<bdi dir="ltr">Scientific Finding</bdi>) |
| :--- | :--- | :---: | :--- |
| **أعلى <bdi dir="ltr">PSNR</bdi> إجمالي (<bdi dir="ltr">n = 600</bdi>)** | <bdi dir="ltr"><code>Median Filtering</code></bdi> (<bdi dir="ltr"><code>5×5</code></bdi>) | <bdi dir="ltr"><code>23.0661 dB</code></bdi> | إخماد ضوضاء المستشعر والضغط دون تحريك السطوع العام |
| **أعلى <bdi dir="ltr">SSIM</bdi> وأقل <bdi dir="ltr">MSE</bdi> إجمالي** | <bdi dir="ltr"><code>Gaussian Filtering</code></bdi> (<bdi dir="ltr"><code>5×5, σ=1.0</code></bdi>) | <bdi dir="ltr"><code>23.0644 dB</code></bdi> / <bdi dir="ltr"><code>0.7015</code></bdi> / <bdi dir="ltr"><code>594.5623</code></bdi> | يتفوق طفيفاً على <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi> (<bdi dir="ltr"><code>23.0424 dB</code></bdi> / <bdi dir="ltr"><code>0.6985</code></bdi>) |
| **أعلى قبول <bdi dir="ltr">OCR</bdi> إجمالي (<bdi dir="ltr"><code>conf &ge; 0.50</code></bdi>)** | <bdi dir="ltr"><code>Gaussian Filtering</code></bdi> | <bdi dir="ltr"><code>15.68%</code></bdi> (<bdi dir="ltr"><code>char_sim = 0.0989</code></bdi>) | يتصدر في <bdi dir="ltr"><code>normal_light</code></bdi> (<bdi dir="ltr"><code>17.50%</code></bdi>) بتقليل حواف ضغط <bdi dir="ltr">JPEG</bdi> |
| **أعلى إشارة <bdi dir="ltr">OCR</bdi> خام مستمرة (<bdi dir="ltr"><code>raw</code></bdi>)** | <bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>clip = 1.5, (8,8)</code></bdi>) | <bdi dir="ltr"><code>0.1911</code></bdi> (<bdi dir="ltr"><code>raw_conf = 0.2503</code></bdi>) | يعزّز الحروف الباهتة ويحقق <bdi dir="ltr"><code>2.01%</code></bdi> تطابقاً رقمياً في <bdi dir="ltr"><code>low_light</code></bdi> |
| **المتصدر في <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>n = 199</code></bdi>)** | <bdi dir="ltr"><strong><code>Median + CLAHE + Unsharp</code></strong></bdi> | <bdi dir="ltr"><strong><code>16.08%</code></strong></bdi> (<bdi dir="ltr"><code>char_sim = 0.0991</code></bdi>) | يحسم **مفارقة <bdi dir="ltr">PSNR</bdi>** متفوقاً على <bdi dir="ltr"><code>Baseline</code></bdi> (<bdi dir="ltr"><code>13.57%</code></bdi>) و<bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> (<bdi dir="ltr"><code>14.07%</code></bdi>) |
| **المركز #2 في <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr">Option A</bdi>)** | <bdi dir="ltr"><code>Gamma Correction</code></bdi> (<bdi dir="ltr"><code>gamma = 0.55</code></bdi>) | <bdi dir="ltr"><code>char_sim = 0.0933</code></bdi> | يضاعف التطابق التام (<bdi dir="ltr"><code>0.50% &rarr; 1.01%</code></bdi>) رغم هبوط <bdi dir="ltr"><code>PSNR</code></bdi> إلى <bdi dir="ltr"><code>14.30 dB</code></bdi> |
| **أنماط الفشل الصريحة** | <bdi dir="ltr"><code>Histogram Equalization</code></bdi> &amp; <bdi dir="ltr"><code>Wiener</code></bdi> | <bdi dir="ltr"><code>11.3577 dB</code></bdi> / <bdi dir="ltr"><code>0.1708 raw</code></bdi> | تشبع خلفيات <bdi dir="ltr"><code>CDF</code></bdi> (<bdi dir="ltr"><code>0.34%</code></bdi> تطابق) مقابل رنين <bdi dir="ltr"><code>PSF</code></bdi> أفقي في <bdi dir="ltr"><code>Wiener</code></bdi> |

### 📈 تحليل <bdi dir="ltr">CER / CRR</bdi> وارتباط <bdi dir="ltr">PSNR / SSIM</bdi> بالـ <bdi dir="ltr">OCR</bdi> (<bdi dir="ltr">Bonus Supplementary Analysis</bdi>)

- **معدلات الخطأ والتعرف على الحروف ([<bdi dir="ltr"><code>outputs/tables/ocr_cer_crr_supplementary.csv</code></bdi>](outputs/tables/ocr_cer_crr_supplementary.csv)):** يتصدر <bdi dir="ltr"><code>Gaussian Filtering</code></bdi> التقييم المعتمد العام (<bdi dir="ltr"><code>CER_acc = 0.9011 / CRR_acc = 0.0989</code></bdi>)، ويتصدر <bdi dir="ltr"><code>CLAHE</code></bdi> الإشارة الخام (<bdi dir="ltr"><code>CER_raw = 0.8089 / CRR_raw = 0.1911</code></bdi>)، بينما يتصدر <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> شريحة <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>CER_acc = 0.9009 / CRR_acc = 0.0991</code></bdi>).
- **تحليل الارتباط الإحصائي ([<bdi dir="ltr"><code>outputs/tables/psnr_ssim_ocr_correlation.csv</code></bdi>](outputs/tables/psnr_ssim_ocr_correlation.csv)):** يظهر ارتباط طردي قوي ودال إحصائياً في <bdi dir="ltr"><code>bright_glare</code></bdi> (<bdi dir="ltr"><code>PSNR/SSIM vs CRR_raw: ρ = +0.8091, p = 0.0026</code></bdi>)، مقابل ارتباط سلبي ومنفصل في <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>PSNR vs detected: r = -0.4038, ρ = -0.5227</code></bdi>؛ مثال <bdi dir="ltr"><code>grab3345.jpg</code></bdi>: هبوط <bdi dir="ltr"><code>-23.61 dB</code></bdi> مع قفزة <bdi dir="ltr"><code>CRR_acc</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى <bdi dir="ltr"><code>0.57</code></bdi>).

</div>

<details dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; border: 1px solid rgba(128, 128, 128, 0.25); border-radius: 8px; padding: 12px 18px; margin: 12px 0;">
<summary><strong>✅ ملخص مطابقة معايير التقييم (<bdi dir="ltr">Rubric Alignment: Core 100 + Bonus 10 Marks</bdi> — اضغط للفتح)</strong></summary>

| المعيار (<bdi dir="ltr">Criterion</bdi>) | الدرجة | الدليل والملفات المطابقة (<bdi dir="ltr">Evidence Paths</bdi>) |
| :--- | :---: | :--- |
| <bdi dir="ltr">1. Dataset Preparation</bdi> | <bdi dir="ltr">4</bdi> | [<bdi dir="ltr"><code>scripts/01_prepare_and_analyze_dataset.py</code></bdi>](scripts/01_prepare_and_analyze_dataset.py)، [<bdi dir="ltr"><code>outputs/tables/dataset_summary.csv</code></bdi>](outputs/tables/dataset_summary.csv) |
| <bdi dir="ltr">2. Image Preprocessing</bdi> | <bdi dir="ltr">12</bdi> | [<bdi dir="ltr"><code>src/data_loader.py</code></bdi>](src/data_loader.py) (<bdi dir="ltr"><code>ITU-R BT.601</code></bdi>)، [<bdi dir="ltr"><code>01_dataset_distributions.png</code></bdi>](outputs/figures/01_dataset_distributions.png) |
| <bdi dir="ltr">3. Enhancement Techniques</bdi> | <bdi dir="ltr">20*</bdi> | [<bdi dir="ltr"><code>src/enhancement.py</code></bdi>](src/enhancement.py) (6 كلاسيكية + 3 هجينة)، معادلات كاملة في [<bdi dir="ltr"><code>docs/final_report.md</code></bdi>](docs/final_report.md) |
| <bdi dir="ltr">4. Experimental Design</bdi> | <bdi dir="ltr">12</bdi> | تقسيم معزول <bdi dir="ltr"><code>150 / 600</code></bdi>، [<bdi dir="ltr"><code>scripts/02_tune_parameters.py</code></bdi>](scripts/02_tune_parameters.py)، [<bdi dir="ltr"><code>config.py</code></bdi>](config.py) |
| <bdi dir="ltr">5. Quantitative Evaluation</bdi> | <bdi dir="ltr">15*</bdi> | [<bdi dir="ltr"><code>src/metrics.py</code></bdi>](src/metrics.py)، [<bdi dir="ltr"><code>overall_metrics.csv</code></bdi>](outputs/tables/overall_metrics.csv)، [<bdi dir="ltr"><code>metrics_by_condition.csv</code></bdi>](outputs/tables/metrics_by_condition.csv) |
| <bdi dir="ltr">6. Visual Comparison</bdi> | <bdi dir="ltr">10</bdi> | <bdi dir="ltr"><code>12</code></bdi> لوحة في <bdi dir="ltr"><code>outputs/figures/03_visual_*.png</code></bdi> + جدول التصنيف الثلاثي في [<bdi dir="ltr"><code>docs/final_report.md</code></bdi>](docs/final_report.md) |
| <bdi dir="ltr">7. Discussion &amp; Analysis</bdi> | <bdi dir="ltr">10*</bdi> | [<bdi dir="ltr"><code>docs/discussion_advantages_limitations.md</code></bdi>](docs/discussion_advantages_limitations.md) |
| <bdi dir="ltr">8. Code Quality</bdi> | <bdi dir="ltr">5</bdi> | حزمة معيارية [<bdi dir="ltr"><code>src/</code></bdi>](src/) + [<bdi dir="ltr"><code>scripts/01..05</code></bdi>](scripts/) + [<bdi dir="ltr"><code>notebooks/LPBlur_Enhancement_Project.ipynb</code></bdi>](notebooks/LPBlur_Enhancement_Project.ipynb) |
| <bdi dir="ltr">9. Technical Report</bdi> | <bdi dir="ltr">7</bdi> | [<bdi dir="ltr"><code>docs/final_report.md</code></bdi>](docs/final_report.md) (بكل الأقسام والمعادلات والمراجع) |
| <bdi dir="ltr">10. Presentation &amp; Demo</bdi> | <bdi dir="ltr">5</bdi> | [<bdi dir="ltr"><code>docs/presentation_outline.md</code></bdi>](docs/presentation_outline.md) (<bdi dir="ltr"><code>13</code></bdi> شريحة تتضمن <bdi dir="ltr">Q&amp;A</bdi>) |
| **<bdi dir="ltr">Bonus 1: OCR Integration</bdi>** | **<bdi dir="ltr">4</bdi>** | [<bdi dir="ltr"><code>scripts/04_ocr_evaluation.py</code></bdi>](scripts/04_ocr_evaluation.py) (<bdi dir="ltr"><code>RapidOCR</code></bdi>، <bdi dir="ltr"><code>593 / 600</code></bdi>) |
| **<bdi dir="ltr">Bonus 2: CRR / CER</bdi>** | **<bdi dir="ltr">3</bdi>** | [<bdi dir="ltr"><code>scripts/05_rubric_cer_crr_correlation.py</code></bdi>](scripts/05_rubric_cer_crr_correlation.py)، [<bdi dir="ltr"><code>ocr_cer_crr_supplementary.csv</code></bdi>](outputs/tables/ocr_cer_crr_supplementary.csv) |
| **<bdi dir="ltr">Bonus 3: PSNR/SSIM vs OCR</bdi>** | **<bdi dir="ltr">3</bdi>** | [<bdi dir="ltr"><code>psnr_ssim_ocr_correlation.csv</code></bdi>](outputs/tables/psnr_ssim_ocr_correlation.csv)، وجدول 9 في [<bdi dir="ltr"><code>docs/final_report.md</code></bdi>](docs/final_report.md) |

</details>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

### 🖼️ المعاينة البصرية للمؤشرات (<bdi dir="ltr">Visual Previews</bdi>)

- **ملخص مقاييس الجودة (<bdi dir="ltr"><code>PSNR / SSIM / MSE</code></bdi>):** [<bdi dir="ltr"><code>outputs/figures/03_metrics_summary_chart.png</code></bdi>](outputs/figures/03_metrics_summary_chart.png)
- **مقارنة <bdi dir="ltr"><code>RapidOCR</code></bdi> والمقايضة مع <bdi dir="ltr"><code>PSNR</code></bdi>:** [<bdi dir="ltr"><code>outputs/figures/04_ocr_comparison.png</code></bdi>](outputs/figures/04_ocr_comparison.png)

</div>

<div dir="ltr" align="center" style="margin: 12px 0;">

| Full-Reference Summary (`n = 600`) | RapidOCR vs. PSNR Trade-Off (`n = 593 / 600`) |
| :---: | :---: |
| <a href="outputs/figures/03_metrics_summary_chart.png"><img src="outputs/figures/03_metrics_summary_chart.png" alt="Full-Reference Metrics Summary Chart" width="100%"></a> | <a href="outputs/figures/04_ocr_comparison.png"><img src="outputs/figures/04_ocr_comparison.png" alt="OCR Readability Comparison Chart" width="100%"></a> |

</div>

<details dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; border: 1px solid rgba(128, 128, 128, 0.25); border-radius: 8px; padding: 12px 18px; margin: 12px 0;">
<summary><strong>🔍 تفاصيل الطرق الإحدى عشرة (<bdi dir="ltr"><code>LOCKED_PARAMS</code></bdi>) واللوحات التشخيصية التسع (<bdi dir="ltr">اضغط للفتح</bdi>)</strong></summary>

1. **<bdi dir="ltr"><code>Blurred (Baseline)</code></bdi>:** المدخل المشوش الأصلي (<bdi dir="ltr"><code>23.0424 dB</code></bdi>، <bdi dir="ltr"><code>SSIM = 0.6985</code></bdi>).
2. **<bdi dir="ltr"><code>Histogram Equalization</code></bdi>:** تمديد عام عبر <bdi dir="ltr"><code>CDF LUT</code></bdi> — يسبب تشبعاً وبقعاً بيضاء حادة في [<bdi dir="ltr"><code>grab10050.jpg</code></bdi>](outputs/figures/03_visual_comparison_classical_part2.png) و<bdi dir="ltr"><code>grab635.jpg</code></bdi>.
3. **<bdi dir="ltr"><code>CLAHE</code></bdi>** (<bdi dir="ltr"><code>clip_limit = 1.5, tile_grid_size = (8, 8)</code></bdi>): يرفع القراءة الخام في <bdi dir="ltr"><code>grab2669.jpg</code></bdi> (<bdi dir="ltr"><code>0.29</code></bdi>) و<bdi dir="ltr"><code>grab635.jpg</code></bdi> (<bdi dir="ltr"><code>0.33</code></bdi>) و<bdi dir="ltr"><code>grab4362.jpg</code></bdi> (<bdi dir="ltr"><code>1.00</code></bdi>).
4. **<bdi dir="ltr"><code>Gamma Correction</code></bdi>** (<bdi dir="ltr"><code>gamma = 0.55</code></bdi>): مضبوط على شريحة <bdi dir="ltr"><code>low_light</code></bdi> لإبراز الحروف المعتمة في [<bdi dir="ltr"><code>grab2319.jpg</code></bdi>](outputs/figures/03_visual_comparison_classical_part1.png) و<bdi dir="ltr"><code>grab5646.jpg</code></bdi> و<bdi dir="ltr"><code>grab3277.jpg</code></bdi>.
5. **<bdi dir="ltr"><code>Unsharp Masking</code></bdi>** (<bdi dir="ltr"><code>sigma = 0.8, amount = 0.6</code></bdi>): تحديد حواف متوازن دون هالات مبالغة (<bdi dir="ltr"><code>23.0314 dB</code></bdi>).
6. **<bdi dir="ltr"><code>Wiener Filtering</code></bdi>** (<bdi dir="ltr"><code>motion length = 5, angle = 0.0°, K = 0.02</code></bdi>): يُظهر رنيناً أفقياً في <bdi dir="ltr"><code>grab8903.jpg</code></bdi> و<bdi dir="ltr"><code>grab2669.jpg</code></bdi> لاختلاف زوايا التشوش الفعلية.
7. **<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>** (<bdi dir="ltr"><code>kernel_size = 5, sigma = 1.0</code></bdi>): أعلى <bdi dir="ltr"><code>SSIM</code></bdi> وأعلى قبول <bdi dir="ltr"><code>OCR</code></bdi> إجمالي (<bdi dir="ltr"><code>15.68%</code></bdi>).
8. **<bdi dir="ltr"><code>Median Filtering</code></bdi>** (<bdi dir="ltr"><code>kernel_size = 5</code></bdi>): أعلى <bdi dir="ltr"><code>PSNR</code></bdi> إجمالي (<bdi dir="ltr"><code>23.0661 dB</code></bdi>) وثاني أفضل إشارة <bdi dir="ltr"><code>OCR</code></bdi> خام (<bdi dir="ltr"><code>0.1902</code></bdi>).
9. **<bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>** (<bdi dir="ltr"><code>clip = 1.5, (8,8), sigma = 1.0, amount = 0.6</code></bdi>): يعزّز التباين والحدّة لكنه أكثر حساسية لضوضاء الخلفية.
10. **<bdi dir="ltr"><code>Wiener + CLAHE</code></bdi>** (<bdi dir="ltr"><code>motion length = 5, K = 0.02, clip = 1.5</code></bdi>): يضخّم التموجات الترددية فيخفض القراءة (<bdi dir="ltr"><code>13.49%</code></bdi> قبولاً).
11. **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>** (<bdi dir="ltr"><code>median_kernel = 3, clip = 1.5, (8,8), sigma = 1.0, amount = 0.6</code></bdi>): المركز الأول في <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>16.08%</code></bdi>) مع حواف أنظف على [<bdi dir="ltr"><code>grab938.jpg</code></bdi>](outputs/figures/03_visual_comparison_hybrid_part1.png) و[<bdi dir="ltr"><code>grab4362.jpg</code></bdi>](outputs/figures/03_visual_comparison_hybrid_part2.png).

</details>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

---

<a id="routing"></a>

## 🧭 التوصية التطبيقية والتوجيه حسب الإضاءة (<bdi dir="ltr">Condition-Aware Routing</bdi>)

| فئة الإضاءة (<bdi dir="ltr">Blur Mean &mu;</bdi>) | المسار الموصى به (<bdi dir="ltr">Recommended Pipeline</bdi>) | المعاملات المثبتة (<bdi dir="ltr">Locked Params</bdi>) | ما يُتجنّب (<bdi dir="ltr">Avoid</bdi>) |
| :---: | :--- | :--- | :--- |
| **إضاءة منخفضة (<bdi dir="ltr"><code>&mu; &lt; 65</code></bdi>)** | <bdi dir="ltr"><strong><code>Median + CLAHE + Unsharp</code></strong></bdi> | <bdi dir="ltr"><code>median=3</code></bdi>، <bdi dir="ltr"><code>clip=1.5</code></bdi>، <bdi dir="ltr"><code>(8,8)</code></bdi>، <bdi dir="ltr"><code>&sigma;=1.0</code></bdi>، <bdi dir="ltr"><code>amount=0.6</code></bdi> | الاعتماد على <bdi dir="ltr"><code>PSNR</code></bdi> وحده أو <bdi dir="ltr"><code>Histogram Equalization</code></bdi> |
| **إضاءة معتدلة / وهج (<bdi dir="ltr"><code>&mu; &ge; 65</code></bdi>)** | <bdi dir="ltr"><strong><code>Gaussian Filtering</code></strong></bdi> أو <bdi dir="ltr"><strong><code>CLAHE</code></strong></bdi> الخفيف | <bdi dir="ltr"><code>5×5, &sigma;=1.0</code></bdi> أو <bdi dir="ltr"><code>clip_limit=1.5, (8,8)</code></bdi> | <bdi dir="ltr"><code>Histogram Equalization</code></bdi> و<bdi dir="ltr"><code>Wiener</code></bdi> بـ <bdi dir="ltr"><code>PSF</code></bdi> ثابت |

---

<a id="structure"></a>

## 📁 هيكل المشروع المحلي (<bdi dir="ltr">Workspace Structure</bdi>)

</div>

<div dir="ltr">

```text
Image Processing Final Project/
├── LICENSE                                 # MIT License for project code & docs (excludes LPBlur Dataset)
├── README.md                               # Architecture-grade bilingual documentation (RTL Arabic + IP)
├── requirements.txt                        # Core Python dependencies
├── config.py                               # Central paths, BT.601 weights & LOCKED_PARAMS
├── assets/
│   └── readme_banner.png                   # High-res architectural README hero banner (1600x440)
├── LPBlur Dataset/
│   ├── blur/                               # Paired blurred plate strips (10,408 .jpg)
│   └── sharp/                              # Paired sharp ground-truth strips (10,408 .jpg)
├── src/
│   ├── __init__.py
│   ├── data_loader.py                      # Paired discovery & exact BT.601 grayscale conversion
│   ├── enhancement.py                    # 6 classical filters + 3 hybrid pipelines
│   ├── metrics.py                          # MSE, PSNR, and Gaussian-window SSIM
│   └── visualization.py                    # Distributions, summary bars, 12-plate grids
├── scripts/
│   ├── 01_prepare_and_analyze_dataset.py   # Full index & stratified splits (150 tuning / 600 test)
│   ├── 02_tune_parameters.py               # 81-config sweep strictly on tuning_split.csv
│   ├── 03_run_evaluation.py                # One-shot full-reference evaluation on test_split.csv
│   ├── 04_ocr_evaluation.py                # RapidOCR readability evaluation (593 / 600 valid)
│   └── 05_rubric_cer_crr_correlation.py    # Read-only CER/CRR & PSNR/SSIM-vs-OCR correlations
├── notebooks/
│   └── LPBlur_Enhancement_Project.ipynb    # Executed bilingual notebook (RTL Arabic + English IP)
├── outputs/
│   ├── manifests/                          # full_dataset_stats.csv, tuning_split.csv, test_split.csv
│   ├── tables/                             # dataset_summary.csv, locked_params.json, metrics, OCR & CER/CRR/corr CSVs
│   ├── figures/                            # 01_*.png, 03_*.png (12 plates), 04_ocr_comparison.png
│   └── enhanced_samples/                   # Individual enhanced plate outputs for 12 samples
└── docs/
    ├── final_report.md                     # Structured academic project report (RTL Arabic)
    ├── discussion_advantages_limitations.md# Technical trade-offs & Low-Light PSNR Paradox (RTL Arabic)
    └── presentation_outline.md             # 13-slide presentation defense outline (with Q&A)
```

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

---

<a id="setup"></a>

## ⚙️ التثبيت والتشغيل المحلي (<bdi dir="ltr">Local Setup &amp; Verification</bdi>)

</div>

<div dir="ltr">

```bash
pip install -r requirements.txt
pip install rapidocr-onnxruntime

# Optional: verify OCR evaluation cleanly without touching tuning/test metrics
python scripts/04_ocr_evaluation.py

# Supplementary read-only CER/CRR & PSNR/SSIM-vs-OCR correlation tables
python scripts/05_rubric_cer_crr_correlation.py
```

</div>

<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

**ملاحظة انضباط البيانات:** تم تنفيذ خطوتي الضبط والتقييم المرجعي (<bdi dir="ltr"><code>02</code></bdi> و<bdi dir="ltr"><code>03</code></bdi>) وتجميد المعاملات والنتائج في <bdi dir="ltr"><code>config.py</code></bdi> و<bdi dir="ltr"><code>outputs/tables/</code></bdi> و<bdi dir="ltr"><code>outputs/figures/03_*.png</code></bdi> حفاظاً على نزاهة مجموعة الاختبار المعزولة (<bdi dir="ltr"><code>test_split.csv</code></bdi>).

---

<a id="docs"></a>

## 📚 التوثيق الأكاديمي والنوتبوك (<bdi dir="ltr">Academic Documentation</bdi>)

- 📓 **النوتبوك التنفيذي الكامل:** [<bdi dir="ltr"><code>notebooks/LPBlur_Enhancement_Project.ipynb</code></bdi>](notebooks/LPBlur_Enhancement_Project.ipynb)
- 📄 **التقرير الأكاديمي النهائي:** [<bdi dir="ltr"><code>docs/final_report.md</code></bdi>](docs/final_report.md)
- 🔍 **المناقشة التحليلية للمزايا والعيوب:** [<bdi dir="ltr"><code>docs/discussion_advantages_limitations.md</code></bdi>](docs/discussion_advantages_limitations.md)
- 🎤 **مخطط العرض التقديمي (<bdi dir="ltr">13</bdi> شريحة تتضمن <bdi dir="ltr">Q&amp;A</bdi>):** [<bdi dir="ltr"><code>docs/presentation_outline.md</code></bdi>](docs/presentation_outline.md)

---

<a id="license"></a>

## 📜 الترخيص ونطاق الملكية (<bdi dir="ltr">License &amp; Third-Party Notice</bdi>)

- **كود المشروع والتوثيق:** مرخّص بموجب **رخصة <bdi dir="ltr">MIT</bdi>** القياسية في ملف [<bdi dir="ltr"><code>LICENSE</code></bdi>](LICENSE) (<bdi dir="ltr">Copyright &copy; 2026 LPBlur Project Team, BFCAI</bdi>).
- **داتاسيت <bdi dir="ltr"><code>LPBlur Dataset</code></bdi>:** لا تشمل رخصة <bdi dir="ltr">MIT</bdi> ملكية صور الداتاسيت نفسها؛ إذ تخضع بيانات <bdi dir="ltr"><code>LPBlur</code></bdi> لملكية وترخيص مؤلفيها الأصليين (<bdi dir="ltr">IJCAI 2024</bdi>) وتُستخدم هنا لأغراض البحث والدراسة الأكاديمية فقط.

</div>
