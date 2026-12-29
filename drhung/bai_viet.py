# Trang "Bài viết về bác sĩ Nguyễn Mạnh Hùng" cho web DR. HUNG COFFEE (chị Ngân 29/12/2026).
# Không để "Dr Hung" trống không: nói về bác sĩ thì ghi đủ tên bác sĩ Nguyễn Mạnh Hùng, thương hiệu viết DR. HUNG COFFEE.
# Nguồn: website của bác sĩ Nguyễn Mạnh Hùng https://drnguyenmanhhung.manus.space/ (trang chủ, /ve-bac-si, /an-tuong-chuyen-mon).
# Mỗi bài chỉ có tiêu đề và một câu tóm tắt viết lại, kèm link đọc đầy đủ trên website của bác sĩ; không chép bài báo.
# Không dùng ảnh của bác sĩ. Không nói gì về công dụng của cà phê với sức khỏe.
import html as H

SITE = 'https://drnguyenmanhhung.manus.space'
LANGS4 = ('vi', 'en', 'ja', 'zh')

# tên tệp trang mới theo từng thứ tiếng (tiếng Nhật, Trung viết bằng chữ của thứ tiếng đó như các trang khác)
DRP = {'vi': 'bai-viet-dr-hung.html', 'en': 'articles-about-dr-hung.html',
       'ja': 'DrHungに関する記事.html', 'zh': '关于DrHung的文章.html'}
# chữ của link ở menu, chân trang
DRL = {'vi': 'Bài viết về bác sĩ Nguyễn Mạnh Hùng', 'en': 'Articles about Dr. Nguyễn Mạnh Hùng',
       'ja': 'Nguyễn Mạnh Hùng医師に関する記事', 'zh': '关于Nguyễn Mạnh Hùng医生的文章'}
# link ở mục "Tên gọi" trang Câu chuyện
DRLINK = DRL
KIND = {'vi': 'Trang', 'en': 'Page', 'ja': 'ページ', 'zh': '页面'}

TITLE = {'vi': 'Bài viết về bác sĩ Nguyễn Mạnh Hùng · DR. HUNG COFFEE', 'en': 'Articles about Dr. Nguyễn Mạnh Hùng · DR. HUNG COFFEE',
         'ja': 'Nguyễn Mạnh Hùng医師に関する記事 · DR. HUNG COFFEE', 'zh': '关于Nguyễn Mạnh Hùng医生的文章 · DR. HUNG COFFEE'}
DESC = {
    'vi': 'Bài viết về bác sĩ Nguyễn Mạnh Hùng, bác sĩ Ngoại Thần kinh – Cột sống: tóm tắt các bài báo, quá trình công tác, đào tạo và hoạt động học thuật quốc tế, kèm link đọc đầy đủ trên website của bác sĩ.',
    'en': 'Articles about Dr. Nguyễn Mạnh Hùng, neurosurgery and spine surgeon: summaries of press stories, his career, training and international academic work, with links to read them in full on his website.',
    'ja': '脳神経外科・脊椎外科医Nguyễn Mạnh Hùng医師に関する記事：新聞記事の要約、経歴、研修、国際的な学術活動と、医師のウェブサイトで全文を読むためのリンク。',
    'zh': '关于神经外科与脊柱外科医生Nguyễn Mạnh Hùng的文章：报刊报道摘要、工作经历、培训和国际学术活动，并附有在医生网站阅读全文的链接。',
}

CAT = {
    'ls': {'vi': 'Câu chuyện lâm sàng', 'en': 'Clinical story', 'ja': '臨床ストーリー', 'zh': '临床故事'},
    'dm': {'vi': 'Đổi mới phẫu thuật', 'en': 'Surgical innovation', 'ja': '手術の革新', 'zh': '手术创新'},
    'tl': {'vi': 'Triết lý & tận tâm', 'en': 'Philosophy & dedication', 'ja': '理念と献身', 'zh': '理念与尽心'},
    'ht': {'vi': 'Hành trình chuyên môn', 'en': 'Professional journey', 'ja': '専門家としての歩み', 'zh': '专业历程'},
}

# 9 bài "Ấn Tượng Chuyên Môn" trên website của bác sĩ, mới nhất trước
ARTICLES = [
    ('di-vat-kinh-sat-vung-so-bao-ton-than-kinh-va-mai-toc', 'VnExpress', '16.04.2026', 'ls', {
        'vi': ('Khi dị vật nằm sát vùng sọ: chính xác để bảo toàn điều quan trọng',
               'Ca lấy mảnh kính nằm sát xương sọ: lập kế hoạch trên phim CT để vừa an toàn, vừa giữ chức năng thần kinh và diện mạo cho người bệnh.'),
        'en': ('When a foreign body lies against the skull: precision to protect what matters',
               'Removing a glass fragment lodged against the skull: planned on CT to balance safety, nerve preservation and the patient’s appearance.'),
        'ja': ('頭蓋骨のすぐそばの異物：大切なものを守るための正確さ',
               '頭蓋骨のすぐそばに残ったガラス片の摘出。CTで計画を立て、安全性、神経の温存、患者の外見のすべてに配慮しました。'),
        'zh': ('当异物紧贴颅骨：以精准守护重要之处',
               '一例紧贴颅骨的玻璃异物取出手术：借助CT制定方案，兼顾安全、神经保护和患者的外貌。')}),
    ('dantri-ube-hanh-trinh-tim-lai-buoc-di', 'Dân trí', '18.06.2025', 'ls', {
        'vi': ('Từ cơn đau kéo dài đến một quyết định chính xác',
               'Tìm đúng nguyên nhân gây đau trước khi chọn cách điều trị, và vì sao nội soi cột sống hai cổng (UBE) chỉ phù hợp khi chẩn đoán đã rõ.'),
        'en': ('From long-lasting pain to a precise decision',
               'Finding the real cause of pain before choosing a treatment, and why biportal endoscopic spine surgery (UBE) fits only once the diagnosis is clear.'),
        'ja': ('長引く痛みから、正確な判断へ',
               '痛みの本当の原因を突き止めてから治療法を選ぶこと。二孔式脊椎内視鏡手術（UBE）は、診断がはっきりしてこそ適した選択になります。'),
        'zh': ('从长期疼痛到精准决定',
               '先找准疼痛的真正原因，再选择治疗方法；只有诊断明确时，双通道脊柱内镜（UBE）才是合适的选择。')}),
    ('tuoi-tre-ube-miss-quyet-dinh-dieu-tri-cot-song', 'Tuổi Trẻ', '12.06.2025', 'dm', {
        'vi': ('Khi công nghệ cột sống bắt đầu từ một quyết định đúng',
               'Các kỹ thuật ít xâm lấn như UBE, MISS chỉ có giá trị khi phục vụ một quyết định điều trị chính xác và an toàn.'),
        'en': ('When spine technology starts with the right decision',
               'Minimally invasive techniques such as UBE and MISS only matter when they serve an accurate, safe treatment decision.'),
        'ja': ('脊椎の技術は、正しい判断から始まる',
               'UBEやMISSといった低侵襲技術は、正確で安全な治療判断と結びついてこそ価値を持ちます。'),
        'zh': ('脊柱技术始于正确的决定',
               'UBE、MISS等微创技术，只有服务于精准、安全的治疗决定才有价值。')}),
    ('tu-tien-luong-de-dat-den-hoi-tinh-xuat-huyet-nao', 'Báo Tin tức', '29.10.2024', 'ls', {
        'vi': ('Từ tiên lượng dè dặt đến hồi tỉnh: quyết định cấp cứu trong một ca xuất huyết não',
               'Ca xuất huyết não phát hiện muộn: hội chẩn khẩn, mổ giải áp và hồi sức nhiều chuyên khoa giúp người bệnh hồi tỉnh, dù còn di chứng vận động.'),
        'en': ('From a grim prognosis to regaining consciousness: emergency decisions in a brain haemorrhage',
               'A brain haemorrhage found late: an urgent team review, decompression surgery and multidisciplinary intensive care helped the patient regain consciousness, though motor deficits remained.'),
        'ja': ('厳しい予後から意識の回復へ：脳出血の救急判断',
               '発見が遅れた脳出血。緊急の合同検討、減圧手術、複数の診療科による集中治療で、運動障害は残ったものの意識を取り戻しました。'),
        'zh': ('从预后不佳到苏醒：一例脑出血的急救决定',
               '一例发现较晚的脑出血：紧急会诊、减压手术和多学科重症监护让患者恢复了意识，但仍留有运动功能后遗症。')}),
    ('trach-nhiem-tu-anh-nhin-nguoi-nha', 'Dân trí', '23.08.2024', 'tl', {
        'vi': ('Khi trách nhiệm bắt đầu từ một ánh nhìn như người nhà',
               'Chân dung người thầy thuốc xem người bệnh như người nhà, theo sát từ trước đến sau ca mổ.'),
        'en': ('When responsibility begins with treating patients like family',
               'A portrait of a doctor who sees his patients as family and stays with them from before surgery through recovery.'),
        'ja': ('家族のようなまなざしから始まる責任',
               '患者を家族のように見つめ、手術の前から後まで寄り添う医師の姿。'),
        'zh': ('责任始于如家人般的目光',
               '一位把病人当作家人、从术前到术后一路陪伴的医生。')}),
    ('ti-mi-tu-su-tin-cay', 'Znews', '21.08.2024', 'ht', {
        'vi': ('Khi sự tỉ mỉ trở thành cách giữ niềm tin',
               'Sự tỉ mỉ trong từng thao tác, việc chăm sóc sau mổ và tinh thần truyền nghề cho lớp bác sĩ trẻ.'),
        'en': ('When meticulousness becomes a way to keep trust',
               'Care in every surgical step, attention after surgery and a commitment to training younger doctors.'),
        'ja': ('細やかさが信頼を守るとき',
               '一つひとつの手技の細やかさ、術後のケア、そして若い医師への技術の継承。'),
        'zh': ('当细致成为守护信任的方式',
               '每个操作的细致、术后照护，以及向年轻医生传授技术的精神。')}),
    ('skds-syringomyelia-khi-dau-co-che-giau-benh', 'Sức khỏe & Đời sống', '23.02.2024', 'ls', {
        'vi': ('Khi rỗng tủy bị che khuất sau cơn đau cổ vai gáy',
               'Bệnh rỗng tủy có thể tiến triển âm thầm và dễ bị nhầm với đau cổ vai gáy thông thường.'),
        'en': ('When syringomyelia hides behind neck and shoulder pain',
               'Syringomyelia can progress silently and is easily mistaken for ordinary neck and shoulder pain.'),
        'ja': ('首や肩の痛みの陰に隠れた脊髄空洞症',
               '脊髄空洞症は静かに進行することがあり、よくある首や肩の痛みと間違えられやすい病気です。'),
        'zh': ('隐藏在肩颈痛背后的脊髓空洞症',
               '脊髓空洞症可能悄然进展，容易被误认为普通的肩颈疼痛。')}),
    ('khi-mot-phut-dinh-hinh-hanh-trinh-dieu-tri', 'Tuổi Trẻ', '30.11.2020', 'ls', {
        'vi': ('Khi một phút định hình cả hành trình điều trị',
               'Ca cấp cứu nặng cho thấy chẩn đoán nhanh, hồi sức đúng và phẫu thuật chính xác phải nối liền thành một kế hoạch.'),
        'en': ('When one minute shapes the whole course of treatment',
               'A critical emergency: rapid diagnosis, the right resuscitation steps and precise surgery have to form one continuous plan.'),
        'ja': ('1分が治療の道のりを左右するとき',
               '重症の救急例。迅速な診断、適切な蘇生、正確な手術を一つの計画としてつなぐ必要があります。'),
        'zh': ('当一分钟决定整个治疗历程',
               '一例危重急救病例：快速诊断、正确复苏和精准手术必须连成一个完整方案。')}),
    ('mo-dep-la-ton-trong-su-song', 'Thanh Niên', '23.01.2018', 'tl', {
        'vi': ('Khi “mổ đẹp” bắt đầu từ sự sống và phẩm giá',
               'Triết lý “mổ đẹp”: giữ sự sống và chức năng trước hết, hạn chế dấu vết, tôn trọng phẩm giá người bệnh.'),
        'en': ('When “beautiful surgery” starts with life and dignity',
               'The idea of “beautiful surgery”: protect life and function first, keep scars to a minimum and respect the patient’s dignity.'),
        'ja': ('「美しい手術」は命と尊厳から始まる',
               '「美しい手術」の考え方：まず命と機能を守り、傷あとを最小限にし、患者の尊厳を大切にすること。'),
        'zh': ('当“美丽的手术”始于生命与尊严',
               '“美丽的手术”理念：先保住生命与功能，尽量减少痕迹，尊重患者的尊严。')}),
]

POSITION = {'vi': 'Bác sĩ Ngoại Thần kinh – Cố vấn Chuyên môn Cấp cao Ban Giám đốc',
            'en': 'Neurosurgeon – Senior Professional Advisor to the Board of Directors',
            'ja': '脳神経外科医・理事会上級専門顧問', 'zh': '神经外科医生 · 董事会高级专业顾问'}

CAREER = [
    ('04/2025–07/2026', {'vi': ('Trưởng Đơn vị Phẫu thuật Thần kinh – Cột sống', 'Bệnh viện Quốc tế Mỹ (AIH)'),
                         'en': ('Head of the Neurosurgery – Spine Unit', 'American International Hospital (AIH)'),
                         'ja': ('脳神経外科・脊椎外科ユニット長', 'American International Hospital（AIH）'),
                         'zh': ('神经外科–脊柱外科单元主任', '美国国际医院（AIH）')}),
    ('11/2019–03/2025', {'vi': ('Trưởng Khoa Phẫu thuật Thần kinh – Cột sống và Can thiệp Nội mạch', 'Bệnh viện FV'),
                         'en': ('Head of the Department of Neurosurgery – Spine and Endovascular Intervention', 'FV Hospital'),
                         'ja': ('脳神経外科・脊椎外科・血管内治療科 科長', 'FV病院'),
                         'zh': ('神经外科–脊柱外科与血管介入科主任', 'FV医院')}),
    ('05/2017–10/2019', {'vi': ('Bác sĩ điều trị – phẫu thuật cấp cao', 'Khoa Phẫu thuật Thần kinh – Cột sống, Bệnh viện FV'),
                         'en': ('Senior attending surgeon', 'Department of Neurosurgery – Spine, FV Hospital'),
                         'ja': ('上級主治医・外科医', 'FV病院 脳神経外科・脊椎外科'),
                         'zh': ('高级主治医师、外科医生', 'FV医院神经外科–脊柱外科')}),
    ('10/2005–04/2017', {'vi': ('Bác sĩ điều trị – phẫu thuật cấp cao', 'Khoa Ngoại Thần kinh, Bệnh viện Nhân dân Gia Định'),
                         'en': ('Senior attending surgeon', 'Department of Neurosurgery, Gia Định People’s Hospital'),
                         'ja': ('上級主治医・外科医', 'Gia Định人民病院 脳神経外科'),
                         'zh': ('高级主治医师、外科医生', '嘉定人民医院神经外科')}),
]

UMP = {'vi': 'Đại học Y Dược TP. Hồ Chí Minh', 'en': 'University of Medicine and Pharmacy at Ho Chi Minh City',
       'ja': 'ホーチミン市医科薬科大学', 'zh': '胡志明市医药大学'}
TRAINING = [
    ('2005', {'vi': ('Bác sĩ Đa khoa', UMP['vi']), 'en': ('General practitioner (MD)', UMP['en']),
              'ja': ('一般医（医学士）', UMP['ja']), 'zh': ('全科医生', UMP['zh'])}),
    ('2009–2010', {'vi': ('Đào tạo chuyên khoa Phẫu thuật Thần kinh', 'Viện Trường Đại học Poitiers, Pháp'),
                   'en': ('Specialist training in neurosurgery', 'University of Poitiers, France'),
                   'ja': ('脳神経外科の専門研修', 'ポワティエ大学（フランス）'),
                   'zh': ('神经外科专科培训', '普瓦捷大学（法国）')}),
    ('2010–2012', {'vi': ('Bác sĩ Chuyên khoa I – Phẫu thuật Thần kinh', UMP['vi']),
                   'en': ('Specialist Level I in neurosurgery', UMP['en']),
                   'ja': ('脳神経外科 専門医I級', UMP['ja']), 'zh': ('神经外科一级专科医师', UMP['zh'])}),
    ('2015', {'vi': ('Đào tạo chuyên sâu Phẫu thuật Cột sống', 'Bệnh viện Chấn thương Chỉnh hình TP. Hồ Chí Minh'),
              'en': ('Advanced training in spine surgery', 'Hospital for Traumatology and Orthopaedics, Ho Chi Minh City'),
              'ja': ('脊椎外科の高度研修', 'ホーチミン市外傷整形外科病院'),
              'zh': ('脊柱外科深造培训', '胡志明市创伤骨科医院')}),
    ('06/2025', {'vi': ('Đào tạo chuyên sâu về Điều trị giảm đau', 'Hiệp hội Giảm đau và Cột sống Quốc tế (IPSIS), Hoa Kỳ'),
                 'en': ('Advanced training in pain management', 'International Pain and Spine Intervention Society (IPSIS), USA'),
                 'ja': ('疼痛治療の高度研修', '国際疼痛・脊椎インターベンション学会（IPSIS）、米国'),
                 'zh': ('疼痛治疗深造培训', '国际疼痛与脊柱介入学会（IPSIS），美国')}),
    ('08/2025', {'vi': ('Đào tạo chuyên sâu Phẫu thuật nội soi sàn sọ qua mũi', 'Trường Y Đại học Stanford, Hoa Kỳ'),
                 'en': ('Advanced training in endoscopic endonasal skull base surgery', 'Stanford University School of Medicine, USA'),
                 'ja': ('経鼻内視鏡頭蓋底手術の高度研修', 'スタンフォード大学医学部（米国）'),
                 'zh': ('经鼻内镜颅底手术深造培训', '斯坦福大学医学院（美国）')}),
    ('2011–2017', {'vi': ('Giảng dạy lý thuyết và lâm sàng cho sinh viên, học viên sau đại học', UMP['vi']),
                   'en': ('Teaching theory and clinical practice to medical and postgraduate students', UMP['en']),
                   'ja': ('医学生・大学院生への講義と臨床指導', UMP['ja']),
                   'zh': ('为医学生和研究生讲授理论与临床课程', UMP['zh'])}),
]

AIH_NSPINE = 'https://aih.com.vn/tin-tuc/bac-si-cki-nguyen-manh-hung-dai-dien-dong-nam-a-bao-cao-chuyen-de-phau-thuat-hep-ong-song-that-lung-da-tang-tai-hoi-nghi-cot-song-quoc-te-nspine-phap'
AIH_CNS = 'https://aih.com.vn/en/tin-tuc/dr-nguyen-manh-hung-head-of-neurosurgery-and-spine-unit-participates-in-reporting-at-the-worlds-largest-neurosurgery-conference-cns-2025-usa'
INTL = [
    ('05/2026', AIH_NSPINE, {
        'vi': ('NSpine Southern European Summit · Bastia, Pháp', 'Báo cáo về nội soi cột sống hai cổng (UBE) trong điều trị hẹp ống sống thắt lưng nhiều tầng.'),
        'en': ('NSpine Southern European Summit · Bastia, France', 'A presentation on biportal endoscopic spine surgery (UBE) for multilevel lumbar spinal stenosis.'),
        'ja': ('NSpine Southern European Summit · バスティア（フランス）', '多椎間の腰部脊柱管狭窄症に対する二孔式脊椎内視鏡手術（UBE）について報告。'),
        'zh': ('NSpine Southern European Summit · 法国巴斯蒂亚', '报告双通道脊柱内镜（UBE）治疗多节段腰椎管狭窄。')}),
    ('10/2025', AIH_CNS, {
        'vi': ('CNS Annual Meeting 2025 · Los Angeles, Hoa Kỳ', 'Báo cáo về phẫu thuật ít xâm lấn cho bệnh lý cột sống thoái hóa.'),
        'en': ('CNS Annual Meeting 2025 · Los Angeles, USA', 'A presentation on minimally invasive surgery for degenerative spine disease.'),
        'ja': ('CNS Annual Meeting 2025 · ロサンゼルス（米国）', '変性脊椎疾患に対する低侵襲手術について報告。'),
        'zh': ('CNS Annual Meeting 2025 · 美国洛杉矶', '报告退行性脊柱疾病的微创手术。')}),
    ('08/2025', '', {
        'vi': ('Trường Y Đại học Stanford · Hoa Kỳ', 'Đào tạo chuyên sâu phẫu thuật nội soi sàn sọ qua mũi.'),
        'en': ('Stanford University School of Medicine · USA', 'Advanced training in endoscopic endonasal skull base surgery.'),
        'ja': ('スタンフォード大学医学部 · 米国', '経鼻内視鏡頭蓋底手術の高度研修。'),
        'zh': ('斯坦福大学医学院 · 美国', '经鼻内镜颅底手术深造培训。')}),
    ('07/2025', '', {
        'vi': ('Asian UBE Meet · Kolkata, Ấn Độ', 'Tham gia với vai trò giảng viên quốc tế (International Faculty).'),
        'en': ('Asian UBE Meet · Kolkata, India', 'Took part as international faculty.'),
        'ja': ('Asian UBE Meet · コルカタ（インド）', '国際講師（International Faculty）として参加。'),
        'zh': ('Asian UBE Meet · 印度加尔各答', '以国际讲者（International Faculty）身份参加。')}),
]

DANTRI = 'https://dantri.com.vn/suc-khoe/bac-si-nguyen-manh-hung-benh-vien-fv-xem-benh-nhan-nhu-nguoi-nha-de-giup-do-20240822231641521.htm'

T = {
    'vi': dict(eye='Bài viết về bác sĩ', h1='Bác sĩ Nguyễn Mạnh Hùng. <em>Chính xác và tận tâm.</em>',
               lead='BS.CKI. Nguyễn Mạnh Hùng là bác sĩ Ngoại Thần kinh – Cột sống với hơn 20 năm kinh nghiệm, chuyên sâu về phẫu thuật thần kinh, phẫu thuật cột sống và các kỹ thuật ít xâm lấn. Trang này tập hợp các bài báo viết về bác sĩ, mỗi bài một đoạn tóm tắt ngắn, kèm đường dẫn đọc đầy đủ trên website của bác sĩ.',
               b1='Website của bác sĩ ↗', b2='Hồ sơ chuyên môn ↗',
               facts=[('20+', 'năm Ngoại Thần kinh – Cột sống'), ('9', 'bài báo viết về bác sĩ'), ('2005', 'tốt nghiệp Đại học Y Dược TP.HCM'), ('UBE', 'nội soi cột sống hai cổng')],
               pe='Báo chí viết về bác sĩ', ph='Những câu chuyện <em>đã lên báo.</em>',
               pp='Các bài dưới đây được website của bác sĩ biên soạn lại từ báo đã đăng, xếp từ mới đến cũ. Bấm vào từng bài để đọc đầy đủ.',
               more='Đọc trên website của bác sĩ ↗',
               q='“… sự cầu toàn là yêu cầu đầu tiên tôi đặt ra cho chính mình.”', qc='Bác sĩ Nguyễn Mạnh Hùng · Dân trí, 23.08.2024',
               ce='Quá trình công tác', pos='Vị trí', te='Đào tạo & giảng dạy',
               ie='Hoạt động học thuật quốc tế', ih='Chia sẻ chuyên môn <em>cùng đồng nghiệp quốc tế.</em>', aih='Tin tại AIH ↗',
               note='Nội dung trang được tóm tắt từ website của bác sĩ Nguyễn Mạnh Hùng (drnguyenmanhhung.manus.space) và các bài báo đã đăng. Trang chỉ giới thiệu về bác sĩ, không phải lời khuyên y khoa. Cần tư vấn hoặc đặt lịch khám, vui lòng liên hệ qua website của bác sĩ.',
               l1='Câu chuyện tên gọi DR. HUNG COFFEE', l2='Thư viện kiến thức của bác sĩ ↗'),
    'en': dict(eye='Articles about the doctor', h1='Dr. Nguyễn Mạnh Hùng. <em>Precise and dedicated.</em>',
               lead='Dr. Nguyễn Mạnh Hùng is a neurosurgery and spine surgeon (Specialist Level I) with more than 20 years of experience, focused on neurosurgery, spine surgery and minimally invasive techniques. This page gathers press stories about him, each with a short summary and a link to read it in full (in Vietnamese) on his website.',
               b1='The doctor’s website ↗', b2='Professional profile ↗',
               facts=[('20+', 'years in neurosurgery and spine surgery'), ('9', 'press stories about him'), ('2005', 'graduated in medicine in Ho Chi Minh City'), ('UBE', 'biportal endoscopic spine surgery')],
               pe='In the press', ph='Stories <em>told in the press.</em>',
               pp='Each story below was retold by his website from an article published in the Vietnamese press, newest first. Open a story to read it in full (in Vietnamese).',
               more='Read on his website ↗',
               q='“… perfectionism is the first requirement I set for myself.”', qc='Dr. Nguyễn Mạnh Hùng · Dân trí, 23.08.2024',
               ce='Career', pos='Position', te='Training & teaching',
               ie='International academic work', ih='Sharing expertise <em>with colleagues worldwide.</em>', aih='AIH news ↗',
               note='This page summarises Dr. Nguyễn Mạnh Hùng’s website (drnguyenmanhhung.manus.space) and published press articles. It introduces the doctor and is not medical advice. For consultations or appointments, please contact him through his website.',
               l1='The story behind the name DR. HUNG COFFEE', l2='The doctor’s knowledge library ↗'),
    'ja': dict(eye='医師に関する記事', h1='Nguyễn Mạnh Hùng医師。<em>正確さと献身。</em>',
               lead='Nguyễn Mạnh Hùng医師（専門医I級）は、脳神経外科・脊椎外科で20年以上の経験を持つ外科医で、脳神経外科手術、脊椎手術、低侵襲手術を専門としています。このページでは、医師について書かれた新聞記事を短い要約とともに紹介し、医師のウェブサイトで全文（ベトナム語）を読めるようリンクしています。',
               b1='医師のウェブサイト ↗', b2='経歴 ↗',
               facts=[('20+', '脳神経外科・脊椎外科での経験年数'), ('9', '医師に関する新聞記事'), ('2005', 'ホーチミン市で医学部を卒業'), ('UBE', '二孔式脊椎内視鏡手術')],
               pe='報道', ph='新聞が伝えた<em>ストーリー。</em>',
               pp='以下の記事は、ベトナムの新聞に掲載された記事を医師のウェブサイトが再構成したもので、新しい順に並べています。記事を開くと全文（ベトナム語）を読めます。',
               more='医師のサイトで読む ↗',
               q='「…完璧を求めることが、私が自分に課す最初の条件です。」', qc='Nguyễn Mạnh Hùng医師 · Dân trí、2024年8月23日',
               ce='経歴', pos='役職', te='学歴・研修・教育',
               ie='国際的な学術活動', ih='世界の医師たちと<em>専門知識を共有。</em>', aih='AIHのニュース ↗',
               note='このページは、Nguyễn Mạnh Hùng医師のウェブサイト（drnguyenmanhhung.manus.space）と掲載済みの新聞記事を要約したものです。医師の紹介を目的としており、医療上の助言ではありません。診察やご相談は、医師のウェブサイトからお問い合わせください。',
               l1='DR. HUNG COFFEEという名前の由来', l2='医師の医療知識ライブラリー ↗'),
    'zh': dict(eye='关于医生的文章', h1='Nguyễn Mạnh Hùng医生。<em>精准与尽心。</em>',
               lead='Nguyễn Mạnh Hùng医生（一级专科医师）是神经外科与脊柱外科医生，拥有20多年经验，专长于神经外科手术、脊柱手术和微创技术。本页汇集了报刊上关于他的文章，每篇附简短摘要，并链接到医生的网站阅读全文（越南语）。',
               b1='医生的网站 ↗', b2='专业履历 ↗',
               facts=[('20+', '年神经外科与脊柱外科经验'), ('9', '篇关于医生的报道'), ('2005', '毕业于胡志明市医药大学'), ('UBE', '双通道脊柱内镜')],
               pe='媒体报道', ph='报刊讲述的<em>故事。</em>',
               pp='以下文章均由医生的网站根据越南报刊已发表的报道改写，按时间由新到旧排列。点击即可阅读全文（越南语）。',
               more='在医生网站阅读 ↗',
               q='“……追求完美是我对自己的首要要求。”', qc='Nguyễn Mạnh Hùng医生 · Dân trí，2024年8月23日',
               ce='工作经历', pos='职位', te='教育、培训与教学',
               ie='国际学术活动', ih='与国际同行<em>分享专业经验。</em>', aih='AIH新闻 ↗',
               note='本页内容摘自Nguyễn Mạnh Hùng医生的网站（drnguyenmanhhung.manus.space）及已发表的报刊文章，旨在介绍医生，并非医疗建议。如需咨询或预约，请通过医生的网站联系。',
               l1='DR. HUNG COFFEE名称的由来', l2='医生的医学知识库 ↗'),
}

CSS = ('<style id="dh-bv">'
       '.dh-bv{list-style:none;margin:6px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}'
       '@media(max-width:980px){.dh-bv{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:620px){.dh-bv{grid-template-columns:1fr}}'
       '.dh-bv a{display:flex;flex-direction:column;gap:8px;height:100%;box-sizing:border-box;padding:18px 20px;background:var(--panel);'
       'border:1px solid var(--rule);border-radius:16px;color:var(--ink);text-decoration:none;box-shadow:var(--sh1);transition:border-color .2s,transform .2s}'
       '.dh-bv a:hover{border-color:var(--accent);transform:translateY(-2px)}'
       '.dh-bv a:focus-visible{outline:3px solid var(--moss);outline-offset:2px}'
       '.dh-bv small{font:600 .74rem/1.4 var(--body);letter-spacing:.06em;text-transform:uppercase;color:var(--accent)}'
       '.dh-bv b{font:700 1.05rem/1.38 var(--body)}'
       '.dh-bv span{color:var(--muted);font-size:.94rem;line-height:1.55}'
       '.dh-bv i{margin-top:auto;padding-top:4px;font-style:normal;font-weight:600;font-size:.9rem;color:var(--accent)}'
       '.dh-tl{list-style:none;margin:8px 0 0;padding:0;display:grid}'
       '.dh-tl li{display:grid;grid-template-columns:8.6em minmax(0,1fr);gap:12px;padding:11px 0;border-top:1px solid var(--rule)}'
       '.dh-tl li:first-child{border-top:0}'
       '.dh-tl time{font:700 .86rem/1.5 var(--body);color:var(--accent);font-variant-numeric:tabular-nums}'
       '.dh-tl b{display:block;font-weight:700;line-height:1.4}'
       '.dh-tl span{display:block;color:var(--muted);font-size:.93rem;line-height:1.5}'
       '.dh-tl .lnk{display:inline-block;margin-top:4px;font-size:.9rem}'
       '.dh-pos{margin:8px 0 4px;font-weight:600}'
       '.dh-q{margin:0;padding:22px 26px;border-left:3px solid var(--accent);background:var(--tint);border-radius:0 16px 16px 0;'
       'font:italic 600 clamp(1.25rem,2.6vw,1.6rem)/1.4 var(--sign);color:var(--ink)}'
       'html[lang^="ja"] .dh-q,html[lang^="zh"] .dh-q{font:600 clamp(1.1rem,2.2vw,1.35rem)/1.6 var(--body)}'
       '.dh-q cite{display:block;margin-top:10px;font:600 .86rem/1.4 var(--body);font-style:normal;color:var(--muted)}'
       '.dh-q cite a{color:inherit}'
       '@media(max-width:760px){.dh-g2{grid-template-columns:1fr}}'
       '@media(max-width:560px){.dh-tl li{grid-template-columns:1fr;gap:2px}}'
       '</style>')


def e(x):
    return H.escape(x, quote=False)


def ext(url, text, cls=''):
    return '<a' + (f' class="{cls}"' if cls else '') + f' href="{H.escape(url)}" target="_blank" rel="noopener">{text}</a>'


def content(lang, story_href):
    t = T[lang]
    out = ['<header class="p-head"><p class="eye">' + t['eye'] + '</p><h1>' + t['h1'] + '</h1>'
           '<p class="lead">' + e(t['lead']) + '</p><div class="cta">'
           + ext(SITE + '/', t['b1'], 'btn main') + ext(SITE + '/ve-bac-si', t['b2'], 'btn') + '</div></header>']
    out.append('<section class="facts">' + ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in t['facts']) + '</section>')
    cards = []
    for slug, src, date, cat, tx in ARTICLES:
        ti, su = tx[lang]
        cards.append('<li>' + ext(f'{SITE}/an-tuong-chuyen-mon/{slug}',
                                  f'<small>{e(src)} · {date} · {e(CAT[cat][lang])}</small><b>{e(ti)}</b><span>{e(su)}</span><i>{t["more"]}</i>') + '</li>')
    out.append('<section class="p-sec"><p class="eye">' + t['pe'] + '</p><h2 class="p-h2">' + t['ph'] + '</h2>'
               '<p>' + e(t['pp']) + '</p><ul class="dh-bv">' + ''.join(cards) + '</ul></section>')
    out.append('<section class="p-sec"><blockquote class="dh-q">' + e(t['q']) + '<cite>' + ext(DANTRI, e(t['qc'])) + '</cite></blockquote></section>')

    def tl(rows, links=False):
        li = []
        for row in rows:
            if links:
                when, url, tx = row
            else:
                (when, tx), url = row, ''
            b, s = tx[lang]
            li.append(f'<li><time>{when}</time><div><b>{e(b)}</b><span>{e(s)}</span>' + (ext(url, t['aih'], 'lnk') if url else '') + '</div></li>')
        return '<ul class="dh-tl">' + ''.join(li) + '</ul>'
    out.append('<section class="g2 dh-g2"><div class="box"><p class="eye">' + t['ce'] + '</p>'
               '<p class="dh-pos">' + t['pos'] + ('：' if lang in ('ja', 'zh') else ': ') + e(POSITION[lang]) + '</p>' + tl(CAREER) + '</div>'
               '<div class="box"><p class="eye">' + t['te'] + '</p>' + tl(TRAINING) + '</div></section>')
    out.append('<section class="p-sec"><p class="eye">' + t['ie'] + '</p><h2 class="p-h2">' + t['ih'] + '</h2>' + tl(INTL, links=True) + '</section>')
    out.append('<section class="p-sec"><p class="note">' + e(t['note']) + '</p><div class="lnks"><a class="lnk" href="' + story_href + '">'
               + e(t['l1']) + '</a>' + ext(SITE + '/kien-thuc', t['l2'], 'lnk') + '</div></section>')
    return '\n'.join(out) + '\n'
