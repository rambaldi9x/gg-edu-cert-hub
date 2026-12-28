# Đáp Án & Phân Tích Bẫy Đề — Hard Trap Drill (EN–VI)

> [!WARNING]
> **Chỉ mở tệp này SAU KHI bạn đã tự hoàn thành và nộp bài trên [07_HARD_TRAP_DRILL_EN.html](./07_HARD_TRAP_DRILL_EN.html).**
> Tài liệu này sinh tự động trực tiếp từ ngân hàng câu hỏi gốc để đảm bảo khớp **100%** *(lưu ý: nếu bạn bật Shuffle Options trong HTML thì chữ cái A–E sẽ thay đổi ngẫu nhiên — hãy đối chiếu theo nội dung đáp án)*.

- **Tổng số câu:** **20 câu** (**8** Tình huống dài · **8** *Select all that apply* · **4** Bộ ghép công cụ = **16 cặp**)
- **Ngưỡng đạt khuyến nghị:** **≥ 16/20 (80%)**

---

## Phần A — Câu Tình Huống Dài (`BEST` / `MOST appropriate` / `FIRST` / `LEAST accurate` / `EXCEPT`)

### HT-SC-01 — D5. Data Privacy & Workspace for Edu · Single-Choice · `BEST`

**Question:** Late on Sunday evening, a high school teacher is logged into a personal consumer Gmail account on a home laptop because the school laptop charger stopped working. The teacher wants AI help drafting a calmer parent email addressing a student's repeated missed assignments, classroom outbursts, and newly approved accommodation plan (IEP). Which action is BEST?

- ✅ **A.** Strip all names, initials, student IDs, exact dates, school name, and unique identifying details—keeping only generic educational context—or wait to use the protected school Workspace for Education account.
- ⬜ **B.** Paste the raw notes into Gemini, adding a sentence telling the model not to save the conversation or use it for training.
- ⬜ **C.** Upload the student's PDF accommodation plan directly to Gemini on the personal account, then delete the chat immediately afterward so the data is never reviewed.
- ⬜ **D.** Keep the student's full name inside the prompt for clarity, but use a made-up alias for the parent's name before sending the message.

**Đáp án đúng:** **A**

- **EN Rationale:** A personal consumer account does not carry Google Workspace for Education enterprise protections. Removing all direct and indirect PII (or waiting for the managed school account) is the safest approach. Adding a prompt instruction asking the model 'not to store it' or deleting the chat afterward does not replace account-level privacy protections.
- **Giải thích VI:** Tài khoản cá nhân (Consumer Gmail) không có lớp bảo vệ cấp tổ chức như Workspace for Education. Cách an toàn nhất là loại bỏ toàn bộ thông tin định danh trực tiếp lẫn gián tiếp (tên, mã, ngày cụ thể, tên trường, chi tiết hiếm dễ suy ra học sinh) hoặc chờ dùng tài khoản trường.
- **⚠ Trap Alert:** Tempting trap: assuming a polite prompt ('do not save this') or deleting the chat afterward provides the same compliance protection as Workspace for Education.
- **Bẫy đề (VI):** Bẫy thường gặp: tưởng rằng dặn AI 'đừng lưu dữ liệu' hoặc xóa lịch sử chat ngay sau đó sẽ tạo ra mức bảo mật tương đương Workspace for Education.

---

### HT-SC-02 — D3. Gemini App, Gems & Productivity · Single-Choice · `MOST appropriate`

**Question:** A university lecturer teaches three sections of Introductory Physics across a 15-week semester. Students keep asking for quick answers instead of working through problem steps. The lecturer wants a reusable AI study coach that ALWAYS follows the same rules: ask one guiding question at a time, never reveal the final numeric solution on the first turn, encourage unit checks, and match the department's supportive tone—without re-pasting instructions every time a new chat starts. Which tool is MOST appropriate?

- ⬜ **A.** A Deep Research prompt saved in a Google Doc for students to copy each week.
- ✅ **B.** A custom Gem configured with persistent system instructions defining the Socratic rules, unit-check habit, and tone.
- ⬜ **C.** A single NotebookLM Audio Overview summarizing the entire semester's problem sets.
- ⬜ **D.** A standard Gemini chat thread started fresh by each student using only the course title.

**Đáp án đúng:** **B**

- **EN Rationale:** Gems are specifically built for reusable, rule-bound AI assistants with persistent instructions (persona, pedagogical constraints, formatting, tone). That eliminates repeated copy-pasting and keeps coaching behavior consistent across sessions.
- **Giải thích VI:** Gems được thiết kế cho trợ lý AI tái sử dụng với hướng dẫn hệ thống cố định (vai trò, quy tắc sư phạm Socrates, giọng điệu), tránh phải dán lại prompt mỗi lần mở phiên mới.
- **⚠ Trap Alert:** Tempting trap: confusing a static saved prompt doc or Deep Research with a persistent, rule-following assistant (Gem).
- **Bẫy đề (VI):** Bẫy thường gặp: nhầm giữa việc lưu prompt thủ công / Deep Research với công cụ tạo trợ lý cố định quy tắc (Gem).

---

### HT-SC-03 — D1. GenAI Foundations & Limitations · Single-Choice · `LEAST accurate`

**Question:** During a faculty workshop introducing generative AI, four colleagues share explanations of how large language models (LLMs) produce responses. Which colleague's statement is LEAST accurate?

- ⬜ **A.** LLMs generate output probabilistically by predicting likely sequences of tokens based on patterns learned during training.
- ⬜ **B.** Even fluent, confident phrasing from an LLM can contain fabricated citations or incorrect dates—commonly called hallucinations.
- ⬜ **C.** Because training data reflects human-written content, LLM outputs can reproduce cultural, historical, or language biases unless reviewed carefully.
- ✅ **D.** When an LLM cites a specific journal article with a DOI, it is retrieving and verifying that exact paper from a live peer-reviewed database before printing the sentence.

**Đáp án đúng:** **D**

- **EN Rationale:** Standard LLM text generation predicts plausible token sequences—it does NOT automatically retrieve and verify every citation against a live peer-reviewed database unless explicitly grounded via connected search/source tools (and even then, educators must verify the cited source).
- **Giải thích VI:** LLM tiêu chuẩn sinh văn bản bằng xác suất dự đoán chuỗi token chứ KHÔNG tự động tra cứu và xác thực từng DOI trên cơ sở dữ liệu bình duyệt trực tuyến trước khi viết câu.
- **⚠ Trap Alert:** Tempting trap: assuming polished academic formatting (Author, Year, DOI) implies real-time database verification.
- **Bẫy đề (VI):** Bẫy thường gặp: thấy AI viết trích dẫn rất đẹp mắt (Tác giả, Năm, DOI) nên tưởng mô hình đã kiểm chứng thật từ kho học thuật.

---

### HT-SC-04 — D2. Prompting & Iteration (PARTS) · Single-Choice · `FIRST`

**Question:** A middle school science teacher asks Gemini: 'Create a lesson plan about cellular respiration.' The output is well-organized but far too abstract for 7th graders, uses dense college-level jargon, and offers no scaffolds for English Language Learners (ELLs). What should the teacher do FIRST?

- ⬜ **A.** Switch to another AI tool immediately because Gemini cannot simplify science vocabulary for middle schoolers.
- ⬜ **B.** Print the lesson plan as-is and ask students to translate unfamiliar terms at home using an online dictionary.
- ⬜ **C.** Shorten the prompt to 'Cellular respiration easy' so the model uses simpler logic.
- ✅ **D.** Use iterative prompting in the same conversation to specify the missing context—grade level, ELL language supports, concrete analogies, reading level, and desired output structure.

**Đáp án đúng:** **D**

- **EN Rationale:** The initial prompt lacked Recipients (7th graders, ELL needs) and clear Aim/Structure constraints. Refining iteratively in the same thread with specific context (grade level, language scaffolds, reading level, format) is the fastest, most effective next step.
- **Giải thích VI:** Prompt ban đầu thiếu đối tượng người học (Recipients: lớp 7, học sinh ELL) và ràng buộc độ khó/định dạng. Bước đầu tiên đúng chuẩn là hỏi lặp (iterative prompting) ngay trong cùng hội thoại để bổ sung rõ bối cảnh.
- **⚠ Trap Alert:** Tempting trap: assuming a generic first draft means the AI tool failed—or shortening the prompt instead of adding concrete audience constraints.
- **Bẫy đề (VI):** Bẫy thường gặp: nghĩ kết quả chung chung là do công cụ kém rồi đổi tool, hoặc rút ngắn prompt khiến kết quả càng mơ hồ.

---

### HT-SC-05 — D6. Responsible AI & Academic Integrity · Single-Choice · `MOST appropriate`

**Question:** An English teacher receives a polished essay from a student whose earlier in-class writing was much simpler. A free third-party 'AI detector' website flags the essay as '84% AI-generated.' No process history or drafts were collected. Which response is MOST appropriate?

- ⬜ **A.** Assign an automatic zero immediately and record an academic dishonesty violation solely based on the 84% detector score.
- ⬜ **B.** Paste the student's full name and essay into a consumer chatbot to ask the AI whether it wrote the text itself.
- ✅ **C.** Treat the detector score as inconclusive, hold a calm formative conference asking the student to explain their thesis and reasoning, and improve future assignments to include drafts, reflection, or process checkpoints.
- ⬜ **D.** Ignore the concern completely and grade the essay higher than usual to reward the sudden improvement.

**Đáp án đúng:** **C**

- **EN Rationale:** AI detectors produce both false positives (especially for multilingual writers or formal prose) and false negatives, and chatbots cannot reliably verify their own authorship. Responsible educator practice pairs dialogue/process verification with better assignment design.
- **Giải thích VI:** Công cụ phát hiện AI có tỷ lệ báo nhầm (đặc biệt với học sinh không phải bản ngữ tiếng Anh) và chatbot cũng không thể tự chứng minh bài viết có phải do mình tạo ra hay không. Cách xử lý chuẩn sư phạm là trao đổi trực tiếp và thiết kế lại bài tập có mốc quy trình/bản nháp.
- **⚠ Trap Alert:** Tempting trap: treating an exact percentage ('84% AI-generated') as objective, courtroom-grade proof.
- **Bẫy đề (VI):** Bẫy thường gặp: tin con số phần trăm ('84% AI') là bằng chứng tuyệt đối để chấm 0 điểm ngay.

---

### HT-SC-06 — D4. NotebookLM (Source-Grounded AI) · Single-Choice · `EXCEPT`

**Question:** A department chair uploads six local policy documents and two older slide decks into NotebookLM to help new teachers prepare for onboarding. All of the following are accurate statements about NotebookLM's source-grounded approach EXCEPT which one?

- ✅ **A.** It automatically verifies whether statements inside the uploaded older slide decks are still legally accurate according to external government websites.
- ⬜ **B.** Responses include clickable inline citations pointing back to exact passages inside the uploaded sources.
- ⬜ **C.** It significantly reduces unsupported hallucinations compared to open-ended prompts without source documents.
- ⬜ **D.** Educators can generate structured study guides, FAQs, Briefing Docs, or Audio Overviews derived from those uploaded materials.

**Đáp án đúng:** **A**

- **EN Rationale:** Source-grounding means NotebookLM stays faithful to the uploaded sources—if an uploaded slide deck contains outdated or inaccurate policy rules, NotebookLM cannot automatically audit it against external live legislation. Human curation of accurate sources remains essential.
- **Giải thích VI:** Source-grounding nghĩa là bám sát tài liệu được tải lên. Nếu slide cũ có quy định lỗi thời hoặc sai lệch, NotebookLM không tự kiểm chứng ngược lại với văn bản luật bên ngoài — giáo viên vẫn phải chọn lọc và kiểm duyệt nguồn.
- **⚠ Trap Alert:** Tempting trap: equating 'grounded in your sources' with 'independently fact-checked against reality.'
- **Bẫy đề (VI):** Bẫy thường gặp: nhầm 'bám sát tài liệu tải lên' với 'đã kiểm chứng đúng sai với thực tế bên ngoài'.

---

### HT-SC-07 — D3. Gemini App, Gems & Productivity · Single-Choice · `BEST`

**Question:** An instructional coach needs to prepare a briefing for school leadership comparing recent evidence-based approaches to formative math assessment published across multiple education websites and research summaries over the past two years. The coach does NOT yet have a curated folder of PDFs and wants a multi-step synthesized report with web source links before drafting slides. Which tool is BEST to start with?

- ⬜ **A.** NotebookLM Audio Overview created from an empty notebook.
- ✅ **B.** Deep Research in Gemini to conduct multi-step web browsing and compile a structured, source-linked research overview.
- ⬜ **C.** A Gem programmed solely to rewrite parent newsletters in a friendly tone.
- ⬜ **D.** Google Keep checklist reminders.

**Đáp án đúng:** **B**

- **EN Rationale:** When you do NOT yet have uploaded PDFs and need multi-step exploration across current web sources with links for verification, Deep Research is the ideal starting point. Later, you can verify and curate the strongest PDFs/links into NotebookLM for deep study.
- **Giải thích VI:** Khi chưa có sẵn tập PDF và cần AI quét web nhiều bước, tổng hợp thành báo cáo có liên kết nguồn để đối chiếu, Deep Research là lựa chọn tối ưu. Sau khi chọn lọc xong nguồn tin cậy mới đưa vào NotebookLM để học/khai thác sâu.
- **⚠ Trap Alert:** Tempting trap: choosing NotebookLM even though the scenario explicitly says the educator does NOT have curated documents yet.
- **Bẫy đề (VI):** Bẫy thường gặp: chọn NotebookLM theo thói quen dù đề bài nêu rõ chưa có sẵn tệp nguồn và cần khảo sát web nhiều bước.

---

### HT-SC-08 — D6. Responsible AI & Academic Integrity · Single-Choice · `BEST`

**Question:** A history teacher asks Gemini to suggest five influential scientists for a Grade 9 poster project. The list returns only male researchers from Western Europe and North America. What is the BEST pedagogical response?

- ⬜ **A.** Use the list directly because it represents the first answer the AI prioritized.
- ⬜ **B.** Ban AI from the classroom for the entire semester since the tool cannot produce balanced ideas.
- ✅ **C.** Critically review the output, iteratively prompt for broader geographic, gender, and historical representation, verify every suggested scientist independently, and briefly discuss with students how AI bias shows up in default suggestions.
- ⬜ **D.** Submit the original list to students as 'completely objective fact' generated by modern software.

**Đáp án đúng:** **C**

- **EN Rationale:** Default LLM responses can mirror historical representation gaps in training data. The best educator action combines human-in-the-loop correction, independent verification, and turning the moment into practical AI literacy for learners.
- **Giải thích VI:** Kết quả mặc định của LLM có thể phản ánh sự thiên lệch lịch sử trong dữ liệu huấn luyện. Phản ứng sư phạm tốt nhất là giáo viên rà soát, prompt lặp để mở rộng đa dạng nguồn, kiểm chứng độc lập từng nhân vật và biến đó thành bài học năng lực AI (AI literacy) cho học sinh.
- **⚠ Trap Alert:** Tempting trap: overreacting by banning AI entirely OR passively accepting the first default list as neutral.
- **Bẫy đề (VI):** Bẫy thường gặp: phản ứng cực đoan (cấm AI hoàn toàn) hoặc mặc định danh sách đầu tiên là khách quan.

---

## Phần B — *Select ALL That Apply* (Không báo trước số đáp án đúng)

### HT-SA-01 — D1. GenAI Foundations & Limitations · Select ALL (3 đáp án đúng)

**Question:** A colleague says, 'If I write a really polite, clear prompt in Gemini, the answer will basically be guaranteed accurate.' Which statements accurately explain why hallucinations or flawed outputs can STILL occur?

- ⬜ **A.** Saying 'please' and 'be 100% honest' completely eliminates fabrication inside neural networks.
- ✅ **B.** LLMs predict likely next tokens based on statistical patterns rather than reasoning from verified ground truth.
- ⬜ **C.** Free Gemini plans automatically pause generation whenever the model is unsure of a historical date.
- ✅ **D.** Outdated or incomplete information in training data can lead to stale facts or missing recent developments.
- ✅ **E.** Ambiguous prompts or missing source grounding encourage the model to fill gaps with plausible-sounding guesses.

**Đáp án đúng:** **B, D, E**

- **EN Rationale:** Statistical token prediction, training data limitations, and ungrounded gap-filling are the core drivers of hallucinations. Polite phrasing cannot switch off probabilistic generation, and models do not reliably auto-pause when uncertain.
- **Giải thích VI:** Ba nguyên nhân cốt lõi gây hallucination là: dự đoán token theo xác suất, dữ liệu huấn luyện có giới hạn/lỗi thời, và việc AI tự lấp chỗ trống khi thiếu nguồn/bối cảnh. Câu nói lịch sự hay tự bảo AI 'trung thực 100%' không triệt tiêu được lỗi này.
- **⚠ Trap Alert:** Select-all trap: assuming politeness modifiers ('be 100% honest') or hidden self-checks prevent wrong answers.
- **Bẫy đề (VI):** Bẫy chọn nhiều: tưởng thêm câu 'hãy trung thực 100%' sẽ khóa được bịa đặt, hoặc tưởng AI tự dừng lại khi không chắc chắn.

---

### HT-SA-02 — D2. Prompting & Iteration (PARTS) · Select ALL (4 đáp án đúng)

**Question:** A teacher wants to build a strong PARTS-aligned prompt asking Gemini to create differentiated lab instructions on density for Grade 8 students. Which additions genuinely strengthen the prompt?

- ✅ **A.** Persona: 'Act as a Grade 8 physical science educator experienced with Universal Design for Learning (UDL).'
- ⬜ **B.** Vague Filler: 'Make it awesome, smart, and super long so nothing is left out.'
- ✅ **C.** Aim & Recipients: 'Create three tiered versions of a water-displacement density lab for emerging ELLs, on-level learners, and advanced students.'
- ✅ **D.** Theme / Tone: 'Use clear, encouraging, lab-safety-first language with short action verbs.'
- ✅ **E.** Structure: 'Format each tier as a numbered checklist with Materials, Safety Note, Steps, and a 2-question Exit Ticket table.'

**Đáp án đúng:** **A, C, D, E**

- **EN Rationale:** All four structured elements map cleanly to PARTS (Persona, Aim, Recipients, Theme/Tone, Structure). Adding vague adjectives like 'awesome' and 'super long' adds noise without actionable constraints.
- **Giải thích VI:** Cả 4 yếu tố đầu đều khớp chính xác khung PARTS (Persona, Aim, Recipients, Theme, Structure). Ngược lại, các tính từ mơ hồ như 'awesome', 'super long' chỉ làm prompt loãng và thiếu kiểm soát.
- **⚠ Trap Alert:** Select-all trap: some learners assume 'Select all' usually has only 2 or 3 answers—here 4 of 5 choices are genuinely strong!
- **Bẫy đề (VI):** Bẫy tâm lý Select-all: nhiều thí sinh quen mặc định chỉ có 2–3 đáp án đúng, nhưng ở câu này có tới 4/5 phương án đúng.

---

### HT-SA-03 — D3. Gemini App, Gems & Productivity · Select ALL (2 đáp án đúng)

**Question:** Which educator workflows specifically benefit from using Gemini Canvas (the side-by-side interactive editing workspace) instead of scrolling through a long standard chat thread?

- ⬜ **A.** Hosting private, HIPAA/FERPA-audited district student gradebooks permanently inside a personal Gmail account.
- ⬜ **B.** Generating a two-host podcast-style audio debate strictly from 12 uploaded PDF chapters.
- ✅ **C.** Iteratively revising a full lesson plan or rubric by highlighting specific paragraphs and refining just that section in place.
- ⬜ **D.** Replacing all teacher grading decisions without reviewing student submissions.
- ✅ **E.** Prototyping, previewing, and tweaking a simple interactive HTML/JavaScript quiz or classroom timer alongside the conversation.

**Đáp án đúng:** **C, E**

- **EN Rationale:** Canvas excels at co-editing structured documents (lesson plans, rubrics, handouts) and live code/interactive prototypes side by side. Permanent PII gradebooks never belong in consumer Gmail, and two-host audio over uploaded PDFs belongs to NotebookLM Audio Overview.
- **Giải thích VI:** Canvas tối ưu cho việc chỉnh sửa từng đoạn giáo án/rubric song song hoặc dựng và xem trước mã nguồn/bài tập tương tác HTML/JS. Lưu sổ điểm ở Gmail cá nhân vi phạm bảo mật, còn podcast 2 người dẫn từ PDF là tính năng Audio Overview của NotebookLM.
- **⚠ Trap Alert:** Select-all trap: Audio Overview sounds attractive and real—but it is a NotebookLM feature, NOT Gemini Canvas.
- **Bẫy đề (VI):** Bẫy chọn nhiều: Audio Overview là tính năng có thật nên rất dễ chọn nhầm, nhưng nó thuộc NotebookLM chứ không phải Canvas.

---

### HT-SA-04 — D4. NotebookLM (Source-Grounded AI) · Select ALL (3 đáp án đúng)

**Question:** Which statements accurately describe NotebookLM's core capabilities and boundaries when an educator uploads course readings, syllabus PDFs, and YouTube lecture links?

- ⬜ **A.** It permanently uses your private uploaded PDFs to train Google's public foundation models so all other users can quote them.
- ✅ **B.** It grounds answers in the uploaded notebook sources and provides inline citations linking back to exact excerpts.
- ✅ **C.** It can generate study aids such as FAQs, Study Guides, Briefing Docs, Mind Maps, and Audio Overviews from the selected sources.
- ⬜ **D.** It guarantees every external claim inside an outdated user-uploaded PDF is factually true without human verification.
- ✅ **E.** Educators can toggle which specific sources inside a notebook are active when asking a focused question.

**Đáp án đúng:** **B, C, E**

- **EN Rationale:** NotebookLM is built around source-grounded Q&A with clickable citations, active source filtering, and multimodal study formats (Audio Overview, Mind Map, Study Guide/FAQ/Briefing Doc). It does not share/train public models on private uploads, and it cannot magically validate inaccurate uploaded sources.
- **Giải thích VI:** NotebookLM nổi bật ở khả năng bám sát nguồn có trích dẫn nội tuyến, bật/tắt chọn lọc nguồn khi hỏi, và xuất tài liệu học tập (FAQ, Study Guide, Mind Map, Audio Overview). Nó không dùng PDF riêng tư để train mô hình công cộng và không tự sửa sự thật sai bên trong PDF nguồn.
- **⚠ Trap Alert:** Select-all trap: mixing one real privacy myth (training public models on private uploads) with one grounding myth (auto-verifying flawed PDFs).
- **Bẫy đề (VI):** Bẫy chọn nhiều: gài song song hai hiểu lầm phổ biến về quyền riêng tư (train public model) và giới hạn grounding.

---

### HT-SA-05 — D5. Data Privacy & Workspace for Edu · Select ALL (2 đáp án đúng)

**Question:** Which prompts are SAFE to enter directly into a personal consumer AI account WITHOUT further redaction or anonymization?

- ⬜ **A.** Review this paragraph written by 'Maria Gonzalez, DOB 04/12/2013, Room 204' describing her asthma emergency plan and suggest clearer wording.
- ✅ **B.** Draft three open-ended exit ticket questions on photosynthesis for a mixed-ability 6th grade science class.
- ⬜ **C.** Summarize these uploaded screenshots showing 10 students' names next to their mid-semester quiz scores and parent phone numbers.
- ⬜ **D.** Write a personalized recommendation letter mentioning 'Student #A4918, who was suspended twice last fall at Lincoln High School for truancy.'
- ✅ **E.** Create a generic rubric comparing Argumentative Essay claims, evidence, reasoning, and conventions on a 1–4 scale.

**Đáp án đúng:** **B, E**

- **EN Rationale:** Only completely generic instructional prompts (exit tickets, general rubrics) contain zero direct or indirect student PII. Even a student ID combined with school name and rare disciplinary facts can re-identify a student!
- **Giải thích VI:** Chỉ các prompt thuần học liệu chung (exit ticket, rubric tổng quát) mới thực sự an toàn trên tài khoản cá nhân. Ngay cả mã học sinh kết hợp tên trường và kỷ luật đặc thù cũng là thông tin định danh gián tiếp gây lộ danh tính.
- **⚠ Trap Alert:** Select-all trap: thinking 'Student #A4918' is anonymized even though pairing ID + school name + specific suspension dates easily re-identifies the student.
- **Bẫy đề (VI):** Bẫy chọn nhiều: tưởng thay tên bằng mã số (#A4918) là đủ ẩn danh, dù kèm tên trường và sự kiện kỷ luật hiếm vẫn có thể truy ngược ra học sinh.

---

### HT-SA-06 — D6. Responsible AI & Academic Integrity · Select ALL (3 đáp án đúng)

**Question:** A department allows students to use Gemini as a brainstorming and feedback partner during a semester research paper. Which classroom practices best uphold academic integrity and transparency?

- ✅ **A.** Define clearly in the assignment rubric which stages allow AI support (e.g., outlining, questioning ideas) and which must be original student work.
- ⬜ **B.** Tell students they can copy AI-generated paragraphs word-for-word as long as they change a few synonyms.
- ✅ **C.** Require students to include a brief AI Use Disclosure noting how they used AI and what claims they verified with primary sources.
- ✅ **D.** Grade students partially on process evidence (draft history, annotated sources, brief oral check-in) rather than only the polished final PDF.
- ⬜ **E.** Skip verifying student citations if the bibliography looks neatly formatted in APA style.

**Đáp án đúng:** **A, C, D**

- **EN Rationale:** Clear permitted-use boundaries, transparent AI disclosure, and process-based assessment directly strengthen academic integrity while preparing students for responsible real-world AI use. Synonym-swapping hides plagiarism, and clean APA formatting does not prove citations are real.
- **Giải thích VI:** Quy định rõ phạm vi được dùng AI, yêu cầu khai báo minh bạch cách dùng (AI Use Disclosure) và đánh giá cả quá trình (bản nháp, kiểm chứng nguồn) là chuẩn liêm chính học thuật hiện đại. Đổi từ đồng nghĩa vẫn là đạo văn, và định dạng APA đẹp vẫn có thể là trích dẫn ảo.
- **⚠ Trap Alert:** Select-all trap: synonym-swapping or neat formatting can look like 'editing effort' but actually violates academic integrity and verification.
- **Bẫy đề (VI):** Bẫy chọn nhiều: sửa vài từ đồng nghĩa không biến đoạn văn do AI viết thành tác phẩm gốc, và trích dẫn đẹp không đảm bảo nguồn có thật.

---

### HT-SA-07 — D3. Gemini App, Gems & Productivity · Select ALL (3 đáp án đúng)

**Question:** Which free Gemini and NotebookLM workflows genuinely support diverse learners (ESL/ELL, auditory learners, visual organizers, and students needing scaffolded reading levels)?

- ⬜ **A.** Publishing one single dense, jargon-heavy academic article to the entire class so every student experiences identical difficulty.
- ⬜ **B.** Using Gemini to auto-translate a parent announcement without ever having a fluent speaker or teacher glance over accuracy and cultural tone.
- ✅ **C.** Rewriting the same science article at multiple reading levels while preserving key vocabulary and definitions.
- ✅ **D.** Generating a NotebookLM Audio Overview so auditory learners can review uploaded unit notes by listening.
- ✅ **E.** Creating a NotebookLM Mind Map to visually show how major concepts inside uploaded readings connect.

**Đáp án đúng:** **C, D, E**

- **EN Rationale:** Tiered reading levels, Audio Overviews, and Mind Maps provide multimodal UDL access points. Uniform un-scaffolded difficulty ignores learner diversity, and unreviewed auto-translation risks errors or culturally insensitive phrasing.
- **Giải thích VI:** Điều chỉnh cấp độ đọc, Audio Overview (học qua nghe) và Mind Map (trực quan hóa liên kết khái niệm) đều là hỗ trợ đa phương thức UDL chuẩn xác. Để nguyên 1 độ khó duy nhất hoặc gửi bản dịch tự động không rà soát đều sai nguyên tắc sư phạm.
- **⚠ Trap Alert:** Select-all trap: auto-translation sounds supportive for ESL families, but skipping human review violates quality and cultural-accuracy standards.
- **Bẫy đề (VI):** Bẫy chọn nhiều: dịch tự động cho phụ huynh nghe rất hợp lý, nhưng gửi ngay không rà soát lại ngữ nghĩa/văn hóa là thiếu kiểm chứng.

---

### HT-SA-08 — D5. Data Privacy & Workspace for Edu · Select ALL (3 đáp án đúng)

**Question:** When educators use Gemini inside a properly configured Google Workspace for Education account, which statements accurately reflect enterprise-grade data protection expectations?

- ⬜ **A.** Because the account is protected, teachers no longer need to verify AI output accuracy, bias, or appropriateness before sharing it with students.
- ✅ **B.** Prompts and classroom data entered in the protected Workspace for Education environment are not used to train Google's generative AI models.
- ⬜ **C.** Students can safely share their school password with Gemini inside Workspace for Education to speed up assignments.
- ✅ **D.** Protected Workspace for Education interactions are not read by human reviewers for ad targeting or model improvement.
- ✅ **E.** IT administrators manage access permissions and age-based controls across the institution's Workspace for Education domain.

**Đáp án đúng:** **B, D, E**

- **EN Rationale:** Workspace for Education protects prompts and classroom data from model training and human ad/improvement review, and enables IT administrators to manage domain-wide access and age-based controls. However, teachers MUST still verify output accuracy and bias, and passwords must NEVER be entered into any AI tool.
- **Giải thích VI:** Workspace for Education không dùng prompt để huấn luyện mô hình hay cho người duyệt đọc để quảng cáo, đồng thời cho phép quản trị viên IT kiểm soát quyền truy cập theo độ tuổi. Tuy nhiên, giáo viên VẪN phải kiểm chứng độ chính xác/thiên kiến và tuyệt đối KHÔNG nhập mật khẩu vào AI.
- **⚠ Trap Alert:** Select-all trap: confusing strong privacy guarantees (no training, no human review) with permission to skip fact-checking or share passwords.
- **Bẫy đề (VI):** Bẫy chọn nhiều: đánh đồng 'bảo mật dữ liệu tốt' với 'được miễn kiểm chứng đầu ra' hoặc 'chia sẻ mật khẩu an toàn'.

---

## Phần C — Ghép Công Cụ Với Tình Huống (Tool-to-Scenario Matching)

### HT-MT-01 — D3. Gemini App, Gems & Productivity · Matching (4 cặp)

**Question:** Match each educator task to the BEST primary Google AI tool from the dropdown list.

| # | Tình huống | Đáp án ghép đúng |
| :---: | :--- | :--- |
| A | Quickly brainstorm 5 hook activities and a 3-question exit ticket for tomorrow's lesson on fractions. | **Gemini App (standard prompt)** |
| B | Maintain a reusable writing feedback coach that ALWAYS enforces the same 4 rubric criteria and supportive tone across the whole year. | **Custom Gem** |
| C | Upload 4 district handbook PDFs and answer policy questions using clickable inline citations linked to exact passages. | **NotebookLM** |
| D | Explore unfamiliar web literature across multiple sites to synthesize recent STEM teaching strategies with web source links before building a slide deck. | **Deep Research** |

- **EN Rationale:** Quick ideation -> Gemini App. Reusable persistent rules/persona -> Custom Gem. Strict Q&A over uploaded PDFs with citations -> NotebookLM. Multi-step web exploration without pre-curated files -> Deep Research.
- **Giải thích VI:** Brainstorm/exit ticket nhanh -> Gemini App. Trợ lý cố định quy tắc dùng suốt kỳ -> Custom Gem. Hỏi đáp bám sát bộ PDF có trích dẫn -> NotebookLM. Nghiên cứu web nhiều bước khi chưa có PDF -> Deep Research.
- **⚠ Trap Alert:** Matching trap: swapping NotebookLM (your uploaded sources) and Deep Research (open multi-step web discovery).
- **Bẫy đề (VI):** Bẫy ghép cặp: rất dễ hoán đổi giữa NotebookLM (dựa trên file tải lên) và Deep Research (tìm & tổng hợp web nhiều bước).

---

### HT-MT-02 — D4. NotebookLM (Source-Grounded AI) · Matching (4 cặp)

**Question:** Match each study or authoring goal to the BEST feature/output format.

| # | Tình huống | Đáp án ghép đúng |
| :---: | :--- | :--- |
| A | Let commuting or auditory learners listen to a conversational two-host summary grounded in uploaded unit readings. | **NotebookLM Audio Overview** |
| B | Give visual learners an interactive branching overview showing how key concepts across uploaded chapters connect. | **NotebookLM Mind Map** |
| C | Co-edit specific paragraphs of a lesson plan or tweak a live HTML interactive quiz side-by-side with the prompt thread. | **Gemini Canvas** |
| D | Turn 5 syllabus and lecture PDFs into structured key terms, Q&A pairs, and briefing notes for exam review. | **NotebookLM Study Guide / FAQ** |

- **EN Rationale:** Audio Overview = conversational listening. Mind Map = visual concept relationships. Canvas = side-by-side editing / interactive code preview. Study Guide / FAQ = structured text review derived from uploaded files.
- **Giải thích VI:** Audio Overview = tóm tắt hội thoại âm thanh. Mind Map = sơ đồ trực quan liên kết khái niệm. Canvas = soạn thảo/code tương tác song song. Study Guide / FAQ = bộ câu hỏi ôn tập có cấu trúc từ file nguồn.
- **⚠ Trap Alert:** Matching trap: placing Study Guide/FAQ and Mind Map incorrectly when both live inside NotebookLM.
- **Bẫy đề (VI):** Bẫy ghép cặp: nhầm lẫn giữa các chế độ đầu ra cùng nằm trong NotebookLM (Audio Overview, Mind Map, Study Guide/FAQ).

---

### HT-MT-03 — D6. Responsible AI & Academic Integrity · Matching (4 cặp)

**Question:** Match each classroom challenge to the MOST appropriate AI strategy or safeguard.

| # | Tình huống | Đáp án ghép đúng |
| :---: | :--- | :--- |
| A | Students copy AI answers blindly, so the teacher instructs AI to give one hint at a time instead of revealing the final solution. | **Socratic Prompting** |
| B | The first AI-generated worksheet is too hard for Grade 5, so the teacher replies with reading level, ESL scaffolds, and table format tweaks. | **Iterative Refinement** |
| C | Before distributing an AI-drafted history handout, the teacher cross-checks every date, quote, and statistic against reliable primary sources. | **Human-in-the-Loop Verification** |
| D | Before requesting help phrasing feedback on a personal device, the teacher removes student names, IDs, dates of birth, and school details. | **PII Anonymization / De-identification** |

- **EN Rationale:** Guiding hints without answers = Socratic Prompting. Follow-up constraints = Iterative Refinement. Fact/bias checking before sharing = Human-in-the-Loop. Stripping identifiable info = PII Anonymization.
- **Giải thích VI:** Gợi mở từng bước không cho đáp án ngay = Socratic Prompting. Chỉnh prompt qua nhiều lượt = Iterative Refinement. Đối chiếu lại nguồn trước khi dạy = Human-in-the-Loop. Xóa thông tin định danh = PII Anonymization.
- **⚠ Trap Alert:** Matching trap: distinguishing Socratic Prompting (how AI teaches the student) from Iterative Refinement (how the educator improves the draft).
- **Bẫy đề (VI):** Bẫy ghép cặp: phân biệt giữa Socratic Prompting (cách AI gợi mở cho người học) và Iterative Refinement (cách giáo viên tinh chỉnh kết quả).

---

### HT-MT-04 — D2. Prompting & Iteration (PARTS) · Matching (4 cặp)

**Question:** Match each tricky 'look-alike' scenario to the RIGHT choice to avoid real-exam confusion.

| # | Tình huống | Đáp án ghép đúng |
| :---: | :--- | :--- |
| A | A school science team wants every teacher to generate labs matching the exact same safety format and rubric structure each month. | **Use a Custom Gem shared with teachers** |
| B | An advisor needs answers strictly from the 2026-2027 handbook—NOT mixed with older 2024 handbook versions stored in the same notebook. | **Use NotebookLM with only the approved PDFs toggled ON** |
| C | An AI summary cites a specific medical study statistic that will appear in a university lecture deck. | **Verify directly via Google Scholar / official primary sources** |
| D | A teacher needs a brand-new, one-off debate prompt tailored to Grade 10 tone, time limit, and output table format. | **Use Gemini App with a full PARTS prompt** |

- **EN Rationale:** Repeatable team workflow -> Custom Gem. Controlling exact document version -> NotebookLM source toggles. Confirming cited statistics -> primary/scholarly verification. One-off tailored output -> Gemini App + PARTS.
- **Giải thích VI:** Chuẩn lặp lại cho cả tổ chuyên môn -> Custom Gem. Tránh lẫn bản sổ tay cũ/mới -> NotebookLM bật đúng nguồn cần dùng. Xác nhận số liệu khoa học -> tra Google Scholar/nguồn gốc. Tạo 1 đề tranh luận dùng 1 lần -> Gemini App + PARTS.
- **⚠ Trap Alert:** Matching trap: keeping outdated and current PDFs both active inside NotebookLM instead of toggling off the outdated file.
- **Bẫy đề (VI):** Bẫy ghép cặp: nếu bật cả PDF cũ lẫn mới trong NotebookLM thì câu trả lời vẫn có thể trích nhầm quy định lỗi thời.

---

