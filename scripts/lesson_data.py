# -*- coding: utf-8 -*-
"""
Structured bilingual lesson script, chapters, and native en-US keyword glossary
for the Gemini Certified Educator (en-US) visual masterclass video.

Each beat has:
  - id: unique beat id
  - chapter_idx: 0..6
  - scene: visual renderer key
  - step_index: progressive reveal step within that scene (0, 1, 2...)
  - segs: list of tuples (lang, display_text[, speak_override])
          lang == 'vi' -> vi-VN-HoaiMyNeural
          lang == 'en' -> en-US-AvaNeural
  - highlight_terms: optional English terms highlighted on the slide
"""

CHAPTERS = [
    {
        "id": "intro",
        "code": "MỞ ĐẦU",
        "title": "Tổng quan kỳ thi & 6 Domain (37 câu)",
        "accent": "#1a73e8",
        "accent_soft": "#e8f0fe",
        "subtitle": "Cấu trúc đề en-US · Mục tiêu ≥ 33/37 (89%)",
    },
    {
        "id": "d1",
        "code": "BƯỚC 1/6",
        "title": "Domain 1: Nền tảng GenAI & Giới hạn",
        "accent": "#1a73e8",
        "accent_soft": "#e8f0fe",
        "subtitle": "6 câu · Token prediction, Multimodal, Hallucination & Bias",
    },
    {
        "id": "d2",
        "code": "BƯỚC 2/6",
        "title": "Domain 2: Prompting & Khung PARTS",
        "accent": "#7c3aed",
        "accent_soft": "#f3e8ff",
        "subtitle": "7 câu · PARTS, Iterative prompting & Socratic tutoring",
    },
    {
        "id": "d3",
        "code": "BƯỚC 3/6",
        "title": "Domain 3: Chọn đúng công cụ Google AI",
        "accent": "#0891b2",
        "accent_soft": "#ecfeff",
        "subtitle": "8 câu · Gemini App, Gems, Canvas & Deep Research",
    },
    {
        "id": "d4",
        "code": "BƯỚC 4/6",
        "title": "Domain 4: NotebookLM (Bám sát nguồn)",
        "accent": "#137333",
        "accent_soft": "#e6f4ea",
        "subtitle": "6 câu · Source-grounded, Citations, Audio Overview & Mind Map",
    },
    {
        "id": "d5",
        "code": "BƯỚC 5/6",
        "title": "Domain 5: Bảo mật dữ liệu & Workspace",
        "accent": "#b06000",
        "accent_soft": "#fef7e0",
        "subtitle": "5 câu · Workspace for Education, FERPA/COPPA & PII",
    },
    {
        "id": "d6",
        "code": "BƯỚC 6/6",
        "title": "Domain 6: Đạo đức AI & 4 Bẫy cần loại ngay",
        "accent": "#c5221f",
        "accent_soft": "#fce8e6",
        "subtitle": "5 câu · Human-in-the-loop, Academic Integrity & Chiến lược thi",
    },
]

# Keywords for interactive pronunciation glossary on videos.html
# Audio clips generated natively using en-US-AvaNeural
KEYWORDS = [
    {"slug": "generative-ai", "term": "Generative AI", "speak": "Generative A. I.", "ipa": "/ˈdʒen.ə.rə.tɪv eɪˈaɪ/", "vi": "Trí tuệ nhân tạo tạo sinh — tạo nội dung mới từ mẫu dữ liệu lớn", "domain": "D1", "beat_id": "d1_1"},
    {"slug": "token-prediction", "term": "Token prediction", "speak": "Token prediction", "ipa": "/ˈtoʊ.kən prɪˈdɪk.ʃən/", "vi": "Dự đoán từ/token tiếp theo dựa trên ngữ cảnh", "domain": "D1", "beat_id": "d1_2"},
    {"slug": "multimodal", "term": "Multimodal AI", "speak": "Multimodal A. I.", "ipa": "/ˌmʌl.tiˈmoʊ.dəl eɪˈaɪ/", "vi": "Xử lý đồng thời chữ, ảnh, PDF, âm thanh, video, code", "domain": "D1", "beat_id": "d1_3"},
    {"slug": "hallucination", "term": "Hallucination", "speak": "Hallucination", "ipa": "/həˌluː.sɪˈneɪ.ʃən/", "vi": "Ảo giác AI — bịa thông tin/trích dẫn nghe hợp lý nhưng sai", "domain": "D1", "beat_id": "d1_4"},
    {"slug": "bias", "term": "Bias", "speak": "Bias", "ipa": "/ˈbaɪ.əs/", "vi": "Thiên kiến từ dữ liệu huấn luyện mất cân bằng", "domain": "D1", "beat_id": "d1_4"},
    {"slug": "augment-not-replace", "term": "Augment, not replace", "speak": "Augment, not replace", "ipa": "/ɔːɡˈment nɑːt rɪˈpleɪs/", "vi": "Hỗ trợ/khuếch đại năng lực, không thay thế giáo viên", "domain": "D1", "beat_id": "d1_5"},
    {"slug": "parts", "term": "PARTS", "speak": "PARTS", "ipa": "/pɑːrts/", "vi": "Khung prompt: Persona – Aim – Recipients – Theme – Structure", "domain": "D2", "beat_id": "d2_2"},
    {"slug": "persona", "term": "Persona", "speak": "Persona", "ipa": "/pərˈsoʊ.nə/", "vi": "Vai trò của bạn hoặc vai trò bạn gán cho AI", "domain": "D2", "beat_id": "d2_2"},
    {"slug": "recipients", "term": "Recipients", "speak": "Recipients", "ipa": "/rɪˈsɪp.i.ənts/", "vi": "Đối tượng người học (lớp, trình độ đọc, ESL...)", "domain": "D2", "beat_id": "d2_2"},
    {"slug": "iterative-prompting", "term": "Iterative prompting", "speak": "Iterative prompting", "ipa": "/ˈɪt.ər.ə.tɪv ˈprɑːmp.tɪŋ/", "vi": "Hỏi lặp nhiều lượt trong cùng hội thoại để tinh chỉnh", "domain": "D2", "beat_id": "d2_4"},
    {"slug": "socratic-tutor", "term": "Socratic tutor", "speak": "Socratic tutor", "ipa": "/soʊˈkræt.ɪk ˈtuː.tər/", "vi": "Gia sư hỏi gợi mở từng bước thay vì đưa đáp án ngay", "domain": "D2", "beat_id": "d2_5"},
    {"slug": "gems", "term": "Gems", "speak": "Gems", "ipa": "/dʒemz/", "vi": "Trợ lý Gemini tùy chỉnh lưu sẵn hướng dẫn dùng lặp lại", "domain": "D3", "beat_id": "d3_2"},
    {"slug": "gemini-canvas", "term": "Gemini Canvas", "speak": "Gemini Canvas", "ipa": "/ˈdʒem.ɪ.naɪ ˈkæn.vəs/", "vi": "Không gian chia đôi màn hình sửa văn bản/code song song", "domain": "D3", "beat_id": "d3_3"},
    {"slug": "deep-research", "term": "Deep Research", "speak": "Deep Research", "ipa": "/diːp rɪˈsɜːrtʃ/", "vi": "Nghiên cứu web nhiều bước, tổng hợp báo cáo có nguồn", "domain": "D3", "beat_id": "d3_4"},
    {"slug": "differentiation", "term": "Differentiation", "speak": "Differentiation", "ipa": "/ˌdɪf.ə.ren.ʃiˈeɪ.ʃən/", "vi": "Phân hóa học liệu (3 mức: hỗ trợ / chuẩn / nâng cao)", "domain": "D3", "beat_id": "d3_5"},
    {"slug": "notebooklm", "term": "NotebookLM", "speak": "Notebook L M", "ipa": "/ˈnoʊt.bʊk ˌelˈem/", "vi": "Trợ lý nghiên cứu & ôn tập bám sát tài liệu tải lên", "domain": "D4", "beat_id": "d4_1"},
    {"slug": "source-grounded", "term": "Source-grounded", "speak": "Source-grounded", "ipa": "/sɔːrs ˈɡraʊn.dɪd/", "vi": "Trả lời bám sát đúng nguồn tài liệu người dùng cung cấp", "domain": "D4", "beat_id": "d4_1"},
    {"slug": "inline-citations", "term": "Inline citations", "speak": "Inline citations", "ipa": "/ˈɪn.laɪn saɪˈteɪ.ʃənz/", "vi": "Trích dẫn nội tuyến bấm để đối chiếu đoạn gốc", "domain": "D4", "beat_id": "d4_2"},
    {"slug": "audio-overview", "term": "Audio Overview", "speak": "Audio Overview", "ipa": "/ˈɔː.di.oʊ ˈoʊ.vər.vjuː/", "vi": "Podcast đối thoại 2 người dẫn tạo từ tài liệu tải lên", "domain": "D4", "beat_id": "d4_3"},
    {"slug": "mind-map", "term": "Mind Map", "speak": "Mind Map", "ipa": "/maɪnd mæp/", "vi": "Sơ đồ tư duy tương tác trực quan hóa cấu trúc tài liệu", "domain": "D4", "beat_id": "d4_4"},
    {"slug": "ferpa-coppa", "term": "FERPA & COPPA", "speak": "FERPA and COPPA", "ipa": "/ˈfɜːr.pə ænd ˈkɑː.pə/", "vi": "Quy chuẩn bảo vệ dữ liệu & quyền riêng tư học sinh tại Mỹ", "domain": "D5", "beat_id": "d5_1"},
    {"slug": "pii", "term": "PII", "speak": "P. I. I.", "ipa": "/ˌpiː aɪ ˈaɪ/", "vi": "Thông tin định danh cá nhân (họ tên, điểm, y tế, địa chỉ...)", "domain": "D5", "beat_id": "d5_2"},
    {"slug": "anonymize", "term": "Anonymize", "speak": "Anonymize", "ipa": "/əˈnɑː.nə.maɪz/", "vi": "Ẩn danh hóa dữ liệu trước khi đưa vào công cụ AI cá nhân", "domain": "D5", "beat_id": "d5_3"},
    {"slug": "human-in-the-loop", "term": "Human-in-the-loop", "speak": "Human in the loop", "ipa": "/ˈhjuː.mən ɪn ðə luːp/", "vi": "Con người kiểm duyệt cuối cùng và chịu trách nhiệm", "domain": "D6", "beat_id": "d6_1"},
    {"slug": "academic-integrity", "term": "Academic integrity", "speak": "Academic integrity", "ipa": "/ˌæk.əˈdem.ɪk ɪnˈteɡ.rə.ti/", "vi": "Liêm chính học thuật — dùng AI minh bạch, không đạo văn", "domain": "D6", "beat_id": "d6_2"},
    {"slug": "transparency", "term": "Transparency", "speak": "Transparency", "ipa": "/trænsˈpær.ən.si/", "vi": "Minh bạch thông báo khi có AI hỗ trợ tạo học liệu", "domain": "D6", "beat_id": "d6_2"},
]

# Full step-by-step narrated beats
BEATS = [
    # ---------- CHAPTER 0: INTRO ----------
    {
        "id": "intro_1",
        "chapter_idx": 0,
        "scene": "intro",
        "step_index": 0,
        "segs": [
            ("vi", "Chào mừng bạn đến với bài giảng trực quan ôn thi chứng chỉ"),
            ("en", "Gemini Certified Educator", "Gemini Certified Educator"),
            ("vi", "bằng tiếng Anh. Video này giải thích từng bước bằng tiếng Việt rõ ràng và đọc chuẩn từng từ khóa tiếng Anh để bạn nghe quen tai ngay trước khi vào phòng thi."),
        ],
    },
    {
        "id": "intro_2",
        "chapter_idx": 0,
        "scene": "intro",
        "step_index": 1,
        "segs": [
            ("vi", "Đề thi chính thức gồm 37 câu hỏi, chia đều vào 6 nhóm kiến thức gọi là"),
            ("en", "domains", "domains"),
            ("vi", "từ D1 đến D6. Trọng tâm là các tính năng miễn phí của"),
            ("en", "Gemini", "Gemini"),
            ("vi", "và"),
            ("en", "NotebookLM", "Notebook L M"),
            ("vi", "cùng nguyên tắc sử dụng trí tuệ nhân tạo có trách nhiệm."),
        ],
    },
    {
        "id": "intro_3",
        "chapter_idx": 0,
        "scene": "intro",
        "step_index": 2,
        "segs": [
            ("vi", "Ngưỡng đạt tham khảo là 80 phần trăm, tương đương 30 trên 37 câu. Tuy nhiên, mục tiêu an toàn của chúng ta là từ 33 trên 37 câu trở lên, tức 89 phần trăm, và làm trọn trong một phiên liên tục."),
            ("en", "Single sitting", "Single sitting"),
            ("vi", "Bây giờ, chúng ta đi từng bước một."),
        ],
    },

    # ---------- CHAPTER 1: D1 GENAI FOUNDATIONS ----------
    {
        "id": "d1_1",
        "chapter_idx": 1,
        "scene": "d1_foundations",
        "step_index": 0,
        "segs": [
            ("vi", "Bước 1, nhóm kiến thức D1 chiếm 6 câu. Đầu tiên, phân biệt"),
            ("en", "Generative AI", "Generative A. I."),
            ("vi", "với phần mềm quy tắc cố định"),
            ("en", "rule-based software", "rule-based software"),
            ("vi", "như bảng tính công thức. Trí tuệ nhân tạo tạo sinh học các mẫu thống kê từ dữ liệu lớn để tạo nội dung mới như văn bản, hình ảnh, giáo án hay mã lệnh."),
        ],
    },
    {
        "id": "d1_2",
        "chapter_idx": 1,
        "scene": "d1_foundations",
        "step_index": 1,
        "segs": [
            ("vi", "Tiếp theo, mô hình ngôn ngữ lớn"),
            ("en", "LLM", "L L M"),
            ("vi", "hoạt động như thế nào? Nó không sao chép nguyên văn từ bách khoa toàn thư. Nó thực hiện cơ chế"),
            ("en", "token prediction", "token prediction"),
            ("vi", "tức dự đoán từ tiếp theo có xác suất cao nhất dựa trên ngữ cảnh bạn nhập vào."),
        ],
    },
    {
        "id": "d1_3",
        "chapter_idx": 1,
        "scene": "d1_foundations",
        "step_index": 2,
        "segs": [
            ("vi", "Vì vậy, khi bạn tải lên cùng lúc một bức ảnh sơ đồ thí nghiệm, một tệp PDF và đặt câu hỏi bằng chữ, khả năng hiểu đồng thời nhiều dạng dữ liệu đó gọi là"),
            ("en", "Multimodal AI", "Multimodal A. I."),
            ("vi", "hoặc"),
            ("en", "multimodality", "multimodality"),
        ],
    },
    {
        "id": "d1_4",
        "chapter_idx": 1,
        "scene": "d1_limits",
        "step_index": 0,
        "segs": [
            ("vi", "Vì dự đoán theo xác suất, mô hình"),
            ("en", "AI", "A. I."),
            ("vi", "có hai giới hạn lớn hay ra thi. Thứ nhất là"),
            ("en", "Hallucination", "Hallucination"),
            ("vi", "tức ảo giác"),
            ("en", "AI", "A. I."),
            ("vi", ": tự bịa ra số liệu, ngày tháng hoặc trích dẫn nghe rất tự tin nhưng không hề có thật. Thứ hai là"),
            ("en", "Bias", "Bias"),
            ("vi", "tức thiên kiến, xuất phát từ dữ liệu huấn luyện mất cân bằng hoặc thiếu đa dạng."),
        ],
    },
    {
        "id": "d1_5",
        "chapter_idx": 1,
        "scene": "d1_limits",
        "step_index": 1,
        "segs": [
            ("vi", "Và hãy thuộc lòng triết lý cốt lõi của Google cho giáo dục:"),
            ("en", "Augment, not replace", "Augment, not replace"),
            ("vi", "chỉ hỗ trợ, khuếch đại năng lực để tiết kiệm thời gian soạn bài, tuyệt đối không thay thế phán đoán sư phạm, sự đồng cảm và kết nối con người của giáo viên."),
        ],
    },

    # ---------- CHAPTER 2: D2 PROMPTING & PARTS ----------
    {
        "id": "d2_1",
        "chapter_idx": 2,
        "scene": "d2_parts",
        "step_index": 0,
        "segs": [
            ("vi", "Bước 2, nhóm D2 chiếm 7 câu về kỹ thuật viết câu lệnh. Nếu bạn chỉ gõ một câu mơ hồ như: hãy viết giáo án hoặc tạo tiêu chí chấm điểm cho bài văn, kết quả sẽ rất chung chung và khó dùng ngay trên lớp."),
        ],
    },
    {
        "id": "d2_2",
        "chapter_idx": 2,
        "scene": "d2_parts",
        "step_index": 1,
        "segs": [
            ("vi", "Hãy áp dụng khung 5 bước"),
            ("en", "PARTS", "PARTS"),
            ("vi", "Chữ P là"),
            ("en", "Persona", "Persona"),
            ("vi", "gán vai trò cụ thể. Chữ A là"),
            ("en", "Aim", "Aim"),
            ("vi", "nêu rõ hành động mục tiêu. Chữ R là"),
            ("en", "Recipients", "Recipients"),
            ("vi", "mô tả đối tượng học sinh như lớp, trình độ đọc hoặc học sinh ngoại ngữ."),
        ],
    },
    {
        "id": "d2_3",
        "chapter_idx": 2,
        "scene": "d2_parts",
        "step_index": 2,
        "segs": [
            ("vi", "Chữ T là"),
            ("en", "Theme", "Theme"),
            ("vi", "quy định giọng văn, độ dài và các ràng buộc. Cuối cùng chữ S là"),
            ("en", "Structure", "Structure"),
            ("vi", "tức định dạng đầu ra như bảng ba cột,"),
            ("en", "rubric", "rubric"),
            ("vi", "hay danh sách câu hỏi. Đề thi rất hay hỏi tách riêng đâu là"),
            ("en", "Recipients", "Recipients"),
            ("vi", "và đâu là"),
            ("en", "Structure", "Structure"),
            ("vi", "nên bạn hãy nhớ kỹ năm từ này."),
        ],
    },
    {
        "id": "d2_4",
        "chapter_idx": 2,
        "scene": "d2_iteration",
        "step_index": 0,
        "segs": [
            ("vi", "Đừng dừng ở câu trả lời đầu tiên. Kỹ thuật chuẩn là"),
            ("en", "Iterative prompting", "Iterative prompting"),
            ("vi", "tức hỏi lặp nhiều lượt ngay trong cùng một luồng hội thoại để giữ ngữ cảnh. Ví dụ lượt một tạo bản nháp, lượt hai yêu cầu rút gọn từ vựng cho dễ đọc hơn, lượt ba chuyển thành bảng chấm điểm."),
        ],
    },
    {
        "id": "d2_5",
        "chapter_idx": 2,
        "scene": "d2_iteration",
        "step_index": 1,
        "segs": [
            ("vi", "Một mẹo ăn điểm nữa là biến AI thành"),
            ("en", "Socratic tutor", "Socratic tutor"),
            ("vi", "Thay vì đưa ngay đáp án cuối cùng, hãy dặn trợ lý đặt từng câu hỏi gợi mở, chờ học sinh trả lời rồi đưa gợi ý nhỏ. Cách này rèn tư duy phản biện hiệu quả hơn nhiều."),
        ],
    },

    # ---------- CHAPTER 3: D3 GOOGLE AI TOOLS ----------
    {
        "id": "d3_1",
        "chapter_idx": 3,
        "scene": "d3_tools",
        "step_index": 0,
        "segs": [
            ("vi", "Bước 3, nhóm D3 chiếm nhiều câu nhất với 8 câu: chọn đúng công cụ miễn phí theo tình huống. Khi cần lên ý tưởng bài mở đầu, viết nháp bảng tiêu chí chấm điểm hoặc dịch thông báo chung cho phụ huynh đã ẩn danh, hãy chọn"),
            ("en", "Gemini app", "Gemini app"),
        ],
    },
    {
        "id": "d3_2",
        "chapter_idx": 3,
        "scene": "d3_tools",
        "step_index": 1,
        "segs": [
            ("vi", "Nếu bạn muốn một trợ lý thông minh tái sử dụng cả học kỳ với quy tắc cố định, mà không phải dán lại câu lệnh mỗi ngày, ví dụ huấn luyện viên an toàn phòng thí nghiệm, hãy chọn"),
            ("en", "Gems", "Gems"),
        ],
    },
    {
        "id": "d3_3",
        "chapter_idx": 3,
        "scene": "d3_tools",
        "step_index": 2,
        "segs": [
            ("vi", "Khi cần cùng công cụ chỉnh sửa trực tiếp từng đoạn trong một giáo án dài hoặc đoạn mã lệnh trên màn hình chia đôi song song, công cụ phù hợp nhất là"),
            ("en", "Gemini Canvas", "Gemini Canvas"),
        ],
    },
    {
        "id": "d3_4",
        "chapter_idx": 3,
        "scene": "d3_tools",
        "step_index": 3,
        "segs": [
            ("vi", "Còn khi tổ chuyên môn cần nghiên cứu web nhiều bước để tổng hợp nguồn học liệu mở kèm liên kết kiểm chứng thành báo cáo có cấu trúc, hãy chọn"),
            ("en", "Deep Research", "Deep Research"),
        ],
    },
    {
        "id": "d3_5",
        "chapter_idx": 3,
        "scene": "d3_diff",
        "step_index": 0,
        "segs": [
            ("vi", "Trong lớp học đa trình độ, một ứng dụng cực mạnh là"),
            ("en", "Differentiation", "Differentiation"),
            ("vi", "tức phân hóa học liệu thành ba mức: bản hỗ trợ có bảng từ vựng"),
            ("en", "scaffolded", "scaffolded"),
            ("vi", "bản chuẩn theo lớp"),
            ("en", "on-level", "on-level"),
            ("vi", "và bản mở rộng nâng cao"),
            ("en", "extension", "extension"),
            ("vi", "giúp cả học sinh đang học tiếng Anh"),
            ("en", "ESL", "E. S. L."),
            ("vi", "cũng theo kịp bài giảng."),
        ],
    },

    # ---------- CHAPTER 4: D4 NOTEBOOKLM ----------
    {
        "id": "d4_1",
        "chapter_idx": 4,
        "scene": "d4_notebooklm",
        "step_index": 0,
        "segs": [
            ("vi", "Bước 4, nhóm D4 chiếm 6 câu, gần như xoay quanh một ngôi sao duy nhất là"),
            ("en", "NotebookLM", "Notebook L M"),
            ("vi", "Khác với chatbot tìm trên web mở rộng, công cụ này hoạt động theo cơ chế"),
            ("en", "source-grounded", "source-grounded"),
            ("vi", "nghĩa là chỉ trả lời bám sát các tệp PDF, tài liệu, trang trình chiếu hay video bạn tải lên, giúp giảm tối đa ảo giác thông tin."),
        ],
    },
    {
        "id": "d4_2",
        "chapter_idx": 4,
        "scene": "d4_notebooklm",
        "step_index": 1,
        "segs": [
            ("vi", "Mỗi câu trả lời đều kèm"),
            ("en", "inline citations", "inline citations"),
            ("vi", "tức các số trích dẫn nội tuyến để bạn bấm xem lại đúng đoạn gốc. Mẹo nhỏ: dù độ tin cậy cao hơn nhiều, giáo viên vẫn cần đối chiếu để không bỏ sót ngữ cảnh quan trọng."),
        ],
    },
    {
        "id": "d4_3",
        "chapter_idx": 4,
        "scene": "d4_features",
        "step_index": 0,
        "segs": [
            ("vi", "Trong đề thi có ba tính năng nổi bật của công cụ này rất hay xuất hiện. Một là"),
            ("en", "Audio Overview", "Audio Overview"),
            ("vi", "biến tài liệu bài giảng khô khan thành bản podcast đối thoại giữa hai người dẫn, cực kỳ phù hợp cho học sinh học qua thính giác."),
        ],
    },
    {
        "id": "d4_4",
        "chapter_idx": 4,
        "scene": "d4_features",
        "step_index": 1,
        "segs": [
            ("vi", "Hai là"),
            ("en", "Mind Map", "Mind Map"),
            ("vi", "tạo sơ đồ tư duy tương tác để nhìn rõ liên kết giữa các khái niệm. Ba là tự động tạo"),
            ("en", "Study Guide", "Study Guide"),
            ("vi", "câu hỏi thường gặp"),
            ("en", "FAQ", "F. A. Q."),
            ("vi", "và bản tóm tắt sổ tay nhân sự chỉ từ bộ nguồn bạn đã nạp."),
        ],
    },

    # ---------- CHAPTER 5: D5 PRIVACY & WORKSPACE ----------
    {
        "id": "d5_1",
        "chapter_idx": 5,
        "scene": "d5_privacy",
        "step_index": 0,
        "segs": [
            ("vi", "Bước 5, nhóm D5 chiếm 5 câu về bảo mật dữ liệu. Hãy phân biệt thật rõ tài khoản trường học"),
            ("en", "Google Workspace for Education", "Google Workspace for Education"),
            ("vi", "Dữ liệu hội thoại ở đây không dùng để huấn luyện mô hình ngôn ngữ, không có nhân viên đọc duyệt thủ công, và được thiết kế hỗ trợ tuân thủ các quy định bảo vệ học sinh như"),
            ("en", "FERPA", "FERPA"),
            ("vi", "và"),
            ("en", "COPPA", "COPPA"),
        ],
    },
    {
        "id": "d5_2",
        "chapter_idx": 5,
        "scene": "d5_privacy",
        "step_index": 1,
        "segs": [
            ("vi", "Ngược lại, tài khoản cá nhân có chính sách dữ liệu khác. Quy tắc sống còn là tuyệt đối không bao giờ dán thông tin định danh cá nhân, viết tắt là"),
            ("en", "PII", "P. I. I."),
            ("vi", "như họ tên kèm điểm số, địa chỉ nhà, hồ sơ y tế, nhu cầu đặc biệt"),
            ("en", "IEP", "I. E. P."),
            ("vi", "hay mật khẩu học sinh vào công cụ cá nhân."),
        ],
    },
    {
        "id": "d5_3",
        "chapter_idx": 5,
        "scene": "d5_anonymize",
        "step_index": 0,
        "segs": [
            ("vi", "Nếu bạn ở nhà dùng tài khoản cá nhân để nhờ góp ý một đoạn bài làm, hãy luôn thực hiện bước"),
            ("en", "Anonymize", "Anonymize"),
            ("vi", "tức ẩn danh hóa toàn bộ dữ liệu trước khi gửi: xóa tên thật, xóa số điện thoại và thông tin nhạy cảm, chỉ giữ lại đoạn văn gắn nhãn chung như học sinh A."),
        ],
    },
    {
        "id": "d5_4",
        "chapter_idx": 5,
        "scene": "d5_anonymize",
        "step_index": 1,
        "segs": [
            ("vi", "Và nhớ một câu bẫy đúng sai quen thuộc: không bao giờ mặc định mọi tiện ích mở rộng trình duyệt miễn phí đều đạt chuẩn bảo mật của trường. Chỉ dùng công cụ đã được nhà trường phê duyệt."),
        ],
    },

    # ---------- CHAPTER 6: D6 ETHICS & 4 RED FLAGS ----------
    {
        "id": "d6_1",
        "chapter_idx": 6,
        "scene": "d6_ethics",
        "step_index": 0,
        "segs": [
            ("vi", "Bước cuối cùng, nhóm D6 chiếm 5 câu về trí tuệ nhân tạo có trách nhiệm. Từ khóa vàng số một là"),
            ("en", "Human-in-the-loop", "Human in the loop"),
            ("vi", "Công cụ chỉ tạo bản nháp; chính giáo viên luôn là người rà soát độ chính xác, tính công bằng, phù hợp sư phạm và chịu trách nhiệm cuối cùng."),
        ],
    },
    {
        "id": "d6_2",
        "chapter_idx": 6,
        "scene": "d6_ethics",
        "step_index": 1,
        "segs": [
            ("vi", "Khi gặp số liệu hay trích dẫn, đừng chỉ hỏi lại chatbot là bạn có chắc không. Hãy kiểm chứng chéo"),
            ("en", "cross-check", "cross-check"),
            ("vi", "với nguồn uy tín bên ngoài. Đồng thời thực hành minh bạch"),
            ("en", "Transparency", "Transparency"),
            ("vi", "và giữ vững liêm chính học thuật"),
            ("en", "Academic integrity", "Academic integrity"),
            ("vi", "bằng cách quy định rõ khi nào học sinh được dùng công cụ này để học hỏi."),
        ],
    },
    {
        "id": "d6_3",
        "chapter_idx": 6,
        "scene": "d6_traps",
        "step_index": 0,
        "segs": [
            ("vi", "Trước khi vào phòng thi, ghi nhớ bốn đáp án bẫy cứ gặp là loại ngay: một, dán dữ liệu cá nhân học sinh vào tài khoản cá nhân; hai, tin kết quả tuyệt đối và bỏ qua bước kiểm chứng; ba, giao công cụ chấm điểm cuối kỳ thay hẳn giáo viên; bốn, để nó làm hộ toàn bộ bài tập cho học sinh."),
        ],
    },
    {
        "id": "d6_4",
        "chapter_idx": 6,
        "scene": "d6_final",
        "step_index": 0,
        "segs": [
            ("vi", "Chiến lược về đích của bạn rất rõ ràng: luyện đề thi thử tiếng Anh đạt từ 33 trên 37 câu, rà kỹ các từ khóa in hoa như"),
            ("en", "BEST, MOST, FIRST, NOT", "BEST, MOST, FIRST, NOT"),
            ("vi", "và yêu cầu chọn hai đáp án"),
            ("en", "Select TWO", "Select TWO"),
            ("vi", "Chúc bạn ôn tập hiệu quả và tự tin vượt qua kỳ thi"),
            ("en", "Gemini Certified Educator", "Gemini Certified Educator"),
            ("vi", "ngay lần đầu tiên!"),
        ],
    },
]
