# Tài Liệu Ôn Tập: Gemini Certified Faculty (Đại học / Cao đẳng)

Tài liệu ôn tập & cheat sheet chuyên biệt cho **giảng viên Đại học / Cao đẳng** thi chứng chỉ **Gemini Certified Faculty** (miễn phí) trên `educertifications.google`.

---

## 1. Nền tảng Generative AI & LLM (Cần thuộc lòng)

| Thuật ngữ | Định nghĩa ngắn gọn để nhận diện nhanh trong đề |
| :--- | :--- |
| **Generative AI (GenAI)** | Nhánh của AI có khả năng **tạo ra nội dung mới** (văn bản, hình ảnh, mã lệnh, âm thanh, giáo án...) dựa trên các mẫu (patterns) học được từ tập dữ liệu lớn, thay vì chỉ phân loại hay chạy theo quy tắc cố định (rule-based). |
| **LLM (Large Language Model)** | Mô hình ngôn ngữ lớn được huấn luyện trên lượng văn bản khổng lồ để hiểu ngữ cảnh và **dự đoán token/từ tiếp theo** một cách mạch lạc, tự nhiên. |
| **Multimodal AI** | Mô hình xử lý và hiểu đồng thời **nhiều dạng dữ liệu đầu vào/đầu ra** (văn bản, hình ảnh, PDF, tài liệu, mã lệnh, âm thanh, video). |
| **Prompting** | Quá trình viết câu lệnh/hướng dẫn đầu vào cho AI. **Iterative prompting** (hỏi lặp nhiều lượt để tinh chỉnh) luôn cho kết quả tốt hơn việc chỉ chấp nhận câu trả lời đầu tiên. |
| **Hallucination (Ảo giác AI)** | Hiện tượng AI tự tạo ra thông tin nghe rất hợp lý, tự tin nhưng **sai sự thật hoặc không tồn tại** (ví dụ: bịa nguồn trích dẫn, sai ngày tháng, sai số liệu). |
| **Bias (Thiên kiến AI)** | Sự lệch chuẩn hoặc định kiến xuất hiện trong đầu ra AI do dữ liệu huấn luyện có sẵn định kiến về văn hóa, giới tính, vùng miền, ngôn ngữ. |
| **Source-grounded AI** | AI trả lời **bám sát nguồn tài liệu cụ thể do người dùng cung cấp** (tiêu biểu: **NotebookLM**), có trích dẫn trực tiếp để giảm tối đa hallucination. |
| **Augment, not replace** | Triết lý cốt lõi của Google for Education: AI **hỗ trợ/khuếch đại** năng lực của người dạy và người học, **không thay thế** tư duy phản biện, phán đoán sư phạm, sự đồng cảm và kết nối giữa con người. |

---

## 2. Khung viết Prompt **PARTS** (Chắc chắn có trong đề!)

**PARTS** là cấu trúc prompt chuẩn được Google for Education nhấn mạnh:

| Chữ cái | Thành phần | Ý nghĩa | Ví dụ ngắn |
| :---: | :--- | :--- | :--- |
| **P** | **Persona** | Vai trò của người hỏi hoặc vai trò muốn AI đóng | *"I am a high school biology teacher..."* / *"Act as a Socratic math tutor..."* |
| **A** | **Aim** | Mục tiêu / hành động cụ thể (bắt đầu bằng động từ mạnh) | *"Design a 5-question formative quiz..."* / *"Draft a rubric..."* |
| **R** | **Recipients** | Đối tượng người đọc/người học nhận kết quả | *"...for 9th-grade students with mixed reading levels and visual learners."* |
| **T** | **Theme** | Phong cách, giọng văn, ràng buộc (độ dài, cấp độ, quy tắc) | *"Use an encouraging tone, plain language, and stay under 250 words."* |
| **S** | **Structure** | Định dạng trình bày đầu ra | *"Present it as a Markdown table with columns: Criterion, Beginner, Proficient, Advanced."* |

**Mẹo thi:** Nếu đề cho một prompt chung chung như *"Write a lesson plan on climate change"* và hỏi cách cải thiện tốt nhất -> chọn phương án **bổ sung đủ vai trò, mục tiêu cụ thể, đối tượng học sinh, giọng văn/ràng buộc và định dạng đầu ra (bảng/bullet list/rubric)**.

**Kỹ thuật prompt bổ sung hay gặp:**
- **Iterative refinement:** Sau kết quả đầu, yêu cầu tiếp *"Rút gọn cho học sinh lớp 6"*, *"Chuyển thành bảng"*, *"Bổ sung ví dụ thực tế"*.
- **Socratic / Coaching prompt:** Yêu cầu AI **đặt câu hỏi gợi mở từng bước**, *không* đưa ngay đáp án cuối cùng.
- **Role-play / Practice:** Dùng AI để mô phỏng phỏng vấn, phản biện luận điểm, kiểm tra lỗ hổng kiến thức.

---

## 3. Chọn ĐÚNG công cụ Google AI theo tình huống (Bảng ăn điểm nhanh)

| Nhu cầu trong đề thi | Chọn công cụ nào? | Điểm nhận diện đặc trưng |
| :--- | :--- | :--- |
| Trao đổi đa năng, brainstorm, soạn giáo án, phân hóa học liệu, giải thích khái niệm, sửa prompt nhanh | **Gemini app** | Trợ lý GenAI đa phương thức dùng chung; có thể kiểm chứng chéo với Google Search |
| Tạo **trợ lý AI tùy chỉnh dùng lại nhiều lần** với hướng dẫn cố định, vai trò riêng (vd: "Gia sư Vật lý Socrates", "Người soát giáo án theo chuẩn chương trình") | **Gems** | Phiên bản Gemini tùy chỉnh (lưu sẵn system instructions, giọng điệu, quy tắc, dùng lặp lại) |
| Phân tích, tóm tắt, đặt câu hỏi **chỉ dựa trên bộ tài liệu nguồn bạn tải lên** (PDF, Google Docs, Slides, URL, YouTube), kèm **trích dẫn nội tuyến** để giảm ảo giác | **NotebookLM** | **Source-grounded** AI research & study assistant |
| Biến tài liệu khô khan thành **đoạn hội thoại podcast 2 người dẫn** để nghe ôn bài (hỗ trợ người học qua thính giác) | **Audio Overview (trong NotebookLM)** | Tạo audio đối thoại "deep dive" từ chính nguồn tài liệu đã tải lên |
| Trực quan hóa cấu trúc, nhánh ý chính của tài liệu nguồn để ôn tập/lập dàn ý | **Mind Map (trong NotebookLM)** | Sơ đồ tư duy tương tác, bấm vào từng nhánh để hỏi sâu hơn |
| Không gian làm việc **song song (side-by-side)** để cùng viết, chỉnh sửa trực tiếp đoạn văn, bài luận, giáo án hoặc mã nguồn (thay vì cuộn khung chat) | **Gemini Canvas** | Soạn thảo/chỉnh sửa lặp lại trực tiếp, đổi độ dài, giọng văn, code |
| Thực hiện nghiên cứu **đa bước, sâu và toàn diện** từ nhiều trang web rồi tổng hợp thành báo cáo có cấu trúc | **Deep Research** | Tự động lập kế hoạch tìm kiếm nhiều vòng, đọc nhiều nguồn, tổng hợp báo cáo |
| Viết/tóm tắt email, soạn văn bản, tạo bảng theo dõi, gợi ý slide ngay trong công việc hằng ngày | **Gemini in Google Workspace** (Docs, Gmail, Sheets, Slides...) | Tích hợp trực tiếp ngay bên trong ứng dụng Workspace |

---

## 4. Bảo mật dữ liệu & Quyền riêng tư (Rất hay bẫy trong đề!)

Đây là phần cực kỳ quan trọng khi phân biệt **Google Workspace for Education** và **Tài khoản Google cá nhân (consumer)**:

| Tiêu chí | Google Workspace for Education (tài khoản trường/tổ chức) | Tài khoản Google cá nhân (consumer) |
| :--- | :--- | :--- |
| Dữ liệu prompt/tải lên có dùng để **huấn luyện AI** không? | **KHÔNG** (`not used to train models`) | Chính sách mặc định khác (có thể được dùng để cải thiện dịch vụ tùy cài đặt) |
| Có **nhân viên duyệt thủ công** (`human reviewers`) đọc nội dung chat không? | **KHÔNG** | Có thể được chọn mẫu để human reviewer xem xét tùy cài đặt hoạt động |
| Dữ liệu có bán / dùng cho quảng cáo không? | **KHÔNG** | Tuân theo chính sách tài khoản tiêu dùng |
| Hỗ trợ tuân thủ quy định giáo dục | Được thiết kế hỗ trợ tuân thủ **FERPA, COPPA** và chuẩn bảo mật doanh nghiệp/giáo dục | Không có cam kết bảo vệ dữ liệu giáo dục cấp tổ chức |

### Nguyên tắc an toàn dữ liệu bất biến (áp dụng mọi track):
- **Không bao giờ** nhập thông tin nhận dạng cá nhân nhạy cảm (PII) của học sinh/người khác (họ tên đầy đủ kèm điểm số, số CCCD/SSN, địa chỉ nhà, hồ sơ y tế/kỷ luật, mật khẩu tài khoản) vào công cụ AI công cộng hoặc tài khoản cá nhân.
- Khi cần phân tích mẫu bài viết hoặc bảng điểm bằng AI cá nhân -> **ẩn danh hóa (anonymize)** dữ liệu trước.
- Tuân thủ chính sách AI của trường/khoa/cơ quan trước khi chia sẻ hoặc tải tài liệu nội bộ lên.

---

## 5. Đạo đức AI, Kiểm chứng thông tin & Liêm chính học thuật

1. **Fact-checking / Human-in-the-loop:**
   - **Luôn kiểm tra chéo (cross-check)** số liệu, ngày tháng, trích dẫn khoa học, đường dẫn do AI tạo ra bằng nguồn uy tín hoặc Google Search.
   - Người giáo viên / sinh viên vẫn là người **chịu trách nhiệm cuối cùng** đối với nội dung mình sử dụng, giảng dạy hoặc nộp bài.
2. **Xử lý Hallucination & Bias:**
   - Nếu AI trả lời sai hoặc thiếu cân bằng -> không dùng ngay; yêu cầu kiểm chứng bằng nguồn gốc, cung cấp tài liệu chuẩn (ví dụ đưa vào **NotebookLM**), rà soát góc nhìn đa chiều và tự chỉnh sửa.
3. **Academic Integrity (Liêm chính học thuật):**
   - **Dùng ĐÚNG:** brainstorm ý tưởng, giải thích khái niệm khó bằng ẩn dụ, lập dàn ý, góp ý cải thiện diễn đạt, tạo câu hỏi tự luyện, luyện phản biện.
   - **Dùng SAI:** nhờ AI viết nguyên bài luận rồi nộp như bài của mình (đạo văn / gian lận học thuật), bỏ qua việc hiểu bài, dùng AI ở nơi quy định cấm mà không minh bạch/trích dẫn.
4. **Minh bạch (Transparency):**
   - Thông báo rõ cho học sinh/người đọc khi có sử dụng AI hỗ trợ tạo học liệu hoặc nghiên cứu (theo quy định đơn vị).
5. **Khả năng tiếp cận & Phân hóa (Accessibility & Differentiation):**
   - AI giúp nhanh chóng điều chỉnh mức độ đọc (reading levels), dịch hỗ trợ đa ngôn ngữ, tạo audio (Audio Overview), mind map, ví dụ trực quan cho người học có nhu cầu khác nhau.

---

## 6. Điểm nhấn trọng tâm cho Gemini Certified Faculty (Đại học / Cao đẳng)

### B. Gemini Certified Faculty (Đại học / Cao đẳng)
- Thiết kế đề cương học phần (syllabus), câu hỏi thảo luận bậc cao, rubric đánh giá sâu, kịch bản tình huống (case study).
- Tăng hiệu suất **nghiên cứu học thuật** (tổng hợp tổng quan tài liệu với **Deep Research** & **NotebookLM**, phân tích có trích dẫn nguồn).
- Tích hợp AI vào thiết kế đánh giá **authentic assessment** (chống phụ thuộc sao chép, tập trung vào quy trình tư duy và phản biện).
- Chính sách liêm chính học thuật trong giáo dục đại học & bảo mật dữ liệu nghiên cứu/sinh viên.

> **Gợi ý prompt mẫu (PARTS) cho Giảng viên:**
> *"Act as an instructional designer in higher education (P). Draft a syllabus AI-use policy and one authentic assessment project (A) for second-year computer science undergraduates (R). Keep the tone clear, fair, and academic (T). Output as bulleted sections with: Allowed Uses, Prohibited Uses, Citation Rule, and Grading Rubric (S)."*

---

## 7. Checklist tư duy chọn đáp án đúng trong đề thi Google Gemini

Khi phân vân giữa 2 đáp án, Google thường ưu tiên phương án có tinh thần sau:
- Có **con người kiểm duyệt cuối cùng (human-in-the-loop)** và kiểm chứng chéo nguồn tin.
- Coi AI là **trợ lý/cộng tác viên**, không thay thế giáo viên hay việc tự suy nghĩ của học sinh.
- Đề cao **bảo vệ quyền riêng tư**, ưu tiên **Workspace for Education** và **không nhập PII**.
- Chọn công cụ **bám sát nguồn tài liệu** (**NotebookLM**) khi cần độ chính xác/trích dẫn theo file có sẵn.
- Chọn prompt **cụ thể, có cấu trúc (PARTS)** và **hỏi lặp nhiều lượt**.
- Khuyến khích **minh bạch, công bằng và liêm chính học thuật**.
