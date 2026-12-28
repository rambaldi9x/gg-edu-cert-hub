# Đáp Án & Giải Thích Song Ngữ (EN–VI) — Standard Mock Exam (37 Câu)

> [!WARNING]
> **Chỉ mở tệp này SAU KHI bạn đã tự làm và nộp bài trên [03_MOCK_EXAM_STANDARD_EN.html](./03_MOCK_EXAM_STANDARD_EN.html)!** Tệp này được sinh đồng bộ trực tiếp từ ngân hàng câu hỏi để đảm bảo khớp 100%.

- **Cấu trúc đề:** 37 câu (**29 Single-Choice · 5 True/False · 3 Select TWO**)
- **Phân bố đáp án Single-Choice:** A=7 · B=6 · C=8 · D=8 *(cân bằng chuẩn đề thi)*
- **Ngưỡng đạt tham khảo:** ≥ **30/37 (80%)** · **Mục tiêu an toàn:** ≥ **33/37 (89%)**

---

## D1. GenAI Foundations & Limitations

**Q1 (E01 · Single Choice):** A teacher is explaining generative AI to colleagues who have only used traditional grading spreadsheets. Which description best distinguishes generative AI from rule-based software?
- **A.** Generative AI only works offline and stores fixed answers inside local tables.
- **B.** Generative AI learns statistical patterns from large datasets to produce new content such as text, images, or code rather than only executing hard-coded rules. ✅
- **C.** Generative AI guarantees factual accuracy on every response because it relies on deterministic formulas.
- **D.** Generative AI can only sort, filter, and calculate numerical data.
- **Đáp án đúng:** B — *Generative AI models learn patterns across training data to synthesize novel outputs, unlike rule-based systems that execute rigid if/then instructions.*
- **Ghi nhớ nhanh (VI):** GenAI học mẫu từ dữ liệu lớn để tạo nội dung mới thay vì chỉ chạy quy tắc cố định.

**Q2 (E02 · Single Choice):** Which statement most accurately explains how a large language model (LLM) such as Gemini constructs a paragraph in response to a prompt?
- **A.** It searches a static encyclopedia and pastes an exact matching entry word for word.
- **B.** It forwards every teacher prompt to a live Google specialist who drafts the reply.
- **C.** It randomly selects vocabulary words from a dictionary without considering context.
- **D.** It sequentially predicts the most likely next tokens based on the input context and patterns learned during training. ✅
- **Đáp án đúng:** D — *LLMs generate text probabilistically one token at a time given the context window, which enables fluent prose while also creating the risk of plausible-sounding errors.*
- **Ghi nhớ nhanh (VI):** LLM dự đoán tuần tự các token tiếp theo theo ngữ cảnh, không phải tra cứu nguyên văn.

**Q3 (E03 · Single Choice):** While drafting a history handout, Gemini confidently cites a 1968 treaty and author name that do not actually exist. What is this limitation called?
- **A.** Data encryption
- **B.** Phishing
- **C.** Hallucination ✅
- **D.** Multimodal parsing
- **Đáp án đúng:** C — *A hallucination occurs when an AI model generates fabricated, inaccurate, or unsupported details presented with confident tone.*
- **Ghi nhớ nhanh (VI):** Ảo giác AI (hallucination): bịa thông tin/nguồn nghe rất thuyết phục nhưng không có thật.

**Q4 (E04 · True / False):** True or False: Google for Education's core philosophy is that generative AI tools should eventually replace teachers' professional judgment in grading, feedback, and mentoring students.
- **A.** True
- **B.** False ✅
- **Đáp án đúng:** B — *False. AI is designed to augment—not replace—educators, freeing time for human connection, pedagogical judgment, and final oversight.*
- **Ghi nhớ nhanh (VI):** Sai — triết lý cốt lõi là augment, not replace (hỗ trợ chứ không thay thế giáo viên).

**Q5 (E05 · Single Choice):** An educator uploads a photo of a handwritten lab diagram alongside a text question and asks Gemini to identify which steps are missing. Which capability makes this possible?
- **A.** Multimodality ✅
- **B.** Monolingual caching
- **C.** Static indexing
- **D.** Lossless compression
- **Đáp án đúng:** A — *Multimodal AI models can interpret and combine multiple input types—such as text, images, PDFs, audio, and code—in the same workflow.*
- **Ghi nhớ nhanh (VI):** Multimodality (đa phương thức): xử lý đồng thời chữ, ảnh, PDF, âm thanh, code.

**Q6 (E06 · Single Choice):** Why might an AI-generated list of 'influential scientists' repeatedly emphasize figures from only one region or demographic group?
- **A.** Because the educator typed the prompt too slowly.
- **B.** Because Chrome automatically removes international names.
- **C.** Because LLMs cannot store more than ten names at once.
- **D.** Because training data can reflect historical imbalances or underrepresentation, producing bias in outputs. ✅
- **Đáp án đúng:** D — *AI bias often stems from skewed, incomplete, or historically imbalanced training data; educators should inspect outputs for diverse perspectives.*
- **Ghi nhớ nhanh (VI):** Bias (thiên kiến) phát sinh từ dữ liệu huấn luyện mất cân bằng hoặc thiếu đa dạng.

---

## D2. Prompting & Iteration (PARTS)

**Q7 (E07 · Single Choice):** In Google's PARTS prompting framework, what do the five letters stand for?
- **A.** Plan, Analyze, Review, Test, Submit
- **B.** Privacy, Accuracy, Reliability, Tone, Safety
- **C.** Persona, Aim, Recipients, Theme, Structure ✅
- **D.** Prompt, Audience, Rubric, Topic, Summary
- **Đáp án đúng:** C — *PARTS stands for Persona (role), Aim (task/goal), Recipients (audience), Theme (tone, constraints, focus), and Structure (output format).*
- **Ghi nhớ nhanh (VI):** PARTS = Persona, Aim, Recipients, Theme, Structure.

**Q8 (E08 · Single Choice):** A teacher writes: 'Act as a veteran Grade 7 science coach. Design a 15-minute warm-up activity on ecosystems for English Language Learners (A2 level) using a friendly, encouraging tone. Output as a numbered list with timings.' Which part of the prompt represents the 'Recipients'?
- **A.** For English Language Learners (A2 level) ✅
- **B.** Act as a veteran Grade 7 science coach
- **C.** Design a 15-minute warm-up activity on ecosystems
- **D.** Output as a numbered list with timings
- **Đáp án đúng:** A — *Recipients define who the output is for (e.g., grade level, reading level, language proficiency), helping the AI calibrate vocabulary and rigor.*
- **Ghi nhớ nhanh (VI):** Recipients chỉ rõ đối tượng học sinh (lớp, trình độ, ESL...).

**Q9 (E09 · Single Choice):** Which revision best improves the vague prompt: 'Make a rubric for my essay'?
- **A.** Make a better rubric for my essay right now.
- **B.** Make a rubric for my essay please thank you.
- **C.** Make a rubric and include all my students' full names and grades.
- **D.** I am a Grade 10 literature teacher. Create an analytic rubric for a 600-word persuasive essay with 4 criteria (Claim, Evidence, Organization, Mechanics) and 4 performance levels formatted as a table. ✅
- **Đáp án đúng:** D — *Adding role, essay context, specific criteria, performance levels, and table format applies PARTS and yields immediately usable classroom output without exposing PII.*
- **Ghi nhớ nhanh (VI):** Cụ thể hóa vai trò, ngữ cảnh, tiêu chí và định dạng bảng — không đưa PII học sinh.

**Q10 (E10 · Single Choice):** Gemini's first draft of a biology exit ticket is far too advanced for struggling readers. What is the BEST next step?
- **A.** Stop using Gemini permanently because it cannot adapt to younger learners.
- **B.** Use iterative prompting to ask Gemini to simplify vocabulary to a 5th-grade reading level, shorten sentences, and add one concrete analogy. ✅
- **C.** Use the difficult draft anyway so students get used to college vocabulary.
- **D.** Open a spreadsheet and delete your Chrome history.
- **Đáp án đúng:** B — *Iterative prompting—refining the response through targeted follow-up turns—is standard best practice for aligning AI output to learner needs.*
- **Ghi nhớ nhanh (VI):** Iterative prompting (hỏi lặp tinh chỉnh) giúp điều chỉnh kết quả sát trình độ lớp.

**Q11 (E11 · Select 2):** Select TWO prompting elements that belong to the 'Theme' or 'Structure' components of the PARTS framework.
- **A.** Specify a warm, supportive tone appropriate for parent communication. ✅
- **B.** State your role as a middle school instructional coach.
- **C.** Format the final lesson plan as a 3-column Markdown table with Time, Activity, and Materials. ✅
- **D.** Describe your target learners as Grade 6 beginners.
- **Đáp án đúng:** A, C — *Tone/style/constraints belong to Theme, and output format such as a 3-column table belongs to Structure. Role and target learner descriptions belong to Persona and Recipients.*
- **Ghi nhớ nhanh (VI):** Giọng văn thuộc Theme; định dạng bảng 3 cột thuộc Structure.

**Q12 (E12 · Single Choice):** A teacher wants Gemini to help students practice critical thinking on causes of the Industrial Revolution instead of giving them finished answers. Which prompt design is MOST effective?
- **A.** Write a complete 5-paragraph essay on the Industrial Revolution so students can memorize it.
- **B.** List 50 dates from the 18th century with no explanations.
- **C.** Act as a Socratic tutor. Ask one guiding question at a time, wait for the student's response, give brief feedback, and offer hints instead of revealing the final answer immediately. ✅
- **D.** Tell students they got the answer wrong regardless of what they type.
- **Đáp án đúng:** C — *Socratic tutoring prompts instruct the AI to guide reasoning through questions, hints, and feedback—supporting deeper learning rather than doing the work.*
- **Ghi nhớ nhanh (VI):** Prompt gia sư Socratic đặt câu hỏi gợi mở từng bước thay vì giải hộ.

**Q13 (E13 · True / False):** True or False: In iterative prompting, you should always include your entire previous conversation history again manually in a brand-new chat rather than replying within the same conversation thread.
- **A.** True
- **B.** False ✅
- **Đáp án đúng:** B — *False. Replying within the same thread preserves context automatically, allowing efficient step-by-step refinement.*
- **Ghi nhớ nhanh (VI):** Sai — tiếp tục hỏi trong cùng hội thoại giúp AI giữ ngữ cảnh để tinh chỉnh nhanh hơn.

---

## D3. Gemini App, Gems & Productivity

**Q14 (E14 · Single Choice):** A Grade 9 physics teacher wants a reusable AI assistant that ALWAYS follows strict instructions (act as a patient lab-safety coach, never give direct calculation answers, ask units first) across the entire semester without re-pasting instructions every time. Which Gemini feature fits BEST?
- **A.** Google Calendar
- **B.** Chrome Bookmarks
- **C.** YouTube Music
- **D.** Gems ✅
- **Đáp án đúng:** D — *Gems let educators save custom, reusable instructions so an AI assistant consistently behaves according to a specific pedagogical role.*
- **Ghi nhớ nhanh (VI):** Gems lưu hướng dẫn cố định để tái sử dụng trợ lý AI nhiều lần suốt học kỳ.

**Q15 (E15 · Single Choice):** An educator wants to co-edit a lengthy unit plan side by side with Gemini—highlighting just one paragraph to make it more interactive while keeping the rest of the draft intact. Which feature is MOST suitable?
- **A.** Gemini Canvas ✅
- **B.** Google Tasks
- **C.** Google Forms Quizzes
- **D.** Google Street View
- **Đáp án đúng:** A — *Gemini Canvas provides an interactive split-screen workspace ideal for drafting, revising specific sections, and iterating on documents or code.*
- **Ghi nhớ nhanh (VI):** Gemini Canvas hỗ trợ soạn thảo và chỉnh sửa từng đoạn song song rất trực quan.

**Q16 (E16 · Single Choice):** A curriculum team needs an AI-assisted multi-step web exploration that gathers and synthesizes current open educational resources into a structured briefing with links to review. Which feature is designed for this workflow?
- **A.** Google Keep checklists
- **B.** Gmail vacation responder
- **C.** Deep Research ✅
- **D.** Google Slides transitions
- **Đáp án đúng:** C — *Deep Research performs multi-step online research, compiling structured summaries with source links for educators to inspect and verify.*
- **Ghi nhớ nhanh (VI):** Deep Research nghiên cứu web nhiều bước và tổng hợp báo cáo kèm nguồn.

**Q17 (E17 · Single Choice):** A teacher has one reading passage and needs three versions for mixed-ability learners: a scaffolded summary with a glossary, an on-level text, and an extension challenge with analytical questions. How can Gemini help most effectively?
- **A.** Assign the exact same dense text to everyone and skip vocabulary support.
- **B.** Ask Gemini to generate three differentiated versions of the passage in one structured output, clearly noting the target reading level and support features for each. ✅
- **C.** Ask Gemini to guess each student's reading score based on their first name.
- **D.** Use Gemini only to change the font color to blue.
- **Đáp án đúng:** B — *Gemini excels at rapid differentiation—creating tiered readings, glossaries, and extension prompts that the teacher reviews and adapts for the class.*
- **Ghi nhớ nhanh (VI):** Phân hóa 3 mức (hỗ trợ / chuẩn / nâng cao) + bảng từ vựng giúp đáp ứng lớp đa trình độ.

**Q18 (E18 · Single Choice):** A teacher wants to create a 5-question formative quiz with plausible distractors and short feedback notes to check comprehension right after a lesson on fractions. Which workflow is MOST appropriate?
- **A.** Copy the generated quiz directly into the exam without checking the math solutions.
- **B.** Ask Gemini to invent random unrelated trivia questions.
- **C.** Post the quiz publicly with student email addresses included.
- **D.** Prompt Gemini with grade level, exact learning objective, and format requirements, then review every math answer and distractor before sharing with students. ✅
- **Đáp án đúng:** D — *Always specify the objective and level, then verify every calculation and answer key before using AI-generated formative assessments.*
- **Ghi nhớ nhanh (VI):** Nêu rõ mục tiêu học tập & lớp, nhưng luôn tự kiểm chứng lại đáp án trước khi phát.

**Q19 (E19 · Single Choice):** Several families in a diverse classroom speak different home languages. How can an educator responsibly use Gemini to improve parent communication?
- **A.** Draft a clear, jargon-free update (without student PII) and translate it into needed languages, then verify clarity and respectful tone before sending. ✅
- **B.** Include confidential disciplinary records inside the translation prompt on a personal account.
- **C.** Assume machine translations never lose nuance or cultural tone.
- **D.** Send automated messages in English only and ignore family language barriers.
- **Đáp án đúng:** A — *AI translation speeds up inclusive family outreach when prompts remove personal identifiers and teachers review tone and accuracy.*
- **Ghi nhớ nhanh (VI):** Dùng AI dịch thông báo chung (đã bỏ PII), rà lại sắc thái và độ chính xác trước khi gửi.

**Q20 (E20 · True / False):** True or False: When preparing for the Gemini Certified Educator exam, you must master paid enterprise-only Workspace add-on administration settings to pass the core scored items.
- **A.** True
- **B.** False ✅
- **Đáp án đúng:** B — *False. The exam primarily assesses foundational generative AI concepts, responsible use, and core free features of Gemini and NotebookLM.*
- **Ghi nhớ nhanh (VI):** Sai — trọng tâm đề thi là các tính năng miễn phí của Gemini, NotebookLM và sử dụng AI có trách nhiệm.

**Q21 (E21 · Select 2):** Select TWO appropriate, time-saving classroom uses of the free Gemini app for a K-12 educator.
- **A.** Automatically assigning final report-card grades without reading student work.
- **B.** Brainstorming real-world project hooks and discussion prompts aligned to a curriculum standard. ✅
- **C.** Pasting a CSV containing student home addresses, birthdates, and health notes to generate labels.
- **D.** Drafting a starter analytic rubric that the teacher reviews and customizes before grading. ✅
- **Đáp án đúng:** B, D — *Brainstorming hooks and drafting editable rubrics save prep time while keeping the educator in control. Automated final grading without review and pasting PII are unsafe practices.*
- **Ghi nhớ nhanh (VI):** Brainstorm hoạt động mở đầu & nháp rubric (để giáo viên chỉnh sửa) là cách dùng chuẩn.

---

## D4. NotebookLM (Source-Grounded AI)

**Q22 (E22 · Single Choice):** A teacher uploads 8 curriculum PDFs and 3 school policy documents and wants answers STRICTLY grounded in those files with clickable citations to exact passages, minimizing hallucinations. Which tool is BEST?
- **A.** Google Drawings
- **B.** YouTube Shorts
- **C.** NotebookLM ✅
- **D.** Google Calendar
- **Đáp án đúng:** C — *NotebookLM is purpose-built as a source-grounded research and study assistant that answers from uploaded sources with inline citations.*
- **Ghi nhớ nhanh (VI):** NotebookLM bám sát đúng tài liệu bạn tải lên và kèm trích dẫn nội tuyến.

**Q23 (E23 · Single Choice):** Several students learn best by listening while commuting. Which NotebookLM feature transforms uploaded lecture notes and readings into a conversational two-host podcast discussion?
- **A.** Conditional Formatting
- **B.** Smart Compose
- **C.** Pivot Tables
- **D.** Audio Overview ✅
- **Đáp án đúng:** D — *Audio Overview generates an engaging spoken dialogue summarizing key themes from the uploaded notebook sources.*
- **Ghi nhớ nhanh (VI):** Audio Overview tạo bản podcast đối thoại 2 người dẫn từ tài liệu tải lên.

**Q24 (E24 · Single Choice):** A visual learner wants to quickly see how major concepts connect across five uploaded history chapters inside NotebookLM. Which feature directly addresses this need?
- **A.** Mail Merge
- **B.** Mind Map ✅
- **C.** Find and Replace
- **D.** Filter Views
- **Đáp án đúng:** B — *NotebookLM's Mind Map creates an interactive visual diagram of topics and subtopics drawn from the uploaded sources.*
- **Ghi nhớ nhanh (VI):** Mind Map tạo sơ đồ tư duy tương tác trực quan hóa cấu trúc kiến thức trong nguồn.

**Q25 (E25 · Single Choice):** Why should a teacher double-check inline citations in NotebookLM even though it is source-grounded?
- **A.** Because educators should always verify that summaries accurately reflect the original source context without omitting important nuance. ✅
- **B.** Because inline citations are actually ads from external websites.
- **C.** Because NotebookLM deletes the original PDFs immediately after answering.
- **D.** Because citations only work on Saturdays.
- **Đáp án đúng:** A — *Source grounding greatly reduces hallucinations, yet human verification ensures nuance, exceptions, and exact wording match the original document.*
- **Ghi nhớ nhanh (VI):** Dù giảm mạnh ảo giác, vẫn cần bấm kiểm tra trích dẫn để chắc chắn không mất ngữ cảnh quan trọng.

**Q26 (E26 · Single Choice):** A department chair wants to onboard new teachers using a 45-page faculty handbook. After uploading the PDF to NotebookLM, what is a high-value deliverable it can quickly produce from that source?
- **A.** An automatic payroll bank transfer.
- **B.** A verified replacement for the school's legal counsel.
- **C.** A structured FAQ, Briefing Doc, or Study Guide summarizing key procedures with citations back to handbook sections. ✅
- **D.** A password list for all student accounts.
- **Đáp án đúng:** C — *NotebookLM can rapidly synthesize uploaded documents into FAQs, Briefing Docs, and Study Guides anchored to the original pages.*
- **Ghi nhớ nhanh (VI):** NotebookLM tạo nhanh FAQ, Briefing Doc, Study Guide bám sát sổ tay gốc.

**Q27 (E27 · True / False):** True or False: Unlike a general web chatbot, NotebookLM prioritizes the specific sources you upload to a notebook rather than pulling unverified answers from across the open web.
- **A.** True ✅
- **B.** False
- **Đáp án đúng:** A — *True. NotebookLM grounds its responses and citations primarily in the user's selected notebook sources, keeping answers tightly scoped and verifiable.*
- **Ghi nhớ nhanh (VI):** Đúng — NotebookLM tập trung trả lời từ đúng bộ nguồn đã chọn trong notebook.

---

## D5. Data Privacy & Workspace for Edu

**Q28 (E28 · Single Choice):** Which data-protection statement accurately describes Gemini used inside a school-managed Google Workspace for Education account?
- **A.** Student and teacher prompts are sold publicly to advertisers.
- **B.** Every chat transcript is automatically posted to Google Search.
- **C.** Privacy protections only apply when the Wi-Fi is turned off.
- **D.** Prompts and uploaded data are NOT used to train AI models and are NOT reviewed by human reviewers, supporting compliance with education privacy standards such as FERPA/COPPA. ✅
- **Đáp án đúng:** D — *Google Workspace for Education provides enterprise-grade data protection: data stays private, isn't used to train models, and isn't reviewed by human reviewers.*
- **Ghi nhớ nhanh (VI):** Workspace for Education không dùng prompt để huấn luyện model và không có người đọc lại.

**Q29 (E29 · Single Choice):** A teacher is logged into a PERSONAL Gmail account at home and wants help wording constructive feedback for a student essay. What is the safest way to proceed?
- **A.** Remove all personally identifiable information (PII) and anonymize the excerpt (e.g., use 'Student A') before entering the prompt. ✅
- **B.** Paste the student's full name, student ID, home address, and grade history for maximum personalization.
- **C.** Upload the entire class gradebook spreadsheet with parent phone numbers.
- **D.** Share a public link to the student's health record.
- **Đáp án đúng:** A — *Consumer/personal accounts follow different data terms than Workspace for Education. Always anonymize work and strip all PII before prompting.*
- **Ghi nhớ nhanh (VI):** Với tài khoản cá nhân, bắt buộc ẩn danh hóa và loại bỏ mọi thông tin định danh (PII).

**Q30 (E30 · Single Choice):** Which item below is classified as sensitive PII that educators must NEVER paste into an unapproved personal AI chat?
- **A.** A blank template for a 5-step scientific method worksheet.
- **B.** A student's full name paired with IEP accommodations, medical history, and disciplinary notes. ✅
- **C.** A general prompt asking for three analogies to explain photosynthesis.
- **D.** A list of public holidays for the academic calendar.
- **Đáp án đúng:** B — *Identifiable student records—names paired with grades, IEP/medical info, addresses, or disciplinary notes—are strictly protected PII.*
- **Ghi nhớ nhanh (VI):** Họ tên kèm hồ sơ IEP, y tế, điểm số, kỷ luật là dữ liệu nhạy cảm PII tuyệt đối không dán.

**Q31 (E31 · True / False):** True or False: It is safe to assume that every free third-party AI browser extension offered online automatically complies with your school district's student data privacy policy.
- **A.** True
- **B.** False ✅
- **Đáp án đúng:** B — *False. Educators must only use tools reviewed and approved under their institution's privacy policy and verify how each tool handles data.*
- **Ghi nhớ nhanh (VI):** Sai — chỉ dùng công cụ đã được nhà trường/tổ chức phê duyệt về bảo mật dữ liệu.

**Q32 (E32 · Single Choice):** A colleague says, 'I pasted my whole class roster and test scores into a personal AI tool to make parent emails faster.' What is the BEST professional response?
- **A.** Ask them to send you the same roster so you can do it too.
- **B.** Ignore the privacy issue because the emails sound polite.
- **C.** Remind them calmly that personal AI accounts should never receive student PII; suggest using anonymized placeholders or switching to the district's approved Workspace for Education environment. ✅
- **D.** Post the roster publicly so parents can edit it themselves.
- **Đáp án đúng:** C — *Protecting student privacy requires immediate shifting away from PII exposure toward anonymization or institution-approved accounts.*
- **Ghi nhớ nhanh (VI):** Nhắc nhở dùng dữ liệu ẩn danh hoặc chuyển sang tài khoản Workspace for Education đã được duyệt.

---

## D6. Responsible AI & Academic Integrity

**Q33 (E33 · Single Choice):** What does the principle 'human-in-the-loop' mean when educators integrate Gemini into teaching?
- **A.** Removing teachers from all curriculum decisions once AI is enabled.
- **B.** Requiring students to memorize the source code of every LLM.
- **C.** Allowing AI to email families automatically whenever a grade changes.
- **D.** Treating AI as an assistant whose drafts must be reviewed by the educator for accuracy, bias, pedagogy, and appropriateness—with the human holding final responsibility. ✅
- **Đáp án đúng:** D — *Human-in-the-loop ensures educators remain accountable decision-makers who verify facts, check fairness, and tailor AI output to real learners.*
- **Ghi nhớ nhanh (VI):** Giáo viên luôn kiểm chứng độ chính xác, thiên kiến, tính sư phạm và chịu trách nhiệm cuối cùng.

**Q34 (E34 · Single Choice):** An educator uses Gemini to compile statistics for a climate science slide deck. What should the educator do BEFORE presenting the deck to students?
- **A.** Cross-check every key statistic, date, and source claim against trusted primary sources (e.g., peer-reviewed reports or official agencies). ✅
- **B.** Present the numbers immediately because AI generates accurate statistics by default.
- **C.** Remove all labels from the charts so no one can verify them.
- **D.** Ask the exact same chatbot 'Are you sure?' and stop there.
- **Đáp án đúng:** A — *Asking a chatbot to vouch for itself is unreliable. Always cross-verify factual claims and statistics against authoritative external sources.*
- **Ghi nhớ nhanh (VI):** Luôn kiểm chứng chéo số liệu/mốc thời gian với nguồn uy tín bên ngoài thay vì hỏi lại chatbot.

**Q35 (E35 · Single Choice):** How can a teacher BEST promote academic integrity while still teaching students AI literacy?
- **A.** Tell students AI does not exist so they never hear about it.
- **B.** Set clear classroom norms explaining when AI use is permitted (e.g., brainstorming, feedback, Socratic study) versus prohibited, require transparency/attribution, and emphasize learning process over copy-pasting. ✅
- **C.** Give zero guidance and punish students unpredictably.
- **D.** Encourage students to submit unedited AI essays as their own original research.
- **Đáp án đúng:** B — *Clear expectations, transparent citation of AI assistance, and process-focused assignments build ethical AI literacy and protect academic integrity.*
- **Ghi nhớ nhanh (VI):** Quy định rõ khi nào được dùng AI, minh bạch ghi nhận và đánh giá cả quá trình học.

**Q36 (E36 · Single Choice):** While reviewing an AI-generated story for class reading, a teacher notices all doctors are portrayed as men and all nurses as women. What is the MOST responsible action?
- **A.** Keep it as is because changing AI output wastes time.
- **B.** Delete the school's Wi-Fi network.
- **C.** Edit the text or re-prompt with inclusive guidance to eliminate gender stereotypes and reflect diverse representation before using it in class. ✅
- **D.** Tell students that AI outputs are always culturally neutral.
- **Đáp án đúng:** C — *Educators actively mitigate bias by reviewing generated media for stereotypes and prompting for balanced, inclusive representation.*
- **Ghi nhớ nhanh (VI):** Chỉnh sửa hoặc re-prompt theo hướng đa dạng, bao trùm để loại bỏ định kiến giới.

**Q37 (E37 · Select 2):** Select TWO practices that align with transparent, responsible AI use in education.
- **A.** Telling students and colleagues openly when AI helped draft starter materials that you then verified and customized. ✅
- **B.** Claiming an AI-generated policy report was written entirely by you with zero review.
- **C.** Uploading confidential student counseling notes into an unapproved free website.
- **D.** Teaching students to critically evaluate AI responses for accuracy, missing context, and bias. ✅
- **Đáp án đúng:** A, D — *Transparency about AI assistance and building students' critical evaluation skills exemplify responsible AI use. Hiding unverified AI work and exposing confidential notes violate ethical norms.*
- **Ghi nhớ nhanh (VI):** Minh bạch khi có hỗ trợ từ AI và rèn tư duy phản biện cho học sinh là chuẩn mực.
