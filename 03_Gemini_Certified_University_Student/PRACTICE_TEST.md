# Bộ Đề Luyện Tập Mô Phỏng: Gemini Certified University Student (37 Câu + Giải Thích)

- **Phạm vi:** Ôn tập trọng tâm cho **Gemini Certified University Student** — nhấn mạnh tự học thông minh với NotebookLM/Audio Overview/Mind Map, Canvas, prompt PARTS, kiểm chứng trích dẫn thật và liêm chính học thuật.
- **Số câu:** 37 câu (sát độ dài đề thi thật).
- **Mục tiêu tự luyện:** Đạt từ **30/37 (~81%)** trở lên để qua ngưỡng chuẩn; hướng tới **≥ 33/37 (~89%)** cho an toàn.

> Mẹo: Bạn nên làm trực tiếp trên [QUIZ_INTERACTIVE.html](./QUIZ_INTERACTIVE.html) trước để tự chấm điểm mà không nhìn đáp án, sau đó quay lại file này để ôn giải thích chi tiết.

---

### Nhóm 1: Kiến thức nền tảng Generative AI & LLM (Câu 1–6)

**Câu 1.** Điểm khác biệt cốt lõi nhất giữa **Generative AI (GenAI)** và phần mềm truyền thống dựa trên quy tắc cố định (rule-based software) là gì?
- A. GenAI chỉ hoạt động được khi không có kết nối Internet.
- B. GenAI học các mẫu từ dữ liệu lớn để tạo ra nội dung mới (văn bản, ảnh, mã lệnh...), thay vì chỉ làm theo các luật cố định lập trình sẵn.
- C. GenAI luôn đảm bảo chính xác 100% vì nó không bao giờ đoán từ.
- D. GenAI chỉ dùng để tính toán số học trong bảng tính.
- **Đáp án:** **B** — *Giải thích:* GenAI sinh nội dung mới dựa trên patterns học từ dữ liệu huấn luyện.

**Câu 2.** Cách mô tả nào đúng nhất về cách **Large Language Model (LLM)** tạo ra câu trả lời?
- A. Tra cứu và sao chép nguyên văn một đoạn văn từ cơ sở dữ liệu tĩnh.
- B. Dự đoán tuần tự các từ/token tiếp theo có khả năng phù hợp nhất dựa trên ngữ cảnh đầu vào.
- C. Gửi toàn bộ câu hỏi cho nhân viên Google trả lời trực tiếp.
- D. Chỉ trả lời bằng dữ liệu số đã được gắn nhãn thủ công.
- **Đáp án:** **B** — *Giải thích:* LLM tạo câu trả lời theo xác suất chuỗi token phù hợp với ngữ cảnh, nên đôi khi có thể tạo ra thông tin nghe hợp lý nhưng sai sự thật (*hallucination*).

**Câu 3.** Hiện tượng AI tự tin đưa ra một mốc thời gian lịch sử hoặc bài báo khoa học **không hề tồn tại** được gọi là gì?
- A. Phishing
- B. Hallucination (Ảo giác AI)
- C. Caching
- D. Encryption
- **Đáp án:** **B** — *Giải thích:* *Hallucination* là khi AI bịa thông tin nghe rất thuyết phục nhưng sai hoặc không có thật.

**Câu 4.** Đúng hay Sai: Theo triết lý của Google for Education, mục tiêu của Gemini trong lớp học là **thay thế hoàn toàn vai trò của giáo viên** trong việc chấm điểm và định hướng học sinh.
- A. Đúng
- B. Sai
- **Đáp án:** **B (Sai)** — *Giải thích:* Triết lý cốt lõi là **augment, not replace** — AI hỗ trợ tăng hiệu suất và phân hóa học liệu, còn giáo viên giữ vai trò phán đoán sư phạm, kết nối con người và chịu trách nhiệm cuối cùng.

**Câu 5.** Một mô hình AI có thể hiểu và xử lý **cùng lúc văn bản, hình ảnh, tệp PDF và đoạn mã lệnh** được gọi là mô hình gì?
- A. Single-threaded
- B. Multimodal (Đa phương thức)
- C. Analog
- D. Static
- **Đáp án:** **B** — *Giải thích:* Khả năng *multimodal* cho phép Gemini nhận nhiều định dạng đầu vào để hỗ trợ giảng dạy và học tập.

**Câu 6.** Nguyên nhân phổ biến khiến đầu ra của AI xuất hiện **bias (thiên kiến)** là gì?
- A. Do người dùng gõ phím quá nhanh.
- B. Do màn hình máy tính độ phân giải thấp.
- C. Do dữ liệu huấn luyện có sẵn định kiến hoặc thiếu sự đa dạng góc nhìn.
- D. Do kết nối Wi-Fi chậm.
- **Đáp án:** **C** — *Giải thích:* Mô hình học từ dữ liệu thực tế; nếu dữ liệu mất cân bằng, kết quả có thể mang thiên kiến văn hóa, giới tính hoặc ngôn ngữ.

---

### Nhóm 2: Kỹ thuật viết Prompt & Khung PARTS (Câu 7–13)

**Câu 7.** Trong khung viết prompt **PARTS** của Google, các chữ cái lần lượt đại diện cho thành phần nào?
- A. Plan, Analyze, Review, Test, Submit
- B. Persona, Aim, Recipients, Theme, Structure
- C. Prompt, Answer, Repeat, Translate, Share
- D. Privacy, Accuracy, Reliability, Transparency, Safety
- **Đáp án:** **B** — *Giải thích:* **P**ersona (vai trò) – **A**im (mục tiêu) – **R**ecipients (đối tượng nhận) – **T**heme (giọng văn/phong cách/ràng buộc) – **S**tructure (định dạng đầu ra).

**Câu 8.** Một giáo viên viết prompt: *"Hãy soạn kế hoạch bài học về quang hợp."* Theo khung PARTS, prompt này đang thiếu những yếu tố quan trọng nào nhất để có đầu ra sát lớp học?
- A. Chỉ thiếu độ dài số từ.
- B. Thiếu Persona (vai trò/ngữ cảnh), Recipients (lớp/trình độ học sinh), Theme (giọng điệu/ràng buộc) và Structure (định dạng bảng/các phần mong muốn).
- C. Thiếu mật khẩu Google Drive.
- D. Prompt này đã tối ưu tuyệt đối, không cần sửa.
- **Đáp án:** **B** — *Giải thích:* Prompt quá chung chung; bổ sung đủ các yếu tố PARTS giúp AI tạo giáo án đúng cấp lớp, đúng định dạng và sát nhu cầu.

**Câu 9.** Trong câu prompt: *"Present the grading criteria as a 4-column Markdown table with headings: Criterion, Developing, Proficient, Exemplary"*, phần này thuộc thành phần nào của PARTS?
- A. Persona
- B. Recipients
- C. Structure
- D. Theme
- **Đáp án:** **C (Structure)** — *Giải thích:* Quy định hình thức trình bày đầu ra (bảng 4 cột, tiêu đề cụ thể) chính là **Structure**.

**Câu 10.** Khi kết quả trả lời đầu tiên của Gemini hơi dài và khó hiểu đối với học sinh lớp 6, chiến lược **tốt nhất** là gì?
- A. Xóa ngay tài khoản và ngừng dùng AI.
- B. Thực hiện **iterative prompting** (hỏi lặp): yêu cầu Gemini rút gọn từ vựng cho lớp 6, chia gạch đầu dòng và thêm 2 ví dụ thực tế.
- C. Dùng nguyên văn vì AI luôn hiểu rõ nhất trình độ học sinh.
- D. Đổi màu nền trình duyệt.
- **Đáp án:** **B** — *Giải thích:* *Iterative prompting* (tinh chỉnh qua nhiều lượt hỏi tiếp theo) là cách chuẩn để đạt đầu ra chính xác và phù hợp.

**Câu 11.** Một sinh viên muốn dùng Gemini để **tự kiểm tra mức độ hiểu bài** trước kỳ thi thay vì để AI giải hộ. Prompt nào hiệu quả nhất?
- A. "Viết cho tôi bài văn 1500 từ về chủ đề này để tôi nộp."
- B. "Đưa luôn đáp án đúng của toàn bộ 20 câu hỏi chương này."
- C. "Hãy đóng vai gia sư Socratic. Đặt cho tôi từng câu hỏi về chương Sinh thái học; chỉ sau khi tôi trả lời bạn mới nhận xét, gợi ý nếu sai, và không đưa đáp án ngay."
- D. "Tóm tắt chương này trong 1 câu."
- **Đáp án:** **C** — *Giải thích:* Phong cách *Socratic tutoring* buộc người học chủ động tư duy và nhớ bài sâu hơn.

**Câu 12.** Trong khung PARTS, cụm từ *"for first-year university students who have no prior coding experience"* thuộc thành phần nào?
- A. Aim
- B. Recipients
- C. Structure
- D. Theme
- **Đáp án:** **B (Recipients)** — *Giải thích:* Xác định đối tượng người học/người nhận giúp điều chỉnh độ khó và ngôn ngữ.

**Câu 13.** Cách cải thiện nào giúp giảm rủi ro câu trả lời chung chung khi nhờ Gemini thiết kế bài tập phân hóa (differentiation)?
- A. Gửi thêm thông tin ẩn danh về các mức độ đọc hiểu trong lớp, yêu cầu tạo 3 phiên bản (hỗ trợ, chuẩn, nâng cao) dưới dạng bảng so sánh.
- B. Chỉ gõ "tạo bài tập" thật nhiều lần cho đến khi ưng ý.
- C. Dán cả danh sách họ tên đầy đủ và hồ sơ kỷ luật của từng em vào tài khoản cá nhân.
- D. Yêu cầu Gemini không dùng định dạng nào cả.
- **Đáp án:** **A** — *Giải thích:* Cung cấp ngữ cảnh ẩn danh và cấu trúc đầu ra rõ ràng vừa hiệu quả sư phạm vừa an toàn quyền riêng tư.

---

### Nhóm 3: Chọn đúng công cụ Google AI (Câu 14–22)

**Câu 14.** Một giảng viên có 12 bài báo PDF và 2 bản ghi chép đề cương môn học, muốn AI trả lời câu hỏi và tóm tắt **chỉ bám sát các tài liệu này kèm trích dẫn rõ nguồn** để giảm tối đa hallucination. Công cụ nào phù hợp nhất?
- A. Google Calendar
- B. **NotebookLM**
- C. Google Drawings
- D. YouTube Music
- **Đáp án:** **B (NotebookLM)** — *Giải thích:* NotebookLM là trợ lý *source-grounded*, chỉ trả lời dựa trên nguồn tài liệu bạn tải lên và kèm trích dẫn nội tuyến.

**Câu 15.** Một sinh viên học hiệu quả hơn qua **thính giác** muốn biến tập PDF ghi chú bài giảng 40 trang thành một **đoạn hội thoại podcast 2 người dẫn** để nghe khi đi xe buýt. Nên dùng tính năng nào?
- A. Gmail Filters
- B. **Audio Overview** trong NotebookLM
- C. Conditional Formatting trong Sheets
- D. Google Trends
- **Đáp án:** **B (Audio Overview)** — *Giải thích:* Audio Overview trong NotebookLM chuyển đổi nguồn tài liệu đã tải lên thành cuộc đối thoại dạng podcast dễ nghe.

**Câu 16.** Tính năng nào trong NotebookLM giúp học sinh **nhìn thấy toàn bộ bức tranh trực quan về các chủ đề chính – phụ** của tài liệu nguồn và bấm vào từng nhánh để hỏi sâu hơn?
- A. Google Meet Captions
- B. **Mind Map**
- C. Undo Send
- D. Filter View
- **Đáp án:** **B (Mind Map)** — *Giải thích:* Mind Map tạo sơ đồ tư duy tương tác ngay từ tài liệu nguồn đã nạp vào NotebookLM.

**Câu 17.** Một giáo viên muốn có **một trợ lý Gemini tùy chỉnh dùng lại suốt năm học**, đã cài sẵn vai trò *"Chuyên gia kiểm tra giáo án theo chuẩn đầu ra, luôn trả về danh sách điểm mạnh và 3 gợi ý cải thiện"*. Nên tạo gì?
- A. Một **Gem** tùy chỉnh trong Gemini
- B. Một nhãn mới trong Gmail
- C. Một bộ lọc trong Sheets
- D. Một lịch hẹn trong Calendar
- **Đáp án:** **A (Gem)** — *Giải thích:* *Gems* lưu sẵn chỉ dẫn hệ thống, vai trò và giọng văn để tái sử dụng cho các tác vụ lặp lại.

**Câu 18.** Một sinh viên đang soạn bài luận dài và muốn **chỉnh sửa trực tiếp song song cùng Gemini** (bôi đen một đoạn để làm gọn, đổi giọng văn học thuật, cập nhật bản nháp ngay tại chỗ thay vì cuộn chat dài). Công cụ nào thiết kế đúng cho nhu cầu này?
- A. Google Forms
- B. **Gemini Canvas**
- C. Google Earth
- D. Google Keep
- **Đáp án:** **B (Gemini Canvas)** — *Giải thích:* Canvas là không gian cộng tác side-by-side để đồng soạn thảo và chỉnh sửa văn bản/code trực tiếp.

**Câu 19.** Một giảng viên cần thực hiện một đợt khảo sát thông tin **đa bước từ nhiều trang web khác nhau** rồi tổng hợp thành **một báo cáo nghiên cứu nền có cấu trúc**. Tính năng nào phù hợp nhất?
- A. **Deep Research**
- B. Google Slides Theme Editor
- C. Google Tasks
- D. Voice Typing
- **Đáp án:** **A (Deep Research)** — *Giải thích:* Deep Research tự động lập kế hoạch tìm kiếm nhiều vòng trên web và tổng hợp báo cáo chuyên sâu.

**Câu 20.** Giáo viên muốn viết nháp nhanh một email gửi phụ huynh thông báo lịch họp cuối kỳ ngay trong hộp thư đang mở. Cách tiện lợi nhất là dùng:
- A. **Gemini in Gmail** (tích hợp trong Google Workspace)
- B. Google Scholar
- C. Google My Maps
- D. Google Sheets Pivot Table
- **Đáp án:** **A** — *Giải thích:* Gemini tích hợp trực tiếp trong Workspace (Gmail, Docs, Slides, Sheets) giúp tiết kiệm thời gian ngay trong quy trình làm việc.

**Câu 21.** Khi nào **NotebookLM** có lợi thế rõ rệt hơn so với việc hỏi chung chung một chatbot AI trên web mở?
- A. Khi bạn muốn xem dự báo thời tiết ngày mai.
- B. Khi bạn muốn AI bám chặt vào bộ tài liệu khóa học/bài báo đã chọn lọc và có trích dẫn vị trí trong tài liệu.
- C. Khi bạn muốn đặt vé máy bay.
- D. Khi bạn muốn tạo bộ lọc email tự động.
- **Đáp án:** **B** — *Giải thích:* Lợi thế số 1 của NotebookLM là *source-grounding* + trích dẫn trực tiếp để kiểm chứng dễ dàng.

**Câu 22.** Chọn **ĐÚNG** về mối quan hệ giữa Gemini App và NotebookLM:
- A. NotebookLM thay thế hoàn toàn Google Drive.
- B. Gemini App phù hợp cho tác vụ sáng tạo/đa năng và hỏi đáp mở rộng, còn NotebookLM tối ưu cho tổng hợp và ôn tập bám sát bộ nguồn bạn tải lên.
- C. Gemini App không thể xử lý văn bản tiếng Việt hoặc tiếng Anh.
- D. NotebookLM không cho phép tải lên tệp PDF.
- **Đáp án:** **B** — *Giải thích:* Hai công cụ bổ trợ nhau rất tốt trong quy trình học tập và nghiên cứu.

---

### Nhóm 4: Bảo mật dữ liệu & Quyền riêng tư (Câu 23–28)

**Câu 23.** Khi giáo viên hoặc sinh viên sử dụng Gemini thông qua tài khoản **Google Workspace for Education** của nhà trường, cam kết bảo mật nào sau đây là **ĐÚNG**?
- A. Mọi prompt đều bị bán cho nhà quảng cáo.
- B. Dữ liệu prompt và nội dung tải lên **không được dùng để huấn luyện mô hình AI** của Google và **không bị nhân viên duyệt thủ công (human reviewers) đọc**.
- C. Mọi cuộc trò chuyện đều tự động đăng công khai lên Google Search.
- D. Quản trị viên không có quyền quản lý dịch vụ.
- **Đáp án:** **B** — *Giải thích:* Workspace for Education có cam kết bảo vệ dữ liệu cấp tổ chức: không train model từ dữ liệu người dùng, không human review, hỗ trợ tuân thủ FERPA/COPPA.

**Câu 24.** Điểm khác biệt quan trọng về quyền riêng tư giữa **tài khoản Google cá nhân** và **Google Workspace for Education** khi dùng Gemini là gì?
- A. Không có bất kỳ khác biệt nào.
- B. Tài khoản Workspace for Education có lớp bảo vệ dữ liệu tổ chức (không dùng huấn luyện mô hình, không human reviewers); tài khoản cá nhân áp dụng chính sách tiêu dùng khác nên không nên đưa dữ liệu nhạy cảm của trường/học sinh vào.
- C. Tài khoản cá nhân bảo mật cao hơn Workspace for Education.
- D. Workspace for Education chỉ lưu dữ liệu dưới dạng công khai.
- **Đáp án:** **B** — *Giải thích:* Đây là câu cực kỳ thường gặp — luôn ưu tiên tài khoản trường học và tránh đưa dữ liệu học sinh vào tài khoản cá nhân.

**Câu 25.** Giáo viên muốn nhờ Gemini (trên tài khoản cá nhân) gợi ý cách nhận xét mang tính xây dựng cho một bài luận còn yếu. Cách làm nào **an toàn quyền riêng tư nhất**?
- A. Dán nguyên cả họ tên học sinh, mã số, địa chỉ nhà, điểm các môn và bài luận lên.
- B. **Ẩn danh hóa (anonymize)** — xóa hết tên tuổi, mã số và thông tin nhận dạng cá nhân trước khi dán đoạn văn cần góp ý (hoặc dùng tài khoản Workspace for Education được trường cho phép).
- C. Đăng bài luận của học sinh lên diễn đàn công khai để hỏi ý kiến.
- D. Đính kèm ảnh chụp thẻ học sinh.
- **Đáp án:** **B** — *Giải thích:* Không bao giờ nhập PII (thông tin nhận dạng cá nhân) vào công cụ AI công cộng/cá nhân.

**Câu 26.** Những thông tin nào sau đây **TUYỆT ĐỐI KHÔNG** nên nhập vào một công cụ AI công cộng? *(Chọn phương án đầy đủ nhất)*
- A. Khái niệm khoa học cơ bản như vòng tuần hoàn nước.
- B. Yêu cầu lập dàn ý bài thuyết trình về năng lượng sạch.
- C. Họ tên đầy đủ học sinh kèm bảng điểm, hồ sơ y tế/kỷ luật, số định danh cá nhân và mật khẩu tài khoản.
- D. Yêu cầu gợi ý 5 câu hỏi khởi động đầu giờ.
- **Đáp án:** **C** — *Giải thích:* Mọi dữ liệu cá nhân nhạy cảm (PII) và thông tin xác thực đều phải được bảo vệ nghiêm ngặt.

**Câu 27.** Đúng hay Sai: Cam kết *"not used to train models"* và *"no human reviewers"* trên Google Workspace for Education giúp nhà trường hỗ trợ tuân thủ các chuẩn bảo mật giáo dục như **FERPA** và **COPPA**.
- A. Đúng
- B. Sai
- **Đáp án:** **A (Đúng)** — *Giải thích:* Đây là một trong những trụ cột tuân thủ pháp lý của Google Workspace for Education.

**Câu 28.** Một học sinh trung học muốn tải lên tài liệu học tập để ôn bài trên AI. Quy tắc an toàn số đúng nhất là:
- A. Dùng chung mật khẩu trường học với AI để AI tự đăng nhập hộ.
- B. Chỉ chia sẻ tài liệu học tập phù hợp, không đưa thông tin cá nhân của bản thân hay bạn học, và tuân thủ chính sách AI của nhà trường.
- C. Chụp ảnh căn cước của gia đình để AI dịch giúp.
- D. Luôn tắt mọi cảnh báo bảo mật trình duyệt.
- **Đáp án:** **B** — *Giải thích:* An toàn dữ liệu và tuân thủ quy định nhà trường là ưu tiên hàng đầu của track K-12 Student.

---

### Nhóm 5: Đạo đức AI, Kiểm chứng & Liêm chính học thuật (Câu 29–37)

**Câu 29.** Gemini vừa tạo ra một giáo án lịch sử kèm 5 số liệu thống kê và 3 trích dẫn sách tham khảo. Bước **bắt buộc** tiếp theo của giáo viên là gì?
- A. Gửi thẳng cho toàn bộ học sinh mà không cần đọc lại.
- B. **Kiểm chứng chéo (fact-check)** các số liệu và trích dẫn bằng nguồn uy tín/Google Search, rà soát độ phù hợp và tự chỉnh sửa trước khi sử dụng.
- C. Yêu cầu Gemini tự thề rằng thông tin đúng 100%.
- D. Đổi phông chữ sang in đậm để trông chuyên nghiệp hơn.
- **Đáp án:** **B** — *Giải thích:* AI có thể bịa nguồn trích dẫn (*hallucination*). Người dùng phải kiểm chứng bằng nguồn bên ngoài đáng tin cậy.

**Câu 30.** Tình huống nào sau đây thể hiện **vi phạm liêm chính học thuật (academic integrity)**?
- A. Dùng Gemini để giải thích lại định lý khó bằng ví dụ đời thường.
- B. Dùng NotebookLM tạo câu hỏi tự luyện từ slide bài giảng của thầy.
- C. Nhờ Gemini viết trọn bộ bài luận cuối kỳ rồi nộp nguyên văn như sản phẩm của chính mình khi môn học yêu cầu tự viết.
- D. Nhờ Gemini rà lỗi chính tả cho bản nháp do mình tự viết và khai báo minh bạch theo quy định lớp.
- **Đáp án:** **C** — *Giải thích:* Dùng AI làm thay và nộp như công sức cá nhân là gian lận/đạo văn.

**Câu 31.** Một giảng viên đại học muốn thiết kế bài đánh giá vừa cho phép sinh viên tiếp cận AI hiện đại, vừa **đảm bảo sinh viên thực sự hiểu và tư duy phản biện** (*authentic assessment*). Cách nào hiệu quả nhất?
- A. Cấm nói đến AI nhưng không đổi cách giao đề luận truyền thống.
- B. Thiết kế bài tập theo quy trình: yêu cầu sinh viên ghi chú quá trình tự lên ý tưởng, lưu lại nhật ký prompt (nếu được phép dùng AI), phản biện/kiểm chứng đầu ra của AI và bảo vệ lập luận bằng thuyết trình hoặc vấn đáp.
- C. Chấm điểm dựa trên độ dài bài viết càng dài càng cao.
- D. Giao đề mà AI trả lời đúng hoàn toàn trong 1 giây.
- **Đáp án:** **B** — *Giải thích:* Đánh giá quá trình, tư duy phản biện, kiểm chứng và minh bạch AI là hướng tiếp cận hiện đại của Faculty track.

**Câu 32.** Nếu học sinh phát hiện AI đưa ra **một quan điểm một chiều** về một vấn đề xã hội đang tranh luận, giáo viên nên hướng dẫn học sinh làm gì?
- A. Coi câu trả lời đó là chân lý duy nhất.
- B. Phân tích xem có **bias** hay thiếu góc nhìn không, đặt thêm câu hỏi yêu cầu trình bày nhiều lập trường khác nhau, rồi đối chiếu với các nguồn học thuật đa chiều.
- C. Xóa hết tài liệu trong Drive.
- D. Chỉ tin những câu trả lời hợp với ý mình.
- **Đáp án:** **B** — *Giải thích:* Rèn tư duy phản biện và nhận diện thiên kiến là kỹ năng trọng tâm khi học cùng AI.

**Câu 33.** Khi giáo viên sử dụng AI để hỗ trợ tạo học liệu minh họa hoặc câu hỏi thảo luận, nguyên tắc **transparency (minh bạch)** khuyến nghị điều gì?
- A. Phải giấu kín để không ai biết.
- B. Thông báo rõ ràng, phù hợp với chính sách của nhà trường/khoa khi có sử dụng AI hỗ trợ tạo nội dung và giải thích vai trò kiểm duyệt của giáo viên.
- C. Để AI tự đứng tên tác giả duy nhất cho chương trình học.
- D. Không cần quan tâm đến nguồn gốc dữ liệu.
- **Đáp án:** **B** — *Giải thích:* Minh bạch về việc sử dụng AI giúp xây dựng văn hóa tin cậy và làm gương cho học sinh về liêm chính.

**Câu 34.** Cách ứng dụng nào sau đây thể hiện tốt nhất vai trò **hỗ trợ khả năng tiếp cận & phân hóa học tập (accessibility & differentiation)** của Gemini và NotebookLM?
- A. Chỉ giao duy nhất 1 bản tài liệu chữ dày đặc cho mọi học sinh.
- B. Điều chỉnh độ khó từ vựng theo nhiều mức đọc hiểu, tạo bảng thuật ngữ song ngữ hỗ trợ học sinh đa ngôn ngữ, kèm **Audio Overview** hoặc **Mind Map** cho các phong cách học khác nhau.
- C. Ngừng giao tiếp trực tiếp với học sinh cần hỗ trợ.
- D. Giảm tiêu chuẩn hiểu bài đối với tất cả mọi người.
- **Đáp án:** **B** — *Giải thích:* AI mở rộng khả năng tiếp cận đa dạng (đọc, nghe, trực quan, đa ngôn ngữ) mà vẫn giữ nguyên mục tiêu học tập.

**Câu 35.** Một giáo viên nhận thấy học sinh đang **dùng Gemini để chép đáp án bài tập về nhà** thay vì tự làm. Giải pháp sư phạm bền vững nhất là:
- A. Trừng phạt ngay mà không giải thích gì về cách dùng AI đúng.
- B. Bỏ luôn mọi bài tập thực hành.
- C. Thảo luận rõ quy định liêm chính AI của lớp, hướng dẫn học sinh dùng AI như *bạn học / gia sư gợi mở* (ví dụ prompt giải thích từng bước), và lồng ghép các câu hỏi kiểm tra quá trình suy nghĩ.
- D. Khuyến khích cả lớp sao chép AI để cho nhanh.
- **Đáp án:** **C** — *Giải thích:* Giáo dục cách sử dụng có trách nhiệm kết hợp thiết kế bài tập hợp lý hiệu quả hơn hẳn so với cấm đoán cực đoan.

**Câu 36.** Một sinh viên đại học dùng Gemini để hỗ trợ tổng hợp ý tưởng cho bài nghiên cứu. Sinh viên muốn **tránh trích dẫn nguồn ma (fake citations)**. Quy trình đúng nhất là:
- A. Tin mọi danh sách tài liệu tham khảo do AI xuất ra.
- B. Tìm, mở đọc và xác minh từng bài báo thật qua **Google Scholar** / thư viện trường; chỉ trích dẫn nguồn mình đã trực tiếp kiểm tra; hoặc nạp chính các PDF thật vào **NotebookLM** để trích xuất có đối chiếu.
- C. Tự bịa thêm năm xuất bản cho hợp lý.
- D. Hỏi lại AI "có chắc không?" là đủ.
- **Đáp án:** **B** — *Giải thích:* Nguồn trích dẫn học thuật luôn phải được mở và đối chiếu trực tiếp từ bài gốc.

**Câu 37.** Ai là người **chịu trách nhiệm cuối cùng** về tính chính xác, phù hợp và đạo đức của một bài giảng, đề thi hoặc bài nộp có sử dụng Gemini hỗ trợ?
- A. Mô hình AI Gemini.
- B. **Chính con người sử dụng** (giáo viên / giảng viên / sinh viên) đã duyệt và sử dụng nội dung đó.
- C. Nhà sản xuất màn hình máy tính.
- D. Trình duyệt Chrome.
- **Đáp án:** **B** — *Giải thích:* *Human-in-the-loop* & trách nhiệm giải trình luôn thuộc về con người.
