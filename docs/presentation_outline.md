<div dir="rtl" lang="ar" style="line-height: 1.75; box-sizing: border-box; max-width: 100%; overflow-wrap: anywhere;">

# مخطط العرض التقديمي — تحسين صور لوحات السيارات الرمادية لرفع دقة التعرف على الحروف (<bdi dir="ltr">Presentation Outline</bdi>)

**المؤسسة الأكاديمية:** كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (<bdi dir="ltr">BFCAI</bdi>)  
**القسم والفرقة:** الفرقة الثالثة — قسم الذكاء الاصطناعي (<bdi dir="ltr">Artificial Intelligence Department</bdi>)  
**الإشراف الأكاديمي (<bdi dir="ltr">Academic Supervision</bdi>):** د. وفاء شلش (<bdi dir="ltr">Dr. Wafaa Shalash</bdi>) • م. يحيى حمزة (<bdi dir="ltr">Eng. Yahya Hamza</bdi>)  
**المدة المقترحة للعرض:** <bdi dir="ltr">8–10</bdi> دقائق (<bdi dir="ltr">13</bdi> شريحة)  
**مسار المشروع المحلي:** <bdi dir="ltr"><code>Image Processing Final Project</code></bdi>  
**العرض التفاعلي:** [<bdi dir="ltr"><code>notebooks/LPBlur_Enhancement_Project.ipynb</code></bdi>](../notebooks/LPBlur_Enhancement_Project.ipynb)

---

## الشريحة 1 — العنوان والانتماء الأكاديمي وفريق العمل (<bdi dir="ltr">Slide 1 — Title, Affiliation &amp; Project Team</bdi>)

- **العنوان:** تحسين صور لوحات السيارات الرمادية لرفع دقة التعرف على الحروف (<bdi dir="ltr">Grayscale License Plate Image Enhancement for Improved Character Recognition</bdi>)
- **الجهة:** كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (<bdi dir="ltr">BFCAI</bdi>)، الفرقة الثالثة — قسم الذكاء الاصطناعي
- **الإشراف الأكاديمي (<bdi dir="ltr">Supervision</bdi>):** د. وفاء شلش (<bdi dir="ltr">Dr. Wafaa Shalash</bdi>) وم. يحيى حمزة (<bdi dir="ltr">Eng. Yahya Hamza</bdi>)
- **الداتاسيت والحجم:** <bdi dir="ltr"><strong>LPBlur</strong></bdi> (<bdi dir="ltr"><code>10,408</code></bdi> زوج متطابق من صور <bdi dir="ltr">blurred/sharp</bdi> بأبعاد <bdi dir="ltr"><code>350 × 150</code></bdi> بكسل)
- **التساؤل الرئيسي:** ما مدى فاعلية الطرق الكلاسيكية (في مجالات الشدة والمكان والتردد) في استعادة مقروئية اللوحات عبر بيئات الإضاءة المختلفة — ومتى تتعارض مقاييس البكسل مع قراءة الـ <bdi dir="ltr">OCR</bdi>؟
- **فريق العمل (<bdi dir="ltr">Project Team</bdi>):**

| # | الاسم (بالعربية) | الاسم بالإنجليزية (<bdi dir="ltr">Name</bdi>) | السكشن (<bdi dir="ltr">Section</bdi>) | رقم الكشف (<bdi dir="ltr">Roster No.</bdi>) |
| :---: | :--- | :--- | :---: | :---: |
| <bdi dir="ltr">1</bdi> | محمد اكرم عبد المجيد محمد عبد الحميد | <bdi dir="ltr">Mohamed Akram Abd El-Mageed</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">5</bdi> |
| <bdi dir="ltr">2</bdi> | محمد تامر محمد على الشيخ | <bdi dir="ltr">Mohamed Tamer Mohamed Elsheikh</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">6</bdi> |
| <bdi dir="ltr">3</bdi> | محمد صبحى ابراهيم على عيد | <bdi dir="ltr">Mohamed Sobhy Ibrahim Ali</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">10</bdi> |
| <bdi dir="ltr">4</bdi> | محمود محمد محمود محمد ابراهيم | <bdi dir="ltr">Mahmoud Mohamed Mahmoud</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">14</bdi> |
| <bdi dir="ltr">5</bdi> | مريم محمد محمد لطفى صالح | <bdi dir="ltr">Mariam Mohamed Mohamed Lotfy</bdi> | سكشن <bdi dir="ltr">3</bdi> (<bdi dir="ltr">Section 3</bdi>) | <bdi dir="ltr">16</bdi> |
| <bdi dir="ltr">6</bdi> | هبه الله محمد على فارس | <bdi dir="ltr">Heba Allah Mohamed Ali Fares</bdi> | سكشن <bdi dir="ltr">4</bdi> (<bdi dir="ltr">Section 4</bdi>) | <bdi dir="ltr">5</bdi> |

---

## الشريحة 2 — القيود الهندسية وعزل البيانات (<bdi dir="ltr">Slide 2 — Mandatory Constraints &amp; Data Hygiene</bdi>)

- **التحويل الرمادي القياسي <bdi dir="ltr">ITU-R BT.601</bdi>:** حساب <bdi dir="ltr"><code>Y = 0.299R + 0.587G + 0.114B</code></bdi> بدقة <bdi dir="ltr"><code>float64</code></bdi> بشكل مطابق للصور المشوشة والمراجع الحادة.
- **التقسيم الطبقي المعزول بدون تسريب (<bdi dir="ltr"><code>RANDOM_SEED = 42</code></bdi>):**
  - تصنيف كامل الداتاسيت حسب متوسط إضاءة الدخل المشوش: <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>3,283</code></bdi>)، <bdi dir="ltr"><code>normal_light</code></bdi> (<bdi dir="ltr"><code>4,602</code></bdi>)، <bdi dir="ltr"><code>bright_glare</code></bdi> (<bdi dir="ltr"><code>2,523</code></bdi>).
  - **مجموعة الضبط (<bdi dir="ltr"><code>tuning_split</code>, <code>n = 150</code></bdi>):** <bdi dir="ltr"><code>50</code></bdi> لكل فئة — استُخدمت حصرياً لمسح <bdi dir="ltr"><code>81</code></bdi> تركيبة معاملات.
  - **مجموعة الاختبار المعزولة (<bdi dir="ltr"><code>test_split</code>, <code>n = 600</code></bdi>):** <bdi dir="ltr"><code>200</code></bdi> لكل فئة (<bdi dir="ltr"><code>&ge; 500</code></bdi> مطلوب)، بتداخل صفري (<bdi dir="ltr"><code>0</code></bdi>)، وتُقيّم مرة واحدة بالمعاملات المثبتة.
- **المرجع البصري:** [<bdi dir="ltr"><code>outputs/figures/01_dataset_distributions.png</code></bdi>](../outputs/figures/01_dataset_distributions.png)

---

## الشريحة 3 — ملامح التدهور الأساسي عبر بيئات الإضاءة (<bdi dir="ltr">Slide 3 — Baseline Degradation Profile</bdi>)

- **تأثير التشوش على الحواف:** يهبط تباين لابلاس (<bdi dir="ltr"><code>blur_lap_var</code></bdi> مقارنةً بـ <bdi dir="ltr"><code>sharp_lap_var</code></bdi>) بنسبة تقارب <bdi dir="ltr">40–60%</bdi> (<bdi dir="ltr"><code>low_light</code></bdi>: <bdi dir="ltr"><code>3.63</code></bdi> مقابل <bdi dir="ltr"><code>6.04</code></bdi>؛ <bdi dir="ltr"><code>normal_light</code></bdi>: <bdi dir="ltr"><code>7.81</code></bdi> مقابل <bdi dir="ltr"><code>19.01</code></bdi>؛ <bdi dir="ltr"><code>bright_glare</code></bdi>: <bdi dir="ltr"><code>9.59</code></bdi> مقابل <bdi dir="ltr"><code>23.90</code></bdi>).
- **مؤشرات الخط الأساسي (<bdi dir="ltr"><code>test_split</code>, <code>n = 600</code></bdi>):**
  - <bdi dir="ltr"><code>low_light</code></bdi>: <bdi dir="ltr"><code>29.95 dB</code></bdi> <bdi dir="ltr">PSNR</bdi> / <bdi dir="ltr"><code>0.8432</code></bdi> <bdi dir="ltr">SSIM</bdi> (المرجع المعتم يضخّم التشابه البكسلي ظاهرياً!).
  - <bdi dir="ltr"><code>normal_light</code></bdi>: <bdi dir="ltr"><code>20.51 dB</code></bdi> <bdi dir="ltr">PSNR</bdi> / <bdi dir="ltr"><code>0.6410</code></bdi> <bdi dir="ltr">SSIM</bdi>.
  - <bdi dir="ltr"><code>bright_glare</code></bdi>: <bdi dir="ltr"><code>18.67 dB</code></bdi> <bdi dir="ltr">PSNR</bdi> / <bdi dir="ltr"><code>0.6115</code></bdi> <bdi dir="ltr">SSIM</bdi>.
- **المرجع البصري:** [<bdi dir="ltr"><code>outputs/figures/01_blur_vs_sharp_samples.png</code></bdi>](../outputs/figures/01_blur_vs_sharp_samples.png)

---

## الشريحة 4 — منظومة التحسين والاستعادة المطبّقة (<bdi dir="ltr">Slide 4 — Classical &amp; Hybrid Suite</bdi>)

- **6 طرق كلاسيكية (<bdi dir="ltr"><code>src/enhancement.py</code></bdi>):**
  1. <bdi dir="ltr"><code>Histogram Equalization</code></bdi> (تمديد دالة التوزيع التراكمي <bdi dir="ltr">CDF</bdi>، السكشن 3).
  2. <bdi dir="ltr"><code>CLAHE</code></bdi> (تعديل محلي محدود التباين، <bdi dir="ltr">Section 3, Slide 37</bdi>).
  3. <bdi dir="ltr"><code>Gamma Correction</code></bdi> (<bdi dir="ltr"><code>s = 255*(r/255)^gamma</code></bdi>، <bdi dir="ltr">Section 3, Slide 20</bdi>).
  4. <bdi dir="ltr"><code>Unsharp Masking</code></bdi> (<bdi dir="ltr"><code>f + k*(f - G_sigma * f)</code></bdi>، <bdi dir="ltr">Lecture 3</bdi>).
  5. <bdi dir="ltr"><code>Wiener Filtering</code></bdi> (<bdi dir="ltr"><code>H*/(|H|^2 + K)</code></bdi> مع حشو <bdi dir="ltr"><code>Replicate Padding</code></bdi> في <bdi dir="ltr">FFT</bdi>، <bdi dir="ltr">Lecture 7</bdi> و<bdi dir="ltr">Section 5, Slide 41</bdi>).
  6. <bdi dir="ltr"><code>Gaussian Filtering</code></bdi> و<bdi dir="ltr"><code>Median Filtering</code></bdi> (<bdi dir="ltr">Sections 4 &amp; 6</bdi>).
- **3 مسارات هجينة:** <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>، <bdi dir="ltr"><code>Wiener + CLAHE</code></bdi>، <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>.

---

## الشريحة 5 — بروتوكول الضبط والإعدادات المثبتة (<bdi dir="ltr">Slide 5 — Tuning Protocol &amp; Locked Params</bdi>)

- **عزل الضبط:** تقييم <bdi dir="ltr"><code>81</code></bdi> إعداداً حصرياً على <bdi dir="ltr"><code>tuning_split.csv</code></bdi> (<bdi dir="ltr"><code>n = 150</code></bdi>).
- **اختيار جاما وفق <bdi dir="ltr">Option A</bdi> (<bdi dir="ltr"><code>gamma &lt; 1</code></bdi>):** ترتيب مرجّح على شريحة <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>n = 50</code></bdi>) يعظّم <bdi dir="ltr">SSIM</bdi> (<bdi dir="ltr"><code>2x</code></bdi>) والانحراف المعياري (<bdi dir="ltr"><code>1x</code></bdi>) وحدة الحواف (<bdi dir="ltr"><code>1x</code></bdi>) ← تثبيت **<bdi dir="ltr"><code>gamma = 0.55</code></bdi>** (<bdi dir="ltr"><code>score = 13.0</code></bdi>، <bdi dir="ltr"><code>low_light SSIM = 0.6234</code></bdi>، <bdi dir="ltr"><code>std = 23.55</code></bdi>).
- **بقية المعاملات المثبتة (<bdi dir="ltr"><code>config.py</code> / <code>locked_params.json</code></bdi>):**
  - <bdi dir="ltr"><code>CLAHE</code></bdi>: <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>tile_grid_size = (8, 8)</code></bdi>
  - <bdi dir="ltr"><code>Unsharp</code></bdi>: <bdi dir="ltr"><code>sigma = 0.8</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi>
  - <bdi dir="ltr"><code>Wiener</code></bdi>: <bdi dir="ltr"><code>motion length = 5</code></bdi>، <bdi dir="ltr"><code>angle = 0°</code></bdi>، <bdi dir="ltr"><code>K = 0.02</code></bdi>
  - <bdi dir="ltr"><code>Gaussian</code></bdi>: <bdi dir="ltr"><code>5 × 5, sigma = 1.0</code></bdi> | <bdi dir="ltr"><code>Median</code></bdi>: <bdi dir="ltr"><code>5 × 5</code></bdi>
  - <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>: <bdi dir="ltr"><code>median_kernel = 3</code></bdi>، <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>(8, 8)</code></bdi>، <bdi dir="ltr"><code>sigma = 1.0</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi>

---

## الشريحة 6 — نتائج المقاييس المرجعية على الاختبار (<bdi dir="ltr">Slide 6 — Full-Reference Test Results, <code>n = 600</code></bdi>)

- **المتصدرون في <bdi dir="ltr">PSNR / SSIM / MSE</bdi> الإجمالي:**
  - <bdi dir="ltr"><code>Median Filtering</code></bdi>: **<bdi dir="ltr"><code>23.0661 dB</code></bdi>** <bdi dir="ltr">PSNR</bdi>، <bdi dir="ltr"><code>0.7013</code></bdi> <bdi dir="ltr">SSIM</bdi> (<bdi dir="ltr"><code>594.92</code></bdi> <bdi dir="ltr">MSE</bdi>).
  - <bdi dir="ltr"><code>Gaussian Filtering</code></bdi>: <bdi dir="ltr"><code>23.0644 dB</code></bdi> <bdi dir="ltr">PSNR</bdi>، **<bdi dir="ltr"><code>0.7015</code></bdi>** <bdi dir="ltr">SSIM</bdi>، **<bdi dir="ltr"><code>594.56</code></bdi>** <bdi dir="ltr">MSE</bdi>.
  - <bdi dir="ltr"><code>Blurred (Baseline)</code></bdi>: <bdi dir="ltr"><code>23.0424 dB</code></bdi> <bdi dir="ltr">PSNR</bdi>، <bdi dir="ltr"><code>0.6985</code></bdi> <bdi dir="ltr">SSIM</bdi> (<bdi dir="ltr"><code>595.44</code></bdi> <bdi dir="ltr">MSE</bdi>).
- **مقايضة الوضوح مقابل التطابق البكسلي:** <bdi dir="ltr"><code>CLAHE</code></bdi> (<bdi dir="ltr"><code>20.45 dB</code></bdi>)، <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> (<bdi dir="ltr"><code>20.45 dB</code></bdi> / <bdi dir="ltr"><code>0.6497</code></bdi> متفوقاً على <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> عند <bdi dir="ltr"><code>20.39 dB</code></bdi> / <bdi dir="ltr"><code>0.6417</code></bdi>)، <bdi dir="ltr"><code>Gamma (0.55)</code></bdi> (<bdi dir="ltr"><code>14.53 dB</code></bdi>)، و<bdi dir="ltr"><code>Histogram Equalization</code></bdi> (<bdi dir="ltr"><code>11.36 dB</code></bdi>، <bdi dir="ltr"><code>0.4281</code></bdi> <bdi dir="ltr">SSIM</bdi>).
- **المرجع البصري:** [<bdi dir="ltr"><code>outputs/figures/03_metrics_summary_chart.png</code></bdi>](../outputs/figures/03_metrics_summary_chart.png)

---

## الشريحة 7 — الفحص البصري لـ <bdi dir="ltr">12</bdi> لوحة اختبار (<bdi dir="ltr">Slide 7 — Qualitative Inspection</bdi>)

- **ألواح الطرق الكلاسيكية:** [<bdi dir="ltr"><code>03_visual_comparison_classical_part1.png</code></bdi>](../outputs/figures/03_visual_comparison_classical_part1.png) و[<bdi dir="ltr"><code>03_visual_comparison_classical_part2.png</code></bdi>](../outputs/figures/03_visual_comparison_classical_part2.png)
- **ألواح المسارات الهجينة:** [<bdi dir="ltr"><code>03_visual_comparison_hybrid_part1.png</code></bdi>](../outputs/figures/03_visual_comparison_hybrid_part1.png) و[<bdi dir="ltr"><code>03_visual_comparison_hybrid_part2.png</code></bdi>](../outputs/figures/03_visual_comparison_hybrid_part2.png)
- **تصنيف اللوحات الـ <bdi dir="ltr"><code>12</code></bdi> وفق معايير التقييم:**
  - **تحسّن ملحوظ (<bdi dir="ltr">Significant Improvement</bdi>):** <bdi dir="ltr"><code>grab4362.jpg</code></bdi> (<bdi dir="ltr"><code>raw_alnum: 0.86 &rarr; 1.00</code></bdi>)، <bdi dir="ltr"><code>grab635.jpg</code></bdi> (<bdi dir="ltr"><code>raw CRR: 0.00 &rarr; 0.29</code></bdi>)، <bdi dir="ltr"><code>grab2669.jpg</code></bdi> (<bdi dir="ltr"><code>0.00 &rarr; 0.25</code></bdi>)، <bdi dir="ltr"><code>grab5646.jpg</code></bdi> (<bdi dir="ltr"><code>0.00 &rarr; 0.14</code></bdi> عبر <bdi dir="ltr"><code>CLAHE</code></bdi>)، و<bdi dir="ltr"><code>grab334.jpg</code></bdi> (<bdi dir="ltr"><code>0.00 &rarr; 0.14</code></bdi> عبر <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>).
  - **تحسّن محدود / استقرار (<bdi dir="ltr">Limited Improvement</bdi>):** <bdi dir="ltr"><code>grab2319.jpg</code></bdi>، <bdi dir="ltr"><code>grab3277.jpg</code></bdi>، <bdi dir="ltr"><code>grab9467.jpg</code></bdi> (تفتيح بصري واضح دون تجاوز شدة التشوش لقراءة <bdi dir="ltr"><code>OCR</code></bdi>)، و<bdi dir="ltr"><code>grab251.jpg</code></bdi> (<bdi dir="ltr"><code>CRR = 1.00</code></bdi> محفوظ عبر <bdi dir="ltr"><code>Gaussian/Gamma/Wiener</code></bdi>).
  - **تدهور أو آثار تشويه (<bdi dir="ltr">Degradation / Artifacts</bdi>):** <bdi dir="ltr"><code>grab10050.jpg</code></bdi> (تشبّع <bdi dir="ltr"><code>HE</code></bdi>: <bdi dir="ltr"><code>23.40 &rarr; 10.41 dB</code></bdi>)، <bdi dir="ltr"><code>grab8903.jpg</code></bdi> (رنين <bdi dir="ltr"><code>Wiener</code></bdi> الأفقي: <bdi dir="ltr"><code>21.44 &rarr; 21.31 dB</code></bdi>)، و<bdi dir="ltr"><code>grab938.jpg</code></bdi> (تراجع <bdi dir="ltr"><code>CRR</code></bdi> من <bdi dir="ltr"><code>0.71</code></bdi> إلى <bdi dir="ltr"><code>0.57 / 0.43</code></bdi> مع خلفية أنظف عند <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>).

---

## الشريحة 8 — نتائج تقييم الـ <bdi dir="ltr">OCR</bdi> عبر <bdi dir="ltr"><code>RapidOCR</code></bdi> (<bdi dir="ltr">Slide 8 — <code>n = 593 / 600</code></bdi>)

- **الإعداد:** التعرف التسلسلي على اللوحات المقصوصة مقارنةً بقراءات المراجع الحادة (<bdi dir="ltr"><code>199</code></bdi> <bdi dir="ltr"><code>low_light</code></bdi>، <bdi dir="ltr"><code>200</code></bdi> <bdi dir="ltr"><code>normal_light</code></bdi>، <bdi dir="ltr"><code>194</code></bdi> <bdi dir="ltr"><code>bright_glare</code></bdi>).
- **التقييم المزدوج (بوابة القبول مقابل الإشارة المستمرة):**
  - **الأول في القبول الإجمالي (<bdi dir="ltr"><code>conf &ge; 0.50</code></bdi>):** <bdi dir="ltr"><code>Gaussian Filtering</code></bdi> (**<bdi dir="ltr"><code>15.68%</code></bdi>** قبول، **<bdi dir="ltr"><code>CER_acc = 0.9011 / CRR_acc = 0.0989</code></bdi>**، **<bdi dir="ltr"><code>0.0989</code></bdi>** <bdi dir="ltr"><code>char_sim</code></bdi>، **<bdi dir="ltr"><code>0.1015</code></bdi>** <bdi dir="ltr"><code>alnum_char_sim</code></bdi>، **<bdi dir="ltr"><code>0.1003</code></bdi>** ثقة) مدفوعاً بأدائه في <bdi dir="ltr"><code>normal_light</code></bdi> (<bdi dir="ltr"><code>17.50%</code></bdi>).
  - **الأول في الإشارة الخام المستمرة (<bdi dir="ltr"><code>raw</code></bdi>):** <bdi dir="ltr"><code>CLAHE</code></bdi> (**<bdi dir="ltr"><code>CER_raw = 0.8089 / CRR_raw = 0.1911</code></bdi>**، **<bdi dir="ltr"><code>0.2054</code></bdi>** <bdi dir="ltr"><code>raw_alnum_sim</code></bdi>، **<bdi dir="ltr"><code>0.2503</code></bdi>** <bdi dir="ltr"><code>raw_conf</code></bdi>)، يليه <bdi dir="ltr"><code>Median Filtering</code></bdi> (<bdi dir="ltr"><code>CRR_raw = 0.1902</code></bdi>).
  - **الأضعف في القراءة:** <bdi dir="ltr"><code>Wiener Filtering</code></bdi> (<bdi dir="ltr"><code>CER_raw = 0.8293 / CRR_raw = 0.1707</code></bdi>) و<bdi dir="ltr"><code>Histogram Equalization</code></bdi> (<bdi dir="ltr"><code>0.34%</code></bdi> تطابق تام، وانهيار إلى <bdi dir="ltr"><code>0.0817</code></bdi> في <bdi dir="ltr"><code>bright_glare</code></bdi>).
- **المرجع البصري:** [<bdi dir="ltr"><code>outputs/figures/04_ocr_comparison.png</code></bdi>](../outputs/figures/04_ocr_comparison.png)

---

## الشريحة 9 — تفسير مفارقة <bdi dir="ltr">PSNR</bdi> في الإضاءة المنخفضة (<bdi dir="ltr">Slide 9 — Low-Light PSNR Paradox</bdi>)

- **سبب التعارض:** المراجع الحادة في <bdi dir="ltr"><code>low_light</code></bdi> معتمة (<bdi dir="ltr"><code>&mu; = 42.89</code></bdi>)؛ لذا يؤدي التفتيح لخفض <bdi dir="ltr">PSNR</bdi> (<bdi dir="ltr"><code>29.95 &rarr; 23.89</code></bdi> أو <bdi dir="ltr"><code>14.30 dB</code></bdi>).
- **حسم الـ <bdi dir="ltr">OCR</bdi> في <bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>n = 199</code></bdi>):**
  - **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> المركز #1 في القبول:** <bdi dir="ltr"><code>16.08%</code></bdi> (<bdi dir="ltr">+18.5%</bdi> تحسن نسبي عن <bdi dir="ltr"><code>13.57%</code></bdi> للـ <bdi dir="ltr">Baseline</bdi>)، <bdi dir="ltr"><code>CER_acc = 0.9009 / CRR_acc = 0.0991</code></bdi>، <bdi dir="ltr"><code>0.1019</code></bdi> <bdi dir="ltr"><code>alnum_char_sim</code></bdi>، <bdi dir="ltr"><code>0.0990</code></bdi> ثقة.
  - **<bdi dir="ltr"><code>Gamma Correction</code></bdi> (<bdi dir="ltr"><code>gamma = 0.55</code></bdi>) المركز #2:** <bdi dir="ltr"><code>CRR_acc = 0.0933</code></bdi> (مضاعفة التطابق التام <bdi dir="ltr"><code>0.50% &rarr; 1.01%</code></bdi>) رغم <bdi dir="ltr"><code>14.30 dB</code></bdi>.
  - **<bdi dir="ltr"><code>CLAHE</code></bdi>:** <bdi dir="ltr"><code>2.01%</code></bdi> <bdi dir="ltr"><code>alnum_exact_match</code></bdi> (<bdi dir="ltr"><code>2x</code></bdi> الـ <bdi dir="ltr">Baseline</bdi>) وأعلى <bdi dir="ltr"><code>CRR_raw</code></bdi> في الإضاءة المنخفضة (<bdi dir="ltr"><code>0.1956</code></bdi>).
- **الدليل الإحصائي وشاهد عيني (<bdi dir="ltr"><code>psnr_ssim_ocr_correlation.csv</code></bdi>):**
  - في <bdi dir="ltr"><code>low_light</code></bdi> ينعكس الارتباط (**<bdi dir="ltr"><code>PSNR vs detected: r = -0.4038, ρ = -0.5227</code></bdi>**، وعلى مستوى الصور <bdi dir="ltr"><code>SSIM vs CRR_raw: ρ = -0.1620</code></bdi>)، بينما يظهر ارتباط طردي قوي في <bdi dir="ltr"><code>bright_glare</code></bdi> (**<bdi dir="ltr"><code>ρ = +0.8091, p = 0.0026</code></bdi>**).
  - **<bdi dir="ltr"><code>grab3345.jpg</code></bdi>:** هبط <bdi dir="ltr"><code>PSNR</code></bdi> لـ <bdi dir="ltr"><code>Gamma 0.55</code></bdi> من <bdi dir="ltr"><code>39.09</code></bdi> إلى <bdi dir="ltr"><code>15.48 dB</code></bdi> (<bdi dir="ltr"><code>-23.61 dB</code></bdi>) بينما قفز <bdi dir="ltr"><code>CRR_acc</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى **<bdi dir="ltr"><code>0.57</code></bdi>**.

---

## الشريحة 10 — أثر الترتيب في المسارات الهجينة (<bdi dir="ltr">Slide 10 — Hybrid Pipeline Ablation</bdi>)

- **مكسب التنقية المسبقة (<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> مقابل <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi>):**
  - <bdi dir="ltr">PSNR</bdi>: <bdi dir="ltr"><code>20.4470</code></bdi> مقابل <bdi dir="ltr"><code>20.3876 dB</code></bdi> | <bdi dir="ltr">SSIM</bdi>: <bdi dir="ltr"><code>0.6497</code></bdi> مقابل <bdi dir="ltr"><code>0.6417</code></bdi> (<bdi dir="ltr"><code>low_light SSIM</code></bdi>: <bdi dir="ltr"><code>0.7607</code></bdi> مقابل <bdi dir="ltr"><code>0.7500</code></bdi>).
  - <bdi dir="ltr">OCR</bdi> المعتمد: <bdi dir="ltr"><code>14.84%</code></bdi> مقابل <bdi dir="ltr"><code>13.83%</code></bdi> قبولاً؛ <bdi dir="ltr"><code>0.0905</code></bdi> مقابل <bdi dir="ltr"><code>0.0848</code></bdi> <bdi dir="ltr"><code>char_sim</code></bdi> (<bdi dir="ltr"><code>low_light</code></bdi>: <bdi dir="ltr"><code>16.08%</code></bdi> مقابل <bdi dir="ltr"><code>14.07%</code></bdi>).
- **التتابع السلبي (<bdi dir="ltr"><code>Wiener + CLAHE</code></bdi>):** حقن رنين <bdi dir="ltr">Wiener</bdi> أولاً ثم تضخيمه عبر <bdi dir="ltr"><code>CLAHE</code></bdi> يهبط بـ <bdi dir="ltr">SSIM</bdi> إلى <bdi dir="ltr"><code>0.6256</code></bdi> والـ <bdi dir="ltr"><code>raw_char_sim</code></bdi> إلى <bdi dir="ltr"><code>0.1725</code></bdi>.

---

## الشريحة 11 — المحدودية والتوصية العملية (<bdi dir="ltr">Slide 11 — Limitations &amp; <code>Condition-Aware Routing</code></bdi>)

- **القيود:** نواة <bdi dir="ltr">PSF</bdi> الثابتة لا تمثّل تشوش الحركة متعدد الزوايا والأطوال؛ قيمة <bdi dir="ltr"><code>gamma &lt; 1</code></bdi> الثابتة تزيد بهتان صور الوهج؛ الفلاتر الخطية لا تعيد الأصفار الترددية المفقودة في التشوش الشديد؛ مراجع <bdi dir="ltr">OCR</bdi> تعكس قدرة <bdi dir="ltr">RapidOCR</bdi> على المراجع الحادة.
- **التوصية العملية (<bdi dir="ltr"><code>Condition-Aware Routing</code></bdi>):** توجيه اللوحات الداكنة (<bdi dir="ltr"><code>&mu; &lt; 65</code></bdi>) إلى **<bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi>** (<bdi dir="ltr"><code>median_kernel = 3</code></bdi>، <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>sigma = 1.0</code></bdi>، <bdi dir="ltr"><code>amount = 0.6</code></bdi>)، وتوجيه اللوحات المعتدلة واللامعة (<bdi dir="ltr"><code>&mu; &ge; 65</code></bdi>) إلى **<bdi dir="ltr"><code>Gaussian Filtering</code></bdi>** (<bdi dir="ltr"><code>5 × 5</code></bdi>، <bdi dir="ltr"><code>σ = 1.0</code></bdi>) أو **<bdi dir="ltr"><code>CLAHE</code></bdi>** الخفيف (<bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>) مع تجنب <bdi dir="ltr"><code>Histogram Equalization</code></bdi> و<bdi dir="ltr"><code>Wiener</code></bdi> الثابت.

---

## الشريحة 12 — أسئلة المناقشة الفنية وتبرير القرارات المنهجية (<bdi dir="ltr">Slide 12 — Technical Q&amp;A &amp; Method Justification</bdi>)

1. **لماذا اعتمدنا <bdi dir="ltr"><code>ITU-R BT.601</code></bdi> بدقة <bdi dir="ltr"><code>float64</code></bdi>؟** يعكس حساسية العين البشرية للسطوع (<bdi dir="ltr"><code>0.299R + 0.587G + 0.114B</code></bdi>)، وتطبيقه بتطابق تام على المدخلات المشوشة والمراجع الحادة يمنع أي انحياز في سلم الإضاءة قبل حساب <bdi dir="ltr"><code>MSE/PSNR/SSIM</code></bdi>.
2. **لماذا يسبق <bdi dir="ltr"><code>Median (3×3)</code></bdi> كلاً من <bdi dir="ltr"><code>CLAHE</code></bdi> و<bdi dir="ltr"><code>Unsharp</code></bdi>؟** إخماد ضوضاء المستشعر والضغط بفلتر رتبي لاخطي قبل تعزيز التباين وتحديد الحواف يمنع تضخيم الضوضاء؛ وقد أثبتت التجربة تفوق <bdi dir="ltr"><code>Median + CLAHE + Unsharp</code></bdi> على <bdi dir="ltr"><code>CLAHE + Unsharp</code></bdi> في <bdi dir="ltr">PSNR</bdi> (<bdi dir="ltr"><code>20.45 vs 20.39 dB</code></bdi>)، و<bdi dir="ltr">SSIM</bdi> (<bdi dir="ltr"><code>0.6497 vs 0.6417</code></bdi>)، وقبول <bdi dir="ltr">OCR</bdi> العام (<bdi dir="ltr"><code>14.84% vs 13.83%</code></bdi>) و<bdi dir="ltr"><code>low_light</code></bdi> (<bdi dir="ltr"><code>16.08% vs 14.07%</code></bdi>).
3. **كيف تم تبرير المعاملات المثبتة (<bdi dir="ltr"><code>clip_limit = 1.5</code></bdi>، <bdi dir="ltr"><code>gamma = 0.55</code></bdi>، <bdi dir="ltr"><code>K = 0.02</code></bdi>)؟** ضُبطت كلها حصرياً على <bdi dir="ltr"><code>tuning_split</code></bdi> (<bdi dir="ltr"><code>n = 150</code></bdi>، <bdi dir="ltr"><code>81</code></bdi> تركيبة دون تسريب): <bdi dir="ltr"><code>clip_limit = 1.5</code></bdi> يحدّ تضخم الخلفية؛ و<bdi dir="ltr"><code>gamma = 0.55</code></bdi> فاز بأعلى درجة مرجّحة <bdi dir="ltr">Option A</bdi> (<bdi dir="ltr"><code>13.0</code></bdi>) على <bdi dir="ltr"><code>low_light</code></bdi>؛ و<bdi dir="ltr"><code>K = 0.02</code></bdi> يستقرّ أمام أصفار <bdi dir="ltr">PSF</bdi> في مجال <bdi dir="ltr">FFT</bdi> مع إبقاء <bdi dir="ltr"><code>length = 5</code></bdi> محافظاً ضد اختلاف الزوايا.
4. **لماذا لا يكفي <bdi dir="ltr">PSNR</bdi> وحده في <bdi dir="ltr"><code>low_light</code></bdi>؟** لأن المرجع الحاد معتم أصلاً (<bdi dir="ltr"><code>&mu; = 42.89</code></bdi>)؛ فيُعاقب خطأ <bdi dir="ltr"><code>L2</code></bdi> أي تفتيح مفيد للقراءة (<bdi dir="ltr"><code>PSNR vs detected: r = -0.4038, ρ = -0.5227</code></bdi>؛ مثال <bdi dir="ltr"><code>grab3345.jpg</code></bdi>: هبوط <bdi dir="ltr"><code>-23.61 dB</code></bdi> مقابل قفزة <bdi dir="ltr"><code>CRR_acc</code></bdi> من <bdi dir="ltr"><code>0.00</code></bdi> إلى <bdi dir="ltr"><code>0.57</code></bdi>).

---

## الشريحة 13 — الخلاصة وقائمة المخرجات (<bdi dir="ltr">Slide 13 — Summary &amp; Deliverables</bdi>)

- حزمة بايثون معيارية (<bdi dir="ltr"><code>src/</code></bdi>)، وخط أنابيب من 5 مراحل (<bdi dir="ltr"><code>scripts/01..05</code></bdi>)، وإعدادات مثبتة (<bdi dir="ltr"><code>config.py</code></bdi>)، ونوتبوك منفّذ (<bdi dir="ltr"><code>notebooks/LPBlur_Enhancement_Project.ipynb</code></bdi>)، وتوثيق أكاديمي (<bdi dir="ltr"><code>docs/</code></bdi>)، وجداول ورسوم محقّقة (<bdi dir="ltr"><code>outputs/tables/</code></bdi> بما فيها <bdi dir="ltr"><code>ocr_cer_crr_supplementary.csv</code></bdi> و<bdi dir="ltr"><code>psnr_ssim_ocr_correlation.csv</code></bdi>، و<bdi dir="ltr"><code>outputs/figures/</code></bdi>).
- **الترخيص ونطاق الملكية (<bdi dir="ltr">License &amp; Scope</bdi>):** كود المشروع وتوثيقه مرخّصان بموجب رخصة <bdi dir="ltr">MIT</bdi> في ملف [<bdi dir="ltr"><code>LICENSE</code></bdi>](../LICENSE) (<bdi dir="ltr">Copyright &copy; 2026 LPBlur Project Team (BFCAI)</bdi>)، ولا تشمل هذه الرخصة ملكية صور <bdi dir="ltr"><code>LPBlur Dataset</code></bdi> التابعة لمؤلفيها الأصليين.
- **فتح باب الأسئلة واستعراض النوتبوك مباشرة.**

</div>
