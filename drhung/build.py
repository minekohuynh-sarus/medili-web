# Dựng web DR. HUNG COFFEE (caonguyendilinh.vn) từ mã web MeDili, chị Ngân 28/12/2026; tên thương hiệu viết đủ DR. HUNG COFFEE (29/12/2026).
# Chạy: python3 drhung/build.py   ->  ghi site-drhung/ (bản đầy đủ cho hosting caonguyendilinh.vn)
# Cùng vùng trồng, cùng xưởng rang, cùng nhà phân phối DSunfood, cùng dòng hàng và giá như MeDili; chỉ đổi thương hiệu:
#  1. chép mã web vào thư mục tạm, ẩn ảnh có chữ MeDili (drhung/cau-hinh.json, mục bo_anh), đổi liên hệ, đặt ảnh Dr.Hung
#     (drhung/assets, làm bằng drhung/anh.py) vào kho ảnh trước khi dựng
#  2. chạy art/build_manus.py trong thư mục tạm (dịch EN/JA/ZH như web MeDili)
#  3. trên bản đã dựng: bỏ phim, lịch MeDili 2027, trang Lên men tự thân (phim 3D mang logo MeDili), link Facebook MeDili;
#     đổi tên miền, tên thương hiệu, khẩu hiệu, màu và chữ ký; thêm đoạn câu chuyện tên gọi Dr.Hung; đổi tên tệp có chữ medili
#  4. kiểm tra: không còn chữ MeDili, không link hỏng, không ảnh thiếu
import os, re, json, shutil, subprocess, sys, tempfile, html as H, unicodedata
from urllib.parse import quote, unquote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bai_viet as BV   # trang Bài viết về Dr.Hung (29/12/2026)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
CFG = json.load(open(os.path.join(HERE, 'cau-hinh.json'), encoding='utf8'))
OUT = os.path.join(ROOT, 'site-drhung')
LANGS = ('en', 'ja', 'zh')
DOMAIN = CFG['ten_mien']
# tên thương hiệu luôn viết đủ "DR. HUNG COFFEE", không để "Dr.Hung" trống không (chị Ngân 29/12/2026);
# riêng tên in trên logo giữ đúng như logo, và khi nói về bác sĩ thì ghi tên bác sĩ Nguyễn Mạnh Hùng
BRAND = CFG['thuong_hieu']
LOGO_NAME = '€afé DR.HUNG de La Montagne’s'
TEXT_EXT = ('.html', '.json', '.xml', '.txt', '.js', '.css', '.svg', '.webmanifest')
DROP_IMG = set(CFG['bo_anh'])
# trang không đưa sang (tên trang tiếng Việt; bản EN/JA/ZH tra trong art/i18n/slugs.json)
DROP_PAGES = ['len-men-tu-than.html', 'lich-2027.html']
# tệp trong assets không đưa sang: phim, ảnh bìa và chương của phim, lịch MeDili
DROP_ASSET = re.compile(r'(v-[a-z0-9-]+|len-men-tu-than[a-z0-9-]*|lich-medili-2027[a-z0-9-]*)\.(mp4|jpg|webp|pdf)$', re.I)


def log(*a):
    print(*a, flush=True)


# ---------------- 1. thư mục tạm ----------------
def prepare(tmp):
    ign = shutil.ignore_patterns('node_modules', '__pycache__', '.git', '_new_pages.txt')
    for d in ('art', 'site-new3', 'site-live', 'artifact-files', 'run-check'):
        shutil.copytree(os.path.join(ROOT, d), os.path.join(tmp, d), ignore=ign)
    shutil.copytree(os.path.join(ROOT, 'site-new4'), os.path.join(tmp, 'site-new4'), ignore=shutil.ignore_patterns('quan-tri'))
    os.makedirs(os.path.join(tmp, 'artifact-main'), exist_ok=True)
    # ảnh Dr.Hung vào kho ảnh trước khi dựng (mã dựng đọc cỡ ảnh từ đây)
    src = os.path.join(HERE, 'assets')
    for f in os.listdir(src):
        if not f.startswith('_'):
            shutil.copy2(os.path.join(src, f), os.path.join(tmp, 'site-new4', 'assets', f))
    data = os.path.join(tmp, 'art', 'data')
    # thư viện ảnh vườn: ẩn ảnh bỏ và ảnh chưa có bản Dr.Hung (ảnh mới thêm sau này sẽ ẩn cho tới khi duyệt)
    p = os.path.join(data, 'anh-vuon.json')
    j = json.load(open(p, encoding='utf8'))
    have = {f[:-4] for f in os.listdir(src) if f.endswith('.jpg')}
    an = []
    for x in j['anh']:
        n = 'g-' + x['ten']
        if not x.get('an') and (n in DROP_IMG or n not in have):
            x['an'] = True; an.append(x['ten'])
    dropped_pages = set(DROP_PAGES)
    for g in j['nhom']:
        g['links'] = [l for l in g.get('links', []) if l[0] not in dropped_pages]
    json.dump(j, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    log('ảnh vườn ẩn thêm:', len(an), ', '.join(an))
    # liên hệ Dr.Hung (mã dựng tự thay trên mọi trang, cả bản dịch); tắt thanh thông báo của MeDili
    p = os.path.join(data, 'cai-dat.json')
    c = json.load(open(p, encoding='utf8'))
    c['lien_he'].update({k: v for k, v in CFG['lien_he'].items()})
    c['thong_bao'] = dict(c.get('thong_bao') or {}, bat=False)
    json.dump(c, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    # dải ảnh "Vào mùa ở vườn" trang chủ: ảnh máy cày có hai người mặc áo MeDili đổi sang ảnh xe xúc trong kho (chú thích đã có bản dịch)
    p = os.path.join(tmp, 'art', 'kit.py')
    s = open(p, encoding='utf8').read()
    old = "('p-sq-may-cay.jpg', 'Bao cà phê chất cao trên máy cày, hai người mặc áo MeDili đứng cạnh', 'Bao cà phê lên máy cày rời vườn.')"
    if old in s:
        s = s.replace(old, "('p-sq-trong-kho.jpg', 'Xe xúc làm việc trong kho cà phê dưới ánh đèn vàng', 'Trong kho, mùa thu hoạch.')")
    else:
        log('!! không thấy ảnh p-sq-may-cay trong art/kit.py: bước gỡ ảnh sẽ bỏ khung ảnh này')
    # tài khoản nhận chuyển khoản của Dr.Hung (drhung/cau-hinh.json "ngan_hang"); để trống thì trang Thanh toán không hiện mã QR
    # (chị Ngân 29/12/2026: bỏ hết DSunfood, tài khoản Farm MeDili chị gửi sau)
    bank = {k: NH.get(k, '') for k in ('bin', 'code', 'bank', 'acc', 'name')}
    s, n = re.subn(r'^BANK = dict\(.*$', lambda m: 'BANK = ' + repr(bank) + '   # Dr.Hung: drhung/cau-hinh.json', s, count=1, flags=re.M)
    if not n:
        raise SystemExit('Không thấy BANK trong art/kit.py')
    open(p, 'w', encoding='utf8').write(s)


def run_build(tmp):
    env = dict(os.environ, MEDILI_BO_DONG_GOI='1', TZ='Asia/Ho_Chi_Minh')
    r = subprocess.run([sys.executable, 'build_manus.py'], cwd=os.path.join(tmp, 'art'), env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    lines = r.stdout.splitlines()
    for l in lines:
        if l.startswith('!!') or 'Traceback' in l or 'Error' in l:
            log('  dựng:', l)
    if r.returncode:
        log('\n'.join(lines[-40:]))
        raise SystemExit('Dựng web lỗi')
    log('dựng xong:', lines[-1] if lines else '')


# ---------------- 2. gỡ phần tử ----------------
def _match_close(s, start, tag):
    """Vị trí ngay sau thẻ đóng khớp với thẻ mở <tag ...> tại start (đếm lồng nhau)."""
    rx = re.compile(r'<(/?)' + tag + r'\b[^>]*>', re.I)
    depth = 0
    for m in rx.finditer(s, start):
        if m.group(1): depth -= 1
        else: depth += 1
        if depth == 0:
            return m.end()
    return -1


def remove_el(s, start, tag):
    end = _match_close(s, start, tag)
    if end < 0: return s, False
    # bỏ luôn xuống dòng thừa
    if s[end:end + 1] == '\n' and (start == 0 or s[start - 1] == '\n'): end += 1
    return s[:start] + s[end:], True


def remove_all(s, open_rx, tag):
    """Gỡ mọi phần tử có thẻ mở khớp open_rx."""
    n = 0
    while True:
        m = re.search(open_rx, s)
        if not m: return s, n
        s2, ok = remove_el(s, m.start(), tag)
        if not ok: return s, n
        s, n = s2, n + 1


def enclosing(s, pos, tag):
    """Thẻ mở <tag> gần nhất chứa vị trí pos (chưa đóng trước pos)."""
    i = pos
    while True:
        i = s.rfind('<' + tag, 0, i)
        if i < 0: return -1
        if not re.match(r'<' + tag + r'[\s>]', s[i:i + len(tag) + 2]): continue
        end = _match_close(s, i, tag)
        if end > pos: return i


def drop_refs(s, names):
    """Gỡ khung ảnh/khối chứa ảnh bỏ (figure, a.box, li, picture), cuối cùng gỡ thẻ img/source lẻ."""
    n = 0
    for nm in names:
        rx = re.compile(r'(?:\.\./)?assets/' + re.escape(nm) + r'(?:-[a-z0-9]+)?\.(?:jpg|webp)')
        guard = 0
        while guard < 50:
            guard += 1
            m = rx.search(s)
            if not m: break
            done = False
            for tag in ('figure', 'li', 'picture'):
                st = enclosing(s, m.start(), tag)
                if st >= 0:
                    s, ok = remove_el(s, st, tag)
                    if ok: done = True; n += 1; break
            if done: continue
            st = enclosing(s, m.start(), 'a')
            if st >= 0 and re.match(r'<a[^>]*class="[^"]*\b(box|vtz|vth|vsb)\b', s[st:st + 300]):
                s, ok = remove_el(s, st, 'a'); n += 1; continue
            # thẻ img/source lẻ
            i = s.rfind('<', 0, m.start()); j = s.find('>', m.end())
            if i >= 0 and j > 0 and re.match(r'<(img|source)\b', s[i:i + 8]):
                s = s[:i] + s[j + 1:]; n += 1; continue
            # thuộc tính khác (og:image, data-…): thay bằng ảnh nền vườn
            s = s[:m.start()] + s[m.start():m.end()].replace(m.group(0).split('assets/')[1], 'bg-mua-vu.jpg') + s[m.end():]
            n += 1
    return s, n


def unlink_pages(s, targets):
    """Gỡ link tới trang bỏ: mục menu <li> gỡ cả mục; nút, ô gỡ cả khối; link trong câu chữ giữ chữ."""
    n = 0
    for t in targets:
        rx = re.compile(r'<a\b[^>]*\bhref="' + re.escape(t) + r'(?:#[^"]*)?"[^>]*>', re.I)
        guard = 0
        while guard < 200:
            guard += 1
            m = rx.search(s)
            if not m: break
            li = enclosing(s, m.start(), 'li')
            if li >= 0 and _match_close(s, li, 'li') - li < 400:
                s, _ = remove_el(s, li, 'li'); n += 1; continue
            p_open = s.rfind('<p', 0, m.start()); p_close = s.rfind('</p>', 0, m.start())
            in_text = p_open > p_close and re.match(r'<p[\s>]', s[p_open:p_open + 3]) and 'class="cta"' not in s[p_open:m.start()]
            if in_text and not re.search(r'class="[^"]*\b(btn|box|lnk)\b', m.group(0)):
                end = _match_close(s, m.start(), 'a')
                inner = s[m.end():end - 4]
                s = s[:m.start()] + inner + s[end:]; n += 1; continue
            s, _ = remove_el(s, m.start(), 'a'); n += 1
    return s, n


# ---------------- 3. đổi chữ ----------------
# trang Quán MeDili Café thành trang Điểm phân phối Dr.Hung (chị Ngân 29/12/2026: 143 Phạm Văn Hai là điểm phân phối, không gọi là quán)
SPECIAL = {'quan-medili.html': 'diem-phan-phoi.html', 'medili-cafe.html': 'distribution-point.html',
           'MeDiliカフェ.html': '販売拠点.html', 'MeDili咖啡馆.html': '经销点.html'}
SPECIAL.update({quote(k): quote(v) for k, v in list(SPECIAL.items())})
DPP = ('diem-phan-phoi.html', 'distribution-point.html', '販売拠点.html', '经销点.html')


def path_brand(p):
    for a, b in SPECIAL.items():
        p = p.replace(a, b)
    for a, b in (('MeCold-Brew', 'DrHung-Cold-Brew'), ('mecold-brew', 'drhung-cold-brew'), ('MePhin-Coffee', 'DrHung-Phin-Coffee'),
                 ('mephin-coffee', 'drhung-phin-coffee'), ('MeCold', 'DrHungCold'), ('mecold', 'drhungcold'), ('MePhin', 'DrHungPhin'),
                 ('mephin', 'drhungphin'), ('MeDili', 'DrHung'), ('Medili', 'DrHung'), ('MEDILI', 'DRHUNG'), ('medili', 'drhung')):
        p = p.replace(a, b)
    return p


BRAND_RX = re.compile(r'mecold|mephin|medili', re.I)
PATH_TOKEN = re.compile(r'[^\s"\'<>()=,]*?(?:MeDili|Medili|medili|MeCold|mecold|MePhin|mephin)[^\s"\'<>(),]*?\.(?:html|jpg|webp|png|pdf|mp4|json)\b')

SLOGAN = {'vi': 'Mê vị Di Linh', 'en': 'Devoted to the taste of Di Linh', 'ja': 'Di Linhの味に魅せられて', 'zh': '迷恋Di Linh的味道'}

CSS = [
    ('--ink:#4A2C1A', '--ink:#5C2D0E'),
    ('--accent:#9E3B26', '--accent:#8A5A1A'),
    ('--accent:#EC6E84', '--accent:#D9B45C'),
    ('--accent:#E27A5E', '--accent:#D9B45C'),
    ('--on-accent:#2A0A12', '--on-accent:#2B1607'),
    ('--sign:"Playfair Display",Georgia,serif', '--sign:"Cormorant Garamond",Georgia,serif'),
    ('family=Playfair+Display:ital,wght@1,600', 'family=Cormorant+Garamond:ital,wght@1,600;1,700'),
    ('"Playfair Display"', '"Cormorant Garamond"'),
    # đầu trang ảnh lớn (chữ trên ảnh): nút chính, chữ nhấn, dòng chữ nhỏ đổi sang vàng Dr.Hung
    ('background:#B9442A;border-color:#B9442A;color:#FFF6EC', 'background:#C9A84C;border-color:#C9A84C;color:#2B1607'),
    ('#B9442A', '#C9A84C'), ('#CC5536', '#D8BA62'), ('#F4B47C', '#E2C27C'), ('#F4CC97', '#E9D29A'),
]
# ảnh cả dòng của Dr.Hung là thẻ sản phẩm, không phải ảnh bao bì
WORDS = [('Bao bì Dr.Hung', 'Dòng sản phẩm Dr.Hung'), ('Dr.Hung packaging', 'The Dr.Hung range'),
         ('Dr.Hungのパッケージ', 'Dr.Hungのラインナップ'), ('Dr.Hung包装', 'Dr.Hung产品系列')]
DPP_RX = [   # câu nói 143 Phạm Văn Hai "đồng thời là quán" -> điểm phân phối
    (r'(Công ty TNHH Thực phẩm DSunfood tại 143 Phạm Văn Hai(?:, Tân Bình,)? là) (?:nhà|điểm) phân phối của Dr\.Hung ở TP\.HCM, đồng thời là €afé Dr\.Hung\. '
     r'Bạn có thể ghé uống một ly, hỏi thực đơn trong ngày hoặc trao đổi về việc cung cấp cà phê cho (quán(?:, nhà hàng, khách sạn)?)\.',
     r'\1 điểm phân phối cà phê Dr.Hung ở TP.HCM. Bạn có thể ghé mua cà phê, nhận đơn đã đặt trên web hoặc qua Zalo, hay trao đổi về việc cung cấp cà phê cho \2.'),
    (r"DSunfood Food Co\., Ltd\. at 143 Phạm Văn Hai(, Tân Bình,)? is Dr\.Hung's (?:distributor|distribution point) in Ho Chi Minh City and (?:is )?also €afé Dr\.Hung\. "
     r"Drop by for a cup, ask about the day's menu or talk about coffee supply for (your café|cafés, restaurants and hotels)\.",
     r"DSunfood Food Co., Ltd. at 143 Phạm Văn Hai\1 is the distribution point for Dr.Hung coffee in Ho Chi Minh City. "
     r"Drop by to buy coffee, pick up an order placed on the website or on Zalo, or talk about coffee supply for \2."),
    (r'143 Phạm Văn Hai(?:（Tân Bình）にある|の)DSunfood食品有限会社は、ホーチミン市におけるDr\.Hungの(?:販売元|販売拠点|販売代理店)であり、€afé Dr\.Hungでもあります。'
     r'一杯飲みに立ち寄ったり、その日のメニューを尋ねたり、(カフェ・レストラン・ホテル|カフェ)へのコーヒー供給について(?:ご相談いただけます|相談したりできます)。',
     r'143 Phạm Văn HaiのDSunfood食品有限会社は、ホーチミン市におけるDr.Hungコーヒーの販売拠点です。コーヒーのご購入、ウェブやZaloでご注文いただいた商品の受け取り、\1へのコーヒー供給のご相談にお立ち寄りください。'),
    (r'位于143 Phạm Văn Hai(?:（Tân Bình）)?的DSunfood食品有限责任公司，?是Dr\.Hung在胡志明市的(?:经销商|经销点)，同时也是€afé Dr\.Hung。'
     r'您可以来喝一杯、(?:询问当日菜单|问问当天的菜单)，或洽谈为(咖啡馆、餐厅、酒店|咖啡馆|您的咖啡馆)供应咖啡(?:的事宜)?。',
     r'位于143 Phạm Văn Hai的DSunfood食品有限责任公司是Dr.Hung咖啡在胡志明市的经销点。您可以来这里购买咖啡、领取在网站或通过Zalo预订的咖啡，或洽谈为\1供应咖啡的事宜。'),
]
DPP_WORDS = [
    ('Điểm phân phối tại TP.HCM và €afé Dr.Hung.', 'Điểm phân phối tại TP.HCM.'),
    ('Distribution point in Ho Chi Minh City and €afé Dr.Hung.', 'Distribution point in Ho Chi Minh City.'),
    ('ホーチミン市の販売拠点と€afé Dr.Hung。', 'ホーチミン市の販売拠点。'), ('胡志明市经销点及€afé Dr.Hung。', '胡志明市经销点。'),
    ('Chương 08 · Hẹn nhau ở Dr.Hung', 'Chương 08 · Điểm phân phối Dr.Hung'), ('Chapter 08 · Meet at Dr.Hung', 'Chapter 08 · Dr.Hung distribution point'),
    ('第8章 · Dr.Hungで会いましょう', '第8章 · Dr.Hungの販売拠点'), ('第8章 · 相约Dr.Hung', '第8章 · Dr.Hung经销点'),
    ('Một tách cà phê. <em>Một cuộc hẹn.</em>', 'Cà phê Dr.Hung <em>tại TP.HCM.</em>'),
    ('A cup of coffee. <em>A time to meet.</em>', 'Dr.Hung coffee <em>in Ho Chi Minh City.</em>'),
    ('一杯のコーヒー。<em>ひとつの約束。</em>', 'Dr.Hungのコーヒーを<em>ホーチミン市で。</em>'),
    ('一杯咖啡。<em>一次相约。</em>', 'Dr.Hung咖啡，<em>就在胡志明市。</em>'),
    # trang điểm phân phối: mô tả, thẻ địa chỉ, nút, đoạn HORECA (tiêu đề: DPP_TITLE)
    ('€afé Dr.Hung tại 143 Phạm Văn Hai, Tân Bình, TP.HCM: điểm phân phối của Dr.Hung, nơi uống cà phê, hỏi thực đơn trong ngày và trao đổi về việc cung cấp cà phê cho quán.',
     'Điểm phân phối cà phê Dr.Hung tại 143 Phạm Văn Hai, Tân Bình, TP.HCM: mua cà phê, nhận đơn đặt trên web hoặc qua Zalo và trao đổi về việc cung cấp cà phê cho quán.'),
    ("€afé Dr.Hung at 143 Phạm Văn Hai, Tân Bình, Ho Chi Minh City: Dr.Hung's distribution point, a place to drink coffee, ask about the day's menu and talk about coffee supply for your café.",
     "Dr.Hung coffee distribution point at 143 Phạm Văn Hai, Tân Bình, Ho Chi Minh City: buy coffee, pick up web and Zalo orders and talk about coffee supply for your café."),
    ('ホーチミン市Tân Bình、143 Phạm Văn Haiの€afé Dr.Hung：Dr.Hungの販売拠点で、コーヒーを飲んだり、その日のメニューを尋ねたり、カフェへのコーヒー供給について相談できる場所です。',
     'ホーチミン市Tân Bình、143 Phạm Văn HaiのDr.Hungコーヒー販売拠点：コーヒーのご購入、ウェブ・Zalo注文の受け取り、カフェへのコーヒー供給のご相談ができます。'),
    ('位于胡志明市Tân Bình郡143 Phạm Văn Hai的€afé Dr.Hung：Dr.Hung的经销点，可以喝咖啡、询问当日菜单，并洽谈为咖啡馆供应咖啡的事宜。',
     '位于胡志明市Tân Bình郡143 Phạm Văn Hai的Dr.Hung咖啡经销点：可购买咖啡、领取网站及Zalo订单，并洽谈为咖啡馆供应咖啡的事宜。'),
    ('<p class="eye">€afé Dr.Hung · 143 Phạm Văn Hai</p>', None),   # theo thứ tiếng, xem DPP_EYE
    ('<h3>€afé Dr.Hung · DSunfood</h3>', None),
    ('Nhắn Zalo đặt món', 'Nhắn Zalo đặt hàng'), ('Gọi để đặt món', 'Gọi để đặt hàng'), ('通过Zalo点单', '通过Zalo下单'), ('致电点单', '致电订购'),
    ('Ghé €afé Dr.Hung để nếm cà phê và trao đổi về giải pháp cho quầy pha của bạn.', 'Hẹn ghé điểm phân phối để nếm cà phê và trao đổi về giải pháp cho quầy pha của bạn.'),
    ('Visit €afé Dr.Hung to taste the coffee and talk about solutions for your bar.', 'Book a visit to our distribution point to taste the coffee and talk about solutions for your bar.'),
    ('€afé Dr.Hungでコーヒーを味わいながら、あなたのカウンターに合うソリューションをご相談ください。', 'ご予約のうえ販売拠点でコーヒーを味わいながら、あなたのカウンターに合うソリューションをご相談ください。'),
    ('到访€afé Dr.Hung品尝咖啡，并洽谈适合您吧台的解决方案。', '预约到访经销点品尝咖啡，并洽谈适合您吧台的解决方案。'),
    # câu chuyện mục 04 và các câu chơi chữ "Mê … Di Linh" của MeDili
    ('Điểm hẹn <em>ở 143 Phạm Văn Hai.</em>', 'Điểm phân phối <em>ở 143 Phạm Văn Hai.</em>'),
    ('Meet us <em>at 143 Phạm Văn Hai.</em>', 'Find us <em>at 143 Phạm Văn Hai.</em>'),
    ('待ち合わせは<em>143 Phạm Văn Haiで。</em>', '販売拠点は<em>143 Phạm Văn Haiに。</em>'),
    ('相约<em>143 Phạm Văn Hai。</em>', '经销点就在<em>143 Phạm Văn Hai。</em>'),
    ('Mê cà phê, <em>mê Cà Sẻ Di Linh.</em>', 'Cà phê từ ngọn núi, <em>gốc Cà Sẻ Di Linh.</em>'),
    ('In love with coffee, <em>in love with Origin Robusta Di Linh.</em>', 'Coffee from the mountain, <em>rooted in Origin Robusta Di Linh.</em>'),
    ('コーヒーに夢中、<em>Origin Robusta Di Linhに夢中。</em>', '山から届くコーヒー、<em>Origin Robusta Di Linhから。</em>'),
    ('迷恋咖啡，<em>迷恋Origin Robusta Di Linh。</em>', '来自山间的咖啡，<em>源自Origin Robusta Di Linh。</em>'),
    ('Mê cà phê, mê Di Linh.', 'Cà phê của bác sĩ Hùng, từ ngọn núi.'),
    ('In love with coffee, in love with Di Linh.', 'The doctor’s coffee, from the mountain.'),
    ('コーヒーに夢中、Di Linhに夢中。', '医師のコーヒー、山から。'), ('迷恋咖啡，迷恋Di Linh。', '医生的咖啡，来自山间。'),
    # bảng giao cold brew, link Quầy pha ở trang cold brew
    ('GrabMart, ShopeeFood, quán Dr.Hung, hoặc', 'GrabMart, ShopeeFood, điểm phân phối Dr.Hung, hoặc'),
    ('GrabMart, ShopeeFood, €afé Dr.Hung, or', 'GrabMart, ShopeeFood, the Dr.Hung distribution point, or'),
    ('GrabMart、ShopeeFood、€afé Dr.Hung、または', 'GrabMart、ShopeeFood、Dr.Hungの販売拠点、または'),
    ('GrabMart、ShopeeFood、€afé Dr.Hung，或', 'GrabMart、ShopeeFood、Dr.Hung经销点，或'),
    # giỏ hàng: nhận hàng tại 143 Phạm Văn Hai thay cho "nhận tại quán"
    ('Nhận tại quán thì ghi “Nhận tại quán”.', 'Nhận tại điểm phân phối thì ghi “Nhận tại 143 Phạm Văn Hai”.'),
    ('To pick up at the café, write “Pick up at café”.', 'To pick up at our distribution point, write “Pick up at 143 Phạm Văn Hai”.'),
    ('店舗で受け取る場合は「店舗受取」とご記入ください。', '販売拠点で受け取る場合は「143 Phạm Văn Haiで受取」とご記入ください。'),
    ('到店自取请填写“到店自取”。', '到经销点自取请填写“143 Phạm Văn Hai自取”。'),
    ('Quầy pha: cold brew tại quán', 'Quầy pha: công thức cold brew'), ('Brew Bar: cold brew at the café', 'Brew Bar: the cold brew recipe'),
    ('ブリューバー：カフェのコールドブリュー', 'ブリューバー：コールドブリューのレシピ'), ('冲煮吧台：店内冷萃', '冲煮吧台：冷萃配方'),
]
# ---- chị Ngân 29/12/2026: bỏ hết thông tin DSunfood, thay bằng "Sản xuất: Farm MeDili Specialty Coffee" ----
FARM = CFG.get('san_xuat') or 'Farm MeDili Specialty Coffee'
NH = CFG.get('ngan_hang') or {}
BANK_ON = bool(NH.get('bin') and NH.get('acc'))
PHONE = CFG['lien_he']['dien_thoai']
CO = {'vi': 'Công ty TNHH Thực phẩm DSunfood', 'en': 'DSunfood Food Co., Ltd.', 'ja': 'DSunfood食品有限会社', 'zh': 'DSunfood食品有限责任公司'}
SX_RX = [
    # chân trang: cột Phân phối · DSunfood thành Sản xuất · Farm MeDili
    (r'<p class="mf-t">Phân phối · DSunfood</p><p>Công ty TNHH Thực phẩm DSunfood<br>([^<]*)</p><p>Vườn &amp; xưởng rang<br>([^<]*)</p>',
     '<p class="mf-t">Sản xuất · Farm MeDili</p><p>' + FARM + '<br>Vườn &amp; xưởng rang: \\2</p><p>Điểm phân phối<br>\\1</p>'),
    (r'<p class="mf-t">Distribution · DSunfood</p><p>DSunfood Food Co\., Ltd\.<br>([^<]*)</p><p>Farm &amp; roastery<br>([^<]*)</p>',
     '<p class="mf-t">Production · Farm MeDili</p><p>' + FARM + '<br>Farm &amp; roastery: \\2</p><p>Distribution point<br>\\1</p>'),
    (r'<p class="mf-t">販売元 · DSunfood</p><p>DSunfood食品有限会社<br>([^<]*)</p><p>農園・焙煎所<br>([^<]*)</p>',
     '<p class="mf-t">生産 · Farm MeDili</p><p>' + FARM + '<br>農園・焙煎所：\\2</p><p>販売拠点<br>\\1</p>'),
    (r'<p class="mf-t">经销 · DSunfood</p><p>DSunfood食品有限责任公司<br>([^<]*)</p><p>庄园与烘焙厂<br>([^<]*)</p>',
     '<p class="mf-t">生产 · Farm MeDili</p><p>' + FARM + '<br>庄园与烘焙厂：\\2</p><p>经销点<br>\\1</p>'),
    # khối liên hệ cuối trang
    (r'Phân phối: Công ty TNHH Thực phẩm DSunfood, ([^<]*?)\.<br>Vườn và xưởng rang: ([^<]*?)\.',
     'Sản xuất: ' + FARM + ', \\2.<br>Điểm phân phối: \\1.'),
    (r'Distributor: DSunfood Food Co\., Ltd\., ([^<]*?)\.<br>Farm and roastery: ([^<]*?)\.',
     'Production: ' + FARM + ', \\2.<br>Distribution point: \\1.'),
    (r'販売元：DSunfood食品有限会社、([^<]*?)。<br>農園・焙煎所：([^<]*?)。', '生産：' + FARM + '、\\2。<br>販売拠点：\\1。'),
    (r'经销商：DSunfood食品有限责任公司，([^<]*?)。<br>庄园与烘焙厂：([^<]*?)。', '生产：' + FARM + '，\\2。<br>经销点：\\1。'),
    # trang Điểm phân phối: câu giới thiệu
    (r'Công ty TNHH Thực phẩm DSunfood tại 143 Phạm Văn Hai(?:, Tân Bình,)? là', '143 Phạm Văn Hai, Tân Bình là'),
    (r'DSunfood Food Co\., Ltd\. at 143 Phạm Văn Hai(?:, Tân Bình,)? is', '143 Phạm Văn Hai, Tân Bình, is'),
    (r'143 Phạm Văn HaiのDSunfood食品有限会社は、', '143 Phạm Văn Hai（Tân Bình）は、'),
    (r'位于143 Phạm Văn Hai的DSunfood食品有限责任公司是', '143 Phạm Văn Hai（Tân Bình）是'),
    # trang Chính sách: khối liên hệ
    (r'<h3>(?:Công ty TNHH Thực phẩm DSunfood · phân phối Dr\.Hung)</h3><p>(143 [^<]*)</p>', '<h3>' + FARM + ' · sản xuất Dr.Hung</h3><p>Điểm phân phối: \\1</p>'),
    (r'<h3>(?:DSunfood Food Co\., Ltd\. · Dr\.Hung distributor)</h3><p>(143 [^<]*)</p>', '<h3>' + FARM + ' · Dr.Hung producer</h3><p>Distribution point: \\1</p>'),
    (r'<h3>(?:DSunfood食品有限会社 · Dr\.Hung販売元)</h3><p>(143 [^<]*)</p>', '<h3>' + FARM + ' · Dr.Hung生産元</h3><p>販売拠点：\\1</p>'),
    (r'<h3>(?:DSunfood食品有限责任公司 · Dr\.Hung经销商)</h3><p>(143 [^<]*)</p>', '<h3>' + FARM + ' · Dr.Hung生产方</h3><p>经销点：\\1</p>'),
    # bảo mật: đơn vị vận hành
    (r'Đơn vị vận hành: Công ty TNHH Thực phẩm DSunfood, 143 Phạm Văn Hai, Phường Tân Sơn Nhất, Quận Tân Bình, TP\.HCM',
     'Đơn vị vận hành: ' + FARM + ', Thôn 11, Xã Di Linh, Lâm Đồng'),
    (r'Operator: DSunfood Food Co\., Ltd\., 143 Phạm Văn Hai, Phường Tân Sơn Nhất, Quận Tân Bình, TP\.HCM',
     'Operator: ' + FARM + ', Thôn 11, Xã Di Linh, Lâm Đồng'),
    (r'運営：DSunfood食品有限会社、143 Phạm Văn Hai, Phường Tân Sơn Nhất, Quận Tân Bình, TP\.HCM', '運営：' + FARM + '、Thôn 11, Xã Di Linh, Lâm Đồng'),
    (r'运营方：DSunfood食品有限责任公司，143 Phạm Văn Hai, Phường Tân Sơn Nhất, Quận Tân Bình, TP\.HCM', '运营方：' + FARM + '，Thôn 11, Xã Di Linh, Lâm Đồng'),
]
SX_WORDS = [
    # ô địa điểm (trang chủ, HORECA, Đồng hành, Liên hệ)
    ('<span class="k">Vườn &amp; xưởng rang</span>', '<span class="k">Sản xuất · ' + FARM + '</span>'),
    ('<span class="k">Farm &amp; roastery</span>', '<span class="k">Production · ' + FARM + '</span>'),
    ('<span class="k">農園と焙煎所</span>', '<span class="k">生産 · ' + FARM + '</span>'),
    ('<span class="k">庄园与烘焙厂</span>', '<span class="k">生产 · ' + FARM + '</span>'),
    ('Phân phối · Công ty TNHH Thực phẩm DSunfood', 'Điểm phân phối'), ('Distribution · DSunfood Food Co., Ltd.', 'Distribution point'),
    ('販売 · DSunfood食品有限会社', '販売拠点'), ('经销 · DSunfood食品有限责任公司', '经销点'),
    ('<h3>Điểm phân phối · DSunfood</h3>', '<h3>Điểm phân phối Dr.Hung</h3>'), ('<h3>Distribution point · DSunfood</h3>', '<h3>Dr.Hung distribution point</h3>'),
    ('<h3>販売拠点 · DSunfood</h3>', '<h3>Dr.Hung販売拠点</h3>'), ('<h3>经销点 · DSunfood</h3>', '<h3>Dr.Hung经销点</h3>'),
    # hóa đơn VAT: bỏ tên đơn vị xuất
    ('Hóa đơn VAT do Công ty TNHH Thực phẩm DSunfood xuất. Cần hóa đơn, bạn gửi', 'Cần hóa đơn VAT, bạn gửi'),
    ('VAT invoices are issued by DSunfood Food Co., Ltd. If you need an invoice, send', 'If you need a VAT invoice, send'),
    ('VAT請求書はDSunfood食品有限会社が発行します。必要な場合は、', 'VAT請求書が必要な場合は、'),
    ('增值税发票由DSunfood食品有限责任公司开具。如需发票，', '如需增值税发票，'),
    (' Hóa đơn VAT do Công ty TNHH Thực phẩm DSunfood xuất.', ''), (' VAT invoices are issued by DSunfood Food Co., Ltd.', ''),
    ('VAT請求書はDSunfood食品有限会社が発行します。', ''), ('增值税发票由DSunfood食品有限责任公司开具。', ''),
    # nhãn phụ mẫu và hồ sơ bán hàng ở trang Cold Brew
    ('……/DSUNFOOD/', '……/FARMMEDILI/'),
    ('Công ty TNHH Thực phẩm DSunfood, ${ADDR}. ĐT ${PHONE}.', FARM + ', ${ADDR_FARM}. ĐT ${PHONE}.'),
    ('DSunfood Food Co., Ltd., ${ADDR}. Tel. ${PHONE}.', FARM + ', ${ADDR_FARM}. Tel. ${PHONE}.'),
    ('DSunfood食品有限会社、${ADDR}。電話 ${PHONE}。', FARM + '、${ADDR_FARM}。電話 ${PHONE}。'),
    ('DSunfood食品有限责任公司，${ADDR}。电话 ${PHONE}。', FARM + '，${ADDR_FARM}。电话 ${PHONE}。'),
    ('Công ty TNHH Thực phẩm DSunfood đứng tên tổ chức', FARM + ' đứng tên tổ chức'),
    ('DSunfood Food Co., Ltd. is named as the organization', FARM + ' is named as the organization'),
    ('DSunfood食品有限会社が製品の責任組織', FARM + 'が製品の責任組織'), ('DSunfood食品有限责任公司作为产品责任单位', FARM + '作为产品责任单位'),
    # sơ đồ Từ vườn đến ly
    ('DSunfood, 143 Phạm Văn Hai, TP.HCM', '143 Phạm Văn Hai, TP.HCM'), ('DSunfood, 143 Phạm Văn Hai, Ho Chi Minh City', '143 Phạm Văn Hai, Ho Chi Minh City'),
    ('DSunfood、143 Phạm Văn Hai、ホーチミン市', '143 Phạm Văn Hai、ホーチミン市'), ('DSunfood，143 Phạm Văn Hai，胡志明市', '143 Phạm Văn Hai，胡志明市'),
    # tin giá tiêu
    ('Vườn Rừng Di Linh của DSunFood được chọn', 'Vườn Rừng Di Linh được chọn'),
    ('Vườn Rừng Di Linh whole black pepper line from DSunFood is selected', 'Vườn Rừng Di Linh whole black pepper line is selected'),
    ('DSunFoodの黒胡椒（ホール）Vườn Rừng Di Linhシリーズ', '黒胡椒（ホール）Vườn Rừng Di Linhシリーズ'),
    ('DSunFood的Vườn Rừng Di Linh整粒黑胡椒系列', 'Vườn Rừng Di Linh整粒黑胡椒系列'),
]
# trang Thanh toán: câu nói tiền vào tài khoản DSunfood
if BANK_ON:
    _ten = NH.get('ten_hien_thi') or FARM
    SX_PAY = [
        (r'Tiền chuyển vào tài khoản Công ty TNHH Thực phẩm DSunfood, đơn vị phân phối Dr\.Hung\.', 'Tiền chuyển vào tài khoản ' + _ten + '.'),
        (r"The money goes to the account of DSunfood Food Co\., Ltd\., Dr\.Hung(?:'|’)s distributor\.", 'The money goes to the account of ' + _ten + '.'),
        (r'お振込先は、Dr\.Hungの販売元であるDSunfood食品有限会社の口座です。', 'お振込先は' + _ten + 'の口座です。'),
        (r'款项转入Dr\.Hung经销商DSunfood食品有限责任公司的账户。', '款项转入' + _ten + '的账户。'),
        (r'Dr\.Hung chỉ nhận chuyển khoản vào tài khoản Công ty TNHH Thực phẩm DSunfood ghi trên trang này\.', 'Dr.Hung chỉ nhận chuyển khoản vào tài khoản ' + _ten + ' ghi trên trang này.'),
        (r'Dr\.Hung only accepts transfers to the DSunfood Food Co\., Ltd\. account shown on this page\.', 'Dr.Hung only accepts transfers to the ' + _ten + ' account shown on this page.'),
        (r'Dr\.Hungへのお振込は、このページに記載のDSunfood食品有限会社の口座でのみ受け付けます。', 'Dr.Hungへのお振込は、このページに記載の' + _ten + 'の口座でのみ受け付けます。'),
        (r'Dr\.Hung只接受转入本页所示DSunfood食品有限责任公司账户的款项。', 'Dr.Hung只接受转入本页所示' + _ten + '账户的款项。'),
    ]
else:
    SX_PAY = [
        (r'(<p class="lead" id="tt-lead">)[^<]*DSunfood[^<]*(</p>)', None),   # theo thứ tiếng, xem SX_LEAD
        (r'Dr\.Hung chỉ nhận chuyển khoản vào tài khoản Công ty TNHH Thực phẩm DSunfood ghi trên trang này\.',
         'Dr.Hung chỉ nhận chuyển khoản vào tài khoản do Dr.Hung gửi qua Zalo ' + PHONE + '.'),
        (r'Dr\.Hung only accepts transfers to the DSunfood Food Co\., Ltd\. account shown on this page\.',
         'Dr.Hung only accepts transfers to the account Dr.Hung sends you on Zalo (' + PHONE + ').'),
        (r'Dr\.Hungへのお振込は、このページに記載のDSunfood食品有限会社の口座でのみ受け付けます。',
         'Dr.Hungへのお振込は、Dr.HungがZalo（' + PHONE + '）でお知らせする口座でのみ受け付けます。'),
        (r'Dr\.Hung只接受转入本页所示DSunfood食品有限责任公司账户的款项。', 'Dr.Hung只接受转入Dr.Hung通过Zalo（' + PHONE + '）告知的账户的款项。'),
        (r'Chuyển khoản ngay bằng mã QR khi đặt hàng \(app ngân hàng, MoMo, ZaloPay\), hoặc trả tiền mặt khi nhận hàng\.',
         'Chuyển khoản theo thông tin Dr.Hung gửi qua Zalo, hoặc trả tiền mặt khi nhận hàng.'),
        (r'Pay by bank transfer with a QR code when you order \(banking app, MoMo, ZaloPay\), or pay cash on delivery\.',
         'Pay by bank transfer using the details Dr.Hung sends you on Zalo, or pay cash on delivery.'),
        (r'ご注文時にQRコードで銀行振込（銀行アプリ、MoMo、ZaloPay）いただくか、代金引換（現金）でお支払いください。',
         'Dr.HungがZaloでお知らせする口座へのお振込、または代金引換（現金）でお支払いください。'),
        (r'下单时扫描二维码银行转账（银行应用、MoMo、ZaloPay），或货到付款（现金）。', '按Dr.Hung通过Zalo告知的账户银行转账，或货到付款（现金）。'),
        # chưa có mã QR: bỏ dòng lưu ý về mã QR
        (r'<li>Mã QR dùng với app ngân hàng và ví điện tử tại Việt Nam\.[^<]*</li>', ''),
        (r'<li>The QR code works with banking and e-wallet apps in Vietnam\.[^<]*</li>', ''),
        (r'<li>QRコードはベトナム国内の銀行アプリと電子ウォレットで使えます。[^<]*</li>', ''),
        (r'<li>二维码适用于越南境内的银行应用和电子钱包。[^<]*</li>', ''),
    ]
SX_LEAD = {'vi': 'Bạn nhắn Zalo ' + PHONE + ' để nhận thông tin chuyển khoản, hoặc trả tiền mặt khi nhận hàng.',
           'en': 'Message us on Zalo (' + PHONE + ') for the transfer details, or pay cash on delivery.',
           'ja': 'お振込先はZalo（' + PHONE + '）でお知らせします。代金引換（現金）でもお支払いいただけます。',
           'zh': '请通过Zalo（' + PHONE + '）联系我们获取转账信息，或选择货到付款（现金）。'}


def san_xuat(s, lang):
    if 'DSunfood' not in s and 'DSunFood' not in s and 'DSUNFOOD' not in s:
        return s
    for rx, rep in SX_RX:
        s = re.sub(rx, rep, s)
    for a, b in SX_WORDS:
        s = s.replace(a, b)
    for rx, rep in SX_PAY:
        if rep is None:
            s = re.sub(rx, lambda m: m.group(1) + SX_LEAD[lang] + m.group(2), s)
        else:
            s = re.sub(rx, rep, s)
    return s


DPP_TITLE = {'vi': 'Điểm phân phối Dr.Hung · 143 Phạm Văn Hai', 'en': 'Dr.Hung distribution point · 143 Phạm Văn Hai',
             'ja': 'Dr.Hung販売拠点 · 143 Phạm Văn Hai', 'zh': 'Dr.Hung经销点 · 143 Phạm Văn Hai'}
DPP_EYE = {'vi': 'Điểm phân phối', 'en': 'Distribution point', 'ja': '販売拠点', 'zh': '经销点'}
DPP_LINK = {   # chữ của link tới trang điểm phân phối
    'vi': {'Quán €afé Dr.Hung': 'Điểm phân phối Dr.Hung', 'Quán Dr.Hung': 'Điểm phân phối', 'Hẹn nhau ở Dr.Hung': 'Ghé điểm phân phối', 'Ghé €afé Dr.Hung': 'Ghé điểm phân phối'},
    'en': {'€afé Dr.Hung': 'Distribution point', 'Our Café': 'Distribution point', 'Meet at Dr.Hung': 'Visit our distribution point', 'Visit €afé Dr.Hung': 'Visit our distribution point'},
    'ja': {'€afé Dr.Hungの店舗': 'Dr.Hungの販売拠点', 'カフェ': '販売拠点', 'Dr.Hungで会いましょう': '販売拠点へ', '€afé Dr.Hungへ': '販売拠点へ'},
    'zh': {'€afé Dr.Hung门店': 'Dr.Hung经销点', '咖啡馆': '经销点', '相约Dr.Hung': '到访经销点', '到访€afé Dr.Hung': '到访经销点'},
}


def diem_phan_phoi(s, lang, is_html):
    for rx, rep in DPP_RX:
        s = re.sub(rx, rep, s)
    s = s.replace('€afé Dr.Hung Phạm Văn Hai', DPP_TITLE[lang])   # <title>, og:title, mục tìm kiếm
    for a, b in DPP_WORDS:
        if b is None:
            k = DPP_EYE[lang]
            b = a.replace('€afé Dr.Hung', k)
        s = s.replace(a, b)
    if not is_html:
        return s
    m = DPP_LINK[lang]
    def fix(mm):
        inner = mm.group(2)
        t = re.sub(r'<[^>]+>', '', inner).strip()
        return mm.group(1) + inner.replace(t, m[t]) + '</a>' if t in m else mm.group(0)
    names = '|'.join(map(re.escape, DPP + tuple(quote(x) for x in DPP)))
    s = re.sub(r'(<a\b[^>]*\bhref="(?:https://(?:www\.)?' + re.escape(DOMAIN) + r'/)?(?:\.\./)?(?:[a-z]{2}/)?(?:' + names + r')(?:#[^"]*)?"[^>]*>)(.*?)</a>', fix, s, flags=re.S)
    # trang điểm phân phối: bỏ phần thực đơn đồ uống của quán
    if 'class="box menu"' in s:
        for mm in list(re.finditer(r'<section class="split">', s))[::-1]:
            end = _match_close(s, mm.start(), 'section')
            if end > 0 and 'class="box menu"' in s[mm.start():end]:
                s, _ = remove_el(s, mm.start(), 'section')
    return s


def brand_text(s, lang):
    fb = 'https://www.facebook.com/share/192oMLdBnq/'
    # Facebook MeDili: gỡ nút, gỡ khỏi sameAs
    s, _ = remove_all(s, r'<a\b[^>]*href="' + re.escape(fb) + r'"[^>]*>', 'a')
    s = re.sub(r'"' + re.escape(fb) + r'",?\s*', '', s).replace(',]', ']')
    # tên miền
    s = s.replace('medili[.]vn', DOMAIN.replace('.', '[.]')).replace('www.medili.vn', 'www.' + DOMAIN).replace('medili.vn', DOMAIN)
    # đường dẫn tệp có tên thương hiệu
    s = PATH_TOKEN.sub(lambda m: path_brand(m.group(0)), s)
    # mã đơn: MD… -> DH… để biết đơn đến từ web Dr.Hung
    s = s.replace("return 'MD'+p(d.getDate())", "return 'DH'+p(d.getDate())")
    s = re.sub(r'\bMD-(?=[A-Z]+\d*-[A-Z0-9])', 'DH-', s)   # mã lô nhân xanh MD-… (MeDili) -> DH-…
    # khẩu hiệu
    for l, t in SLOGAN.items():
        s = s.replace(t, CFG['khau_hieu'][l])
    s = s.replace('M\\xCA V\\u1ECA DI LINH', 'CAO NGUY\\xCAN DI LINH').replace('MÊ VỊ DI LINH', 'CAO NGUYÊN DI LINH')
    # tên sản phẩm, thương hiệu
    for a, b in (('MeCold Brew', 'Dr.Hung Cold Brew'), ('MePhin Coffee', 'Dr.Hung Phin Coffee'), ('MeCold', 'Dr.Hung Cold'),
                 ('MePhin', 'Dr.Hung Phin'), ('MeDili Café', '€afé Dr.Hung'), ('MeDili Cafe', '€afé Dr.Hung'),
                 ('MeDili', 'Dr.Hung'), ('Medili', 'Dr.Hung'), ('MEDILI', 'DR.HUNG'), ('medili', 'drhung')):
        s = s.replace(a, b)
    for a, b in CSS + WORDS:
        s = s.replace(a, b)
    return logo_tags(s)


def brand_all(s, lang, is_html):
    return san_xuat(diem_phan_phoi(brand_text(s, lang), lang, is_html), lang)


# ---------------- tên thương hiệu viết đủ: DR. HUNG COFFEE (chị Ngân 29/12/2026) ----------------
# chạy sau cùng trên mọi tệp chữ; "Dr.Hung" có dấu chấm chỉ có trong chữ hiển thị (tên tệp, link viết DrHung/drhung, không đụng tới)
BRAND_FIX = [
    # hộp hàng vẽ 3D ở trang máy cold brew: tên dài hơn nên thu nhỏ chữ cho vừa mặt hộp
    (re.compile(r'style="font-size:6\.6px">DR\.HUNG</text>'), 'style="font-size:4.2px">' + BRAND + '</text>'),
    (re.compile(r'€afé Dr\.Hung(?! de La Montagne)'), 'Dr.Hung'),
    (re.compile(r'Dr\.Hung Phin Coffee'), BRAND + ' Phin'),
    (re.compile(r'Dr\.Hung ?(?:Coffee|coffee|COFFEE)\b'), BRAND),
    (re.compile(r'(?<![Tt]úi thơm )[Cc]à phê Dr\.Hung'), BRAND),                 # "điểm phân phối cà phê Dr.Hung" -> "điểm phân phối DR. HUNG COFFEE"
    (re.compile(r'Dr\.Hung(?=コーヒーの香り)'), BRAND + ' '),
    (re.compile(r'Dr\.Hung(?:の)?コーヒー'), BRAND),
    (re.compile(r'Dr\.Hung(?=咖啡香包)'), BRAND + ' '),
    (re.compile(r'Dr\.Hung(?:的)?咖啡'), BRAND),
    (re.compile(r'DR\.HUNG(?! COFFEE| de La Montagne)'), BRAND),
    (re.compile(r'Dr\.Hung(?! de La Montagne)'), BRAND),
]
BARE_RX = re.compile(r'Dr\.\s?H[uù]ng(?!\s?COFFEE)|\bDr\s+H[uù]ng|DR\.\s?HUNG(?! COFFEE| de La Montagne)')


def ten_thuong_hieu(s):
    for rx, b in BRAND_FIX:
        s = rx.sub(b, s)
    return s


def nbsp_brand(s):
    """Ở chân trang và menu Tất cả trang (cột hẹp), không ngắt dòng giữa tên DR. HUNG COFFEE."""
    nb = BRAND.replace(' ', '&nbsp;')
    seg = lambda m: m.group(0).replace(BRAND, nb)
    s = re.sub(r'<footer class="mf">.*?</footer>', seg, s, flags=re.S)
    return re.sub(r'<nav class="mh-pan".*?</nav>', seg, s, flags=re.S)


def ten_thuong_hieu_all():
    n = 0
    for d, ds, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith(TEXT_EXT): continue
            p = os.path.join(d, f)
            s = open(p, encoding='utf8').read()
            t = ten_thuong_hieu(s)
            if f.endswith('.html'):
                t = nbsp_brand(t)
            if t != s:
                open(p, 'w', encoding='utf8').write(t); n += 1
    log(f'tên thương hiệu viết đủ "{BRAND}": {n} tệp')


# logo huy hiệu (Option 3, rộng/cao ~1,47): cỡ ô ảnh logo trên trang, chiều cao logo đầu trang
LOGO_AR = 4506 / 3072
LOGO_W = {'lgK': 170, 'lgk': 150, 'lgL': 180, 'lgD': 180}
LOGO_CSS = ('<style id="dh-logo">.mh-lg{height:44px!important;width:auto!important}'
            '@media(max-width:900px){.mh-lg{height:40px!important}}@media(max-width:600px){.mh-lg{height:38px!important}}'
            '@media(max-width:374px){.mh-lg{height:34px!important}}.phero .lgk{width:min(150px,40vw)!important}</style>')


def logo_tags(s):
    def fix(m):
        tag = m.group(0)
        cls = re.search(r'class="([^"]*)"', tag).group(1).split()
        if 'mh-lg' in cls: w, h = round(44 * LOGO_AR), 44
        else:
            k = next((c for c in cls if c in LOGO_W), None)
            if not k: return tag
            w = LOGO_W[k]; h = round(w / LOGO_AR)
        tag = re.sub(r'\swidth="\d+"', f' width="{w}"', tag)
        return re.sub(r'\sheight="\d+"', f' height="{h}"', tag)
    s = re.sub(r'<img\b[^>]*src="(?:\.\./)?assets/logo-(?:chu-)?(?:mau|kem)\.png"[^>]*>', fix, s)
    if '</head>' in s and 'id="dh-logo"' not in s:
        s = s.replace('</head>', LOGO_CSS + '</head>', 1)
    return s


STORY = {   # tên gọi: thương hiệu DR. HUNG COFFEE, logo €afé DR.HUNG de La Montagne’s; nói về bác sĩ thì ghi đủ tên
    'vi': ('Tên gọi ' + BRAND, 'Cà phê của bác sĩ Hùng, <em>từ ngọn núi.</em>',
           ['Hơn một thế kỷ trước, bác sĩ người Pháp Alexandre Yersin băng rừng khám phá cao nguyên Lâm Đồng. Tiếp nối tinh thần yêu thiên nhiên ấy, bác sĩ Nguyễn Mạnh Hùng, một người mê núi rừng, gắn bó với vườn cà phê ở Di Linh.',
            'Trên logo ' + LOGO_NAME + ', chữ € thay cho chữ C là lời tri ân cội nguồn châu Âu của hành trình khám phá cao nguyên. Còn “de La Montagne’s” nghĩa là “Cà phê của bác sĩ Hùng từ ngọn núi”: vườn nằm ở độ cao khoảng 1.000 m, trên đất đỏ bazan Di Linh.']),
    'en': ('The name ' + BRAND, 'The doctor’s coffee, <em>from the mountain.</em>',
           ['More than a century ago, the French physician Alexandre Yersin crossed the forests to explore the Lâm Đồng highlands. Carrying on that love of nature, Dr. Nguyễn Mạnh Hùng, a doctor drawn to the mountains, tends a coffee farm in Di Linh.',
            'On the ' + LOGO_NAME + ' logo, the € in place of the C honours the European roots of that journey into the highlands. “de La Montagne’s” means “the doctor’s coffee from the mountain”: the farm sits at about 1,000 m, on the red basalt soil of Di Linh.']),
    'ja': (BRAND + 'という名前', '医師のコーヒー、<em>山から。</em>',
           ['百年以上前、フランス人医師アレクサンドル・イェルサンは森を越えてラムドン高原を探検しました。その自然を愛する心を受け継ぎ、山を愛するNguyễn Mạnh Hùng医師がDi Linhのコーヒー農園を営んでいます。',
            LOGO_NAME + 'のロゴで、Cの代わりの€は、高原への旅のヨーロッパのルーツへの感謝のしるしです。「de La Montagne’s」は「山から届く医師のコーヒー」という意味。農園は標高約1,000 m、Di Linhの赤い玄武岩土壌の上にあります。']),
    'zh': (BRAND + ' 的由来', '医生的咖啡，<em>来自山间。</em>',
           ['一百多年前，法国医生亚历山大·耶尔森穿越丛林，探索林同高原。秉承这份对自然的热爱，热爱山林的Nguyễn Mạnh Hùng医生在Di Linh照料着一片咖啡园。',
            '在' + LOGO_NAME + '的标志上，以€代替C，是向这段高原探索之旅的欧洲渊源致敬。“de La Montagne’s”意为“来自山间的医生的咖啡”：咖啡园海拔约1,000米，坐落在Di Linh的红色玄武岩土壤上。']),
}


def add_story(s, lang):
    m = re.search(r'<section class="facts"[^>]*>', s)
    if not m: return s, False
    end = _match_close(s, m.start(), 'section')
    eye, h2, ps = STORY[lang]
    sec = ('\n<section class="p-sec dh-ten">\n <p class="eye">' + eye + '</p>\n <h2 class="p-h2">' + h2 + '</h2>\n'
           + ''.join(' <p>' + p + '</p>\n' for p in ps)
           + ' <div class="lnks"><a class="lnk" href="' + BV.DRP[lang] + '">' + BV.DRLINK[lang] + '</a></div>\n</section>\n')
    return s[:end] + sec + s[end:], True


# ---------------- Bài viết về Dr.Hung: menu, chân trang, trang mới (chị Ngân 29/12/2026) ----------------
CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg>'


def story_files(sl):
    d = {'vi': 'cau-chuyen.html'}
    for l in LANGS:
        v = (sl.get('cau-chuyen.html') or {}).get(l)
        if v: d[l] = path_brand(v + '.html')
    return d


def dr_nav(s, lang, sp, cur):
    """Thêm trang Bài viết về Dr.Hung vào menu Tất cả trang, chân trang, và đổi tab Câu chuyện thành menu con."""
    dp, lab = BV.DRP[lang], BV.DRL[lang]
    lm = re.search(r'<li><a href="' + re.escape(sp) + r'"[^>]*>([^<]*)</a></li>', s)
    m = re.search(r'<nav class="mh-pan".*?</nav>', s, re.S)
    if m:
        seg = re.sub(r'(<li><a href="' + re.escape(sp) + r'"(?: aria-current="page")?>[^<]*</a></li>)',
                     lambda x: x.group(1) + '<li><a href="' + dp + '">' + lab + '</a></li>', m.group(0), count=1)
        s = s[:m.start()] + seg + s[m.end():]
    m = re.search(r'<footer class="mf">.*?</footer>', s, re.S)
    if m:
        seg = re.sub(r'(<a href="' + re.escape(sp) + r'">[^<]*</a>)',
                     lambda x: x.group(1) + '<a href="' + dp + '">' + lab + '</a>', m.group(0), count=1)
        s = s[:m.start()] + seg + s[m.end():]
    m = re.search(r'<a href="' + re.escape(sp) + r'" data-p="7"( aria-current="page")?>([^<]+)</a>', s)
    if m:
        full = lm.group(1) if lm else m.group(2)
        dd = ('<details class="mh-d' + (' on' if cur else '') + '" data-p="7"><summary><span>' + m.group(2) + '</span>' + CHEV + '</summary>'
              '<div class="mh-dd"><p class="mh-g">Dr.Hung</p><ul>'
              '<li><a href="' + sp + '"' + (' aria-current="page"' if cur == 'story' else '') + '>' + full + '</a></li>'
              '<li><a href="' + dp + '"' + (' aria-current="page"' if cur == 'dr' else '') + '>' + lab + '</a></li></ul></div></details>')
        s = s[:m.start()] + dd + s[m.end():]
    return s


def make_dr_pages(SP):
    """Trang Bài viết về Dr.Hung (4 thứ tiếng), dựng từ khung trang Câu chuyện đã dựng xong."""
    for lang in ('vi',) + LANGS:
        d = '' if lang == 'vi' else lang
        sp, dp = SP[lang], BV.DRP[lang]
        s = open(os.path.join(OUT, d, sp), encoding='utf8').read()
        desc, ti = H.escape(BV.DESC[lang]), H.escape(BV.TITLE[lang])
        s = re.sub(r'<title>[^<]*</title>', '<title>' + ti + '</title>', s, count=1)
        s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + desc + '">', s, count=1)
        s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + ti + '">', s, count=1)
        s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + desc + '">', s, count=1)

        def swap(seg):
            for l2 in ('vi',) + LANGS:
                seg = seg.replace(quote(SP[l2]), quote(BV.DRP[l2])).replace(SP[l2], BV.DRP[l2])
            return seg
        s = re.sub(r'<link rel="alternate"[^>]*>', lambda m: swap(m.group(0)), s)
        s = re.sub(r'<div class="mh-lp">.*?</div>', lambda m: swap(m.group(0)), s, count=1, flags=re.S)
        s = s.replace('<a href="' + sp + '" aria-current="page">', '<a href="' + sp + '">')
        s = s.replace('<li><a href="' + dp + '">', '<li><a href="' + dp + '" aria-current="page">')
        i = s.find('<div class="wrap pg">')
        j = s.find('<section class="contact"', i)
        if i < 0 or j < 0:
            raise SystemExit('Không dựng được trang Bài viết về Dr.Hung: trang Câu chuyện đổi khung')
        s = s[:i] + '<div class="wrap pg">\n' + BV.content(lang, sp) + s[j:]
        s = s.replace('</head>', BV.CSS + '</head>', 1)
        open(os.path.join(OUT, d, dp), 'w', encoding='utf8').write(s)
    # sơ đồ trang và tìm kiếm
    base = 'https://www.' + DOMAIN + '/'
    p = os.path.join(OUT, 'sitemap.xml')
    if os.path.exists(p):
        s = open(p, encoding='utf8').read()
        for lang in ('vi',) + LANGS:
            pre = '' if lang == 'vi' else lang + '/'
            old = '<url><loc>' + base + pre + quote(SP[lang]) + '</loc></url>'
            new = '<url><loc>' + base + pre + quote(BV.DRP[lang]) + '</loc></url>'
            if new not in s and old in s:
                s = s.replace(old, old + '\n' + new, 1)
        open(p, 'w', encoding='utf8').write(s)
    for lang in ('vi',) + LANGS:
        p = os.path.join(OUT, '' if lang == 'vi' else lang, 'tim-kiem.json')
        if not os.path.exists(p): continue
        j = json.load(open(p, encoding='utf8'))
        if not any(x.get('u') == BV.DRP[lang] for x in j):
            k = next((n for n, x in enumerate(j) if x.get('u') == SP[lang]), len(j) - 1) + 1
            j.insert(k, {'u': BV.DRP[lang], 't': BV.DRL[lang], 'k': BV.KIND[lang], 'd': BV.DESC[lang]})
        open(p, 'w', encoding='utf8').write(json.dumps(j, ensure_ascii=False, separators=(',', ':')))
    log('trang Bài viết về Dr.Hung:', ', '.join(BV.DRP[l] for l in ('vi',) + LANGS))


# ---------------- 4. dựng bản Dr.Hung ----------------
def slugs():
    d = json.load(open(os.path.join(ROOT, 'art', 'i18n', 'slugs.json'), encoding='utf8'))
    return d


def lang_of(rel):
    top = rel.split('/')[0]
    return top if top in LANGS else 'vi'


def main():
    tmp = tempfile.mkdtemp(prefix='drhung-')
    try:
        log('chép mã web vào', tmp)
        prepare(tmp)
        run_build(tmp)
        built = os.path.join(tmp, 'site-new4')
        shutil.rmtree(OUT, ignore_errors=True)
        sl = slugs()
        SP = story_files(sl)
        # trang bỏ: mọi bản ngôn ngữ, và trang chuyển hướng cũ trỏ tới chúng
        dropped = set()
        for p in DROP_PAGES:
            dropped.add(p)
            for l in LANGS:
                v = (sl.get(p) or {}).get(l)
                dropped.add(f'{l}/{v}.html' if v else f'{l}/{p}')
        files = []
        for d, ds, fs in os.walk(built):
            ds[:] = [x for x in ds if x != 'quan-tri']
            for f in fs:
                rel = os.path.relpath(os.path.join(d, f), built).replace(os.sep, '/')
                files.append(rel)
        stubs = set()
        for rel in files:
            if rel.endswith('.html') and rel not in dropped:
                s = open(os.path.join(built, rel), encoding='utf8').read(4000)
                m = re.search(r'http-equiv="refresh" content="0;\s*url=([^"]+)"', s)
                if m:
                    tgt = os.path.normpath(os.path.join(os.path.dirname(rel), m.group(1).split('#')[0])).replace(os.sep, '/')
                    if tgt in dropped: stubs.add(rel)
        dropped |= stubs
        log('trang bỏ:', len(dropped))
        # ảnh vườn (g-, p-, bg-) mới thêm ở web MeDili mà chưa có bản Dr.Hung (chưa duyệt, còn logo MeDili): không đưa sang, gỡ khung ảnh
        have = {re.sub(r'(-s|-t|-m)?\.jpg$', '', f) for f in os.listdir(os.path.join(HERE, 'assets')) if f.endswith('.jpg')}
        new_img = sorted({re.sub(r'(-s|-t|-m)?\.jpg$', '', os.path.basename(r)) for r in files
                          if re.match(r'assets/(g|p|bg)-[a-z0-9-]+\.jpg$', r)} - have - DROP_IMG)
        if new_img:
            log('!! ảnh vườn chưa có bản Dr.Hung (chạy drhung/anh.py rồi dựng lại):', ', '.join(new_img))
        DROP_IMG.update(new_img)
        drop_names = sorted(DROP_IMG)
        kept, n_rm, n_un, n_fig = 0, 0, 0, 0
        renames = {}
        for rel in files:
            if rel in dropped: continue
            src = os.path.join(built, rel)
            base = os.path.basename(rel)
            if rel.startswith('assets/'):
                stem = re.sub(r'(-s|-t|-m)?\.(jpg|webp)$', '', base)
                if DROP_ASSET.match(base) or stem in DROP_IMG or base.startswith('_'):
                    continue
            new_rel = path_brand(rel) if BRAND_RX.search(rel) else rel
            if new_rel != rel: renames[rel] = new_rel
            dst = os.path.join(OUT, new_rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not rel.endswith(TEXT_EXT):
                shutil.copy2(src, dst); kept += 1; continue
            s = open(src, encoding='utf8').read()
            lang = lang_of(rel)
            if rel.endswith('.html'):
                # phim
                s, a = remove_all(s, r'<div class="pgal vcg-home"', 'div')
                s, b = remove_all(s, r'<section class="vcg-sec"', 'section')
                s, _ = remove_all(s, r'<section class="box vsec"', 'section')   # ô clip Lên men tự thân (trang Vùng trồng)
                s, _ = remove_all(s, r'<a class="box vtz"', 'a')   # ô clip Lên men tự thân (trang chủ)
                # ô Lịch 2027 ở trang chủ (có link trang lịch hoặc tệp in lịch MeDili)
                for m in list(re.finditer(r'<div class="box gu">', s))[::-1]:
                    end = _match_close(s, m.start(), 'div')
                    if end > 0 and re.search(r'lich-medili-2027|lich-2027\.html|calendar-2027|2027年カレンダー|2027年日历', s[m.start():end]):
                        s, _ = remove_el(s, m.start(), 'div')
                # link tới trang bỏ
                d = os.path.dirname(rel)
                targets = set()
                for t in dropped:
                    r = os.path.relpath(t, d or '.').replace(os.sep, '/')
                    targets.add(r); targets.add(quote(r, safe='/#%'))
                s, u = unlink_pages(s, sorted(targets, key=len, reverse=True))
                n_un += u
                # khung ảnh có chữ MeDili
                s, f = drop_refs(s, drop_names)
                n_fig += f
                if re.fullmatch(r'(cau-chuyen|(en|ja|zh)/[^/]+)\.html', rel) and 'class="facts"' in s and 'p-sig' in s:
                    if rel == 'cau-chuyen.html' or (sl.get('cau-chuyen.html') or {}).get(lang) == os.path.basename(rel)[:-5]:
                        s, ok = add_story(s, lang)
            elif base == 'sitemap.xml':
                bad = {quote(t, safe='/') for t in dropped} | dropped
                s = '\n'.join(l for l in s.split('\n') if not any(l.endswith('/' + b + '</loc></url>') for b in bad))
            elif base == 'tim-kiem.json':
                j = json.loads(s)
                d = os.path.dirname(rel)
                j = [e for e in j if os.path.normpath(os.path.join(d, e.get('u', ''))).replace(os.sep, '/') not in dropped]
                for e in j:   # câu nói về phim (bài nhạc Mê Vị Di Linh) và lịch MeDili đã gỡ khỏi trang
                    for k in ('h', 'd'):
                        if isinstance(e.get(k), str):
                            e[k] = ' · '.join(x for x in e[k].split(' · ') if not re.search(r'Mê [Vv]ị Di Linh|2027', x))
                s = json.dumps(j, ensure_ascii=False, separators=(',', ':'))
            s = brand_all(s, lang, rel.endswith('.html'))
            if rel.endswith('.html') and SP.get(lang):
                s = dr_nav(s, lang, SP[lang], 'story' if os.path.basename(new_rel) == SP[lang] else None)
            open(dst, 'w', encoding='utf8').write(s)
            kept += 1
        log(f'tệp: {kept}, đổi tên: {len(renames)}, link trang bỏ gỡ: {n_un}, khung ảnh gỡ: {n_fig}')
        make_dr_pages(SP)
        ten_thuong_hieu_all()
        reindex()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if not check():
        sys.exit(2)   # còn chữ MeDili hoặc link hỏng: không đưa bản này lên (bước tự dựng giữ bản trước)


# ---------------- tìm kiếm: tính lại chữ của từng trang sau khi gỡ phim, lịch ----------------
def _plain(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = H.unescape(s).replace('\xa0', ' ')
    return unicodedata.normalize('NFC', re.sub(r'\s+', ' ', s)).strip()


def _cut(t, n):
    """Cắt chữ còn n ký tự; không để tên DR. HUNG COFFEE bị cắt dở ở cuối."""
    if len(t) <= n: return t
    t = t[:n]
    k = t.rfind(BRAND[:3], max(0, n - len(BRAND)))
    if k >= 0 and BRAND.startswith(t[k:]) and t[k:] != BRAND:
        t = t[:k]
    return t.rstrip(' ·')


def reindex():
    """Giống art/cuahang.search_index: tiêu đề h1-h3 và chữ thân trang (3000 ký tự) đọc lại từ trang Dr.Hung đã dựng."""
    for d in ('',) + LANGS:
        p = os.path.join(OUT, d, 'tim-kiem.json')
        if not os.path.exists(p): continue
        j = json.load(open(p, encoding='utf8'))
        for e in j:
            f = os.path.join(OUT, d, 'index.html' if e.get('u') in ('./', '') else unquote(e['u']))
            if not os.path.exists(f): continue
            s = open(f, encoding='utf8').read()
            b = s[s.find('<body'):] if '<body' in s else s
            b = re.sub(r'<(script|style|svg|noscript|dialog|select|button)\b.*?</\1>', ' ', b, flags=re.S)
            b = re.sub(r'<div class="mh">.*?class="mh-go"[^>]*>[^<]*</a></div></div>', ' ', b, count=1, flags=re.S)
            b = re.sub(r'<footer class="mf">.*?</footer>', ' ', b, flags=re.S)
            b = re.sub(r'<aside class="mdtb.*?</aside>', ' ', b, flags=re.S)
            b = re.sub(r'<section class="contact".*?</section>', ' ', b, flags=re.S)
            e['h'] = _cut(' · '.join(dict.fromkeys(_plain(h) for h in re.findall(r'<h[1-3][^>]*>(.*?)</h[1-3]>', b, flags=re.S) if _plain(h))), 600)
            e['x'] = _cut(_plain(b), 3000)
        open(p, 'w', encoding='utf8').write(json.dumps(j, ensure_ascii=False, separators=(',', ':')))


# ---------------- 5. kiểm tra ----------------
def check():
    bad, missing, n = [], {}, 0
    for d, ds, fs in os.walk(OUT):
        for f in fs:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, OUT).replace(os.sep, '/')
            if BRAND_RX.search(rel): bad.append(('tên tệp', rel))
            if not f.endswith(TEXT_EXT): continue
            s = open(p, encoding='utf8').read()
            for m in re.finditer(r'(?i:(?<!farm )(?<!farm)medili|mecold|mephin|dsun\s*food)|Mê [vV]ị Di Linh|MÊ VỊ', s):
                bad.append((rel, s[max(0, m.start() - 50):m.end() + 30].replace('\n', ' ')))
                break
            m = BARE_RX.search(s)   # tên Dr Hung trống không (phải là DR. HUNG COFFEE, hoặc tên bác sĩ Nguyễn Mạnh Hùng)
            if m:
                bad.append(('tên trống ' + rel, s[max(0, m.start() - 50):m.end() + 30].replace('\n', ' ')))
            if f.endswith('.html'):
                n += 1
                for m in re.finditer(r'(?:href|src)="([^"#?:]+?)(?:[#?][^"]*)?"', s):
                    u = m.group(1)
                    if u.startswith(('/', 'data', 'mailto', 'tel', 'javascript')) or '//' in u or not u or '${' in u or "'" in u: continue
                    t = os.path.normpath(os.path.join(d, unquote(u)))
                    if not os.path.exists(t):
                        missing.setdefault(os.path.relpath(t, OUT), set()).add(rel)
    log(f'kiểm tra {n} trang: còn chữ MeDili hoặc tên Dr Hung trống không ở {len(bad)} chỗ, link/ảnh thiếu {len(missing)}')
    for b in bad[:12]: log('  ', b)
    for k, v in list(missing.items())[:12]: log('   thiếu', k, '<-', sorted(v)[:3])
    return not bad and not missing


if __name__ == '__main__':
    if sys.argv[1:] == ['timkiem']:
        reindex(); sys.exit(0)
    if sys.argv[1:] == ['kiemtra']:
        sys.exit(0 if check() else 1)
    main()
