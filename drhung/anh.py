# Ảnh cho web €afé Dr.Hung (caonguyendilinh.vn), chị Ngân 28/12/2026.
# Chạy: python3 drhung/anh.py   (đọc ảnh của web MeDili trong site-new4/assets, ghi drhung/assets)
# - Logo tạm bằng chữ (Cinzel + Cormorant Garamond) cho tới khi chị gửi file logo: đặt file logo vào drhung/logo/ rồi chạy lại.
# - Ảnh vườn: cắt bỏ phần đáy có logo MeDili (giữ đúng tỉ lệ khung), phóng lại đúng cỡ cũ, đóng logo Dr.Hung cùng vị trí, cùng độ mờ.
# - Ảnh bao bì MeDili (sp-, hop-, dong-) thay bằng thẻ sản phẩm Dr.Hung dựng từ ảnh hạt và ảnh vườn.
# - Tranh minh họa có nhãn "Medili Coffee Farm": vẽ lại nhãn với tên Dr.Hung.
# Ảnh có người mặc áo MeDili, chữ MeDili trên bao, phim và lịch MeDili không đưa sang (danh sách BO trong cau-hinh.json).
import os, re, json, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'site-new4', 'assets')
OUT = os.path.join(HERE, 'assets')
FD = os.path.join(HERE, 'fonts')
CFG = json.load(open(os.path.join(HERE, 'cau-hinh.json'), encoding='utf8'))

FEAT = ['lnum', 'kern', 'liga']   # số kiểu chữ hoa (Cormorant mặc định số kiểu chữ thường)
CHOC, CHOC_D, GOLD, GOLD_D, CREAM = (92, 45, 14), (43, 21, 8), (201, 168, 76), (164, 126, 46), (246, 235, 217)


def font(name, size, wght=None):
    f = ImageFont.truetype(os.path.join(FD, name), size, layout_engine=ImageFont.Layout.RAQM)
    if wght:
        f.set_variation_by_axes([wght])
    return f


def cinzel(size, w=700): return font('Cinzel.ttf', size, w)
def corm(size, w=600): return font('CormorantGaramond.ttf', size, w)
def cormi(size, w=500): return font('CormorantGaramond-Italic.ttf', size, w)


def tracked(d, xy, text, f, fill, track=0.0, anchor='ls'):
    """Chữ giãn cách đều (letter-spacing) theo tỉ lệ cỡ chữ; anchor theo cả dòng: l/m/r + s (đường chân chữ)."""
    sp = f.size * track
    ws = [d.textlength(c, font=f, features=FEAT) for c in text]
    tw = sum(ws) + sp * (len(text) - 1)
    x, y = xy
    if anchor[0] == 'm': x -= tw / 2
    elif anchor[0] == 'r': x -= tw
    for c, w in zip(text, ws):
        d.text((x, y), c, font=f, fill=fill, anchor='l' + anchor[1], features=FEAT)
        x += w + sp
    return tw


def text_w(text, f, track=0.0):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    if not track: return d.textlength(text, font=f, features=FEAT)
    return sum(d.textlength(c, font=f, features=FEAT) for c in text) + f.size * track * (len(text) - 1)


def fit(text, maker, max_w, start, track=0.0, lo=8):
    s = start
    while s > lo and text_w(text, maker(s), track) > max_w:
        s -= 1
    return maker(s)


# ---------------- logo tạm (chữ) ----------------
def lockup(W, H, ink, gold, rule=True):
    """€afé Dr.Hung (Cinzel đậm, chữ thường thành chữ hoa nhỏ) + 'de La Montagne's' (Cormorant nghiêng) giữa hai gạch vàng."""
    S = 4   # vẽ to gấp 4 rồi thu nhỏ cho nét mịn
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    word = '€afé Dr.Hung'
    fw = fit(word, lambda s: cinzel(s, 700), W * S * .94, int(H * S * .50), track=.04)
    t1, b1 = fw.getbbox('€ÉDH', anchor='ls')[1], fw.getbbox('€ÉDHg', anchor='ls')[3]   # đỉnh dấu É / chân chữ, tính từ đường chân
    desc = "de La Montagne's"
    fd = cormi(int(fw.size * .46), 600)
    t2, b2 = fd.getbbox(desc, anchor='ls')[1], fd.getbbox(desc, anchor='ls')[3]
    gap = fw.size * .16
    total = (b1 - t1) + gap + (b2 - t2)
    base1 = (H * S - total) / 2 - t1
    tracked(d, (W * S / 2, base1), word, fw, ink, .04, 'ms')
    base2 = base1 + b1 + gap - t2
    dw = d.textlength(desc, font=fd)
    d.text((W * S / 2, base2), desc, font=fd, fill=gold, anchor='ms')
    if rule:
        ym = base2 - (fd.getbbox('a', anchor='ls')[3] - fd.getbbox('a', anchor='ls')[1]) * .5
        L = fw.size * 1.1
        lw = max(2, int(fw.size * .035))
        for sgn in (-1, 1):
            x1 = W * S / 2 + sgn * (dw / 2 + fw.size * .22)
            d.line([(x1, ym), (x1 + sgn * L, ym)], fill=gold, width=lw)
            r = lw * 1.6
            cx = x1 + sgn * (L + r * 2.2)
            d.polygon([(cx - r, ym), (cx, ym - r), (cx + r, ym), (cx, ym + r)], fill=gold)
    return im.resize((W, H), Image.LANCZOS)


LOGO_SRC = os.path.join(HERE, 'logo', 'logo-option3.png')   # logo chị chọn (Option 3, bản PDF DR_HUNG_V2 của nhà thiết kế), tách ở 600 dpi


def logo_variants():
    """Từ logo gốc (nền trong, chữ DR.HUNG đục thủng trên bảng gỗ nâu):
    - bản màu cho nền sáng: chữ DR.HUNG và hai lỗ đinh trên bảng gỗ tô trắng như bản thiết kế;
    - bản kem cho nền tối và đóng dấu ảnh: cả logo màu kem, giữ chữ € vàng kim, chữ DR.HUNG vẫn đục thủng."""
    im = Image.open(LOGO_SRC).convert('RGBA')
    a = np.asarray(im).astype(np.float32)
    al = a[..., 3] / 255.0
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    opaque = al > .5
    brown = opaque & (R > G) & (G > B) & (R < 150) & (R - B > 30)
    n, lab, st, _ = cv2.connectedComponentsWithStats(brown.astype(np.uint8), 8)
    plaque = lab == (1 + int(np.argmax(st[1:, 4])))
    # vùng bảng gỗ gồm cả lỗ bên trong: tô từ mép ảnh phần ngoài bảng, phần còn lại là bảng + lỗ
    outside = (~plaque).astype(np.uint8)
    h, w = outside.shape
    ff = outside.copy(); msk = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(ff, msk, (0, 0), 2)
    filled = ff != 2
    light = a.copy()
    k = filled[..., None]
    comp = a[..., :3] * al[..., None] + 255.0 * (1 - al[..., None])   # đặt lên nền trắng
    light[..., :3] = np.where(k, comp, a[..., :3])
    light[..., 3] = np.where(filled, 255.0, a[..., 3])
    gold = opaque & (R > 150) & (G > 105) & (R - B > 45)
    gold = cv2.dilate(gold.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    dark = a.copy()
    cream = np.array(CREAM, np.float32)
    dark[..., :3] = np.where(gold[..., None], a[..., :3], cream)
    return Image.fromarray(light.astype(np.uint8)), Image.fromarray(dark.astype(np.uint8))


def logos():
    if os.path.exists(LOGO_SRC):
        light, dark = logo_variants()
        ar = light.size[0] / light.size[1]
        for name, img in (('mau', light), ('kem', dark)):
            img.resize((1000, round(1000 / ar)), Image.LANCZOS).save(os.path.join(OUT, f'logo-{name}.png'))
            img.resize((round(138 * ar), 138), Image.LANCZOS).save(os.path.join(OUT, f'logo-chu-{name}.png'))
        print('logo Option 3:', light.size, 'tỉ lệ', round(ar, 4))
        return
    lockup(1000, 319, CHOC, GOLD_D).save(os.path.join(OUT, 'logo-mau.png'))
    lockup(1000, 319, CREAM, GOLD).save(os.path.join(OUT, 'logo-kem.png'))
    lockup(384, 96, CHOC, GOLD_D).save(os.path.join(OUT, 'logo-chu-mau.png'))
    lockup(384, 96, CREAM, GOLD).save(os.path.join(OUT, 'logo-chu-kem.png'))


# ---------------- ảnh vườn: bỏ logo MeDili, đóng logo Dr.Hung ----------------
MLOGO = (1000, 319)   # cỡ logo MeDili dùng khi đóng dấu (art/make_photos.py)
CLEAN = os.path.join('/tmp', 'drhung-sach')   # ảnh đã bỏ logo, chưa đóng logo mới (dùng cho thẻ sản phẩm), không đưa lên kho


def medili_box(W, H):
    """Ô logo MeDili theo art/make_photos.watermark (ảnh g-, p-): (x, y, rộng, cao, lề bóng)."""
    r = W / H
    k = .13 if r >= 2.5 else .19 if r >= 1.2 else .22 if r >= .95 else .24
    lw = round(W * k); lh = round(MLOGO[1] * lw / MLOGO[0])
    if r >= 2.5: x, y = (W - lw) // 2, H - lh - round(H * .07)
    elif r < .95: x, y = W - lw - round(W * .05), H - lh - round(H * .085)
    else:
        m = round(min(W, H) * .045); x, y = W - lw - m, H - lh - m
    pad = max(4, round(lw * .04)); sig = max(2, lw * .018)
    return x, y, lw, lh, pad + 3 * sig + 4


def bg_box(W, H):
    """Ảnh nền đầu trang (bg-): logo MeDili nhỏ hơn, sát góc dưới phải (đo trên cả 16 ảnh)."""
    if W > H: x0, y0, x1, y1 = .865, .862, .975, .958
    else: x0, y0, x1, y1 = .732, .900, .958, .972
    return round(W * x0), round(H * y0), round(W * (x1 - x0)), round(H * (y1 - y0)), max(6, .012 * max(W, H))


def crop_params(W, H, box):
    """Khung cắt cùng tỉ lệ, bỏ hẳn ô logo: giữ phía trên (căn giữa ngang) hoặc giữ bên trái (căn giữa dọc), chọn cách cắt ít hơn."""
    x, y, lw, lh, mg = box
    fy = (y - mg) / H
    fx = (x - mg) / W if x > W * .5 else 0
    if fy >= fx: f = fy; dx, dy = (1 - f) / 2, 0.0
    else: f = fx; dx, dy = 0.0, (1 - f) / 2
    return dx, dy, f


def recrop(im, p):
    """Cắt theo khung (dx, dy, f) rồi phóng về đúng cỡ cũ, làm nét nhẹ bù phần phóng."""
    W, H = im.size; dx, dy, f = p
    a = np.asarray(im.convert('RGB'))
    x0, y0 = int(round(dx * W)), int(round(dy * H)); cw, ch = int(round(f * W)), int(round(f * H))
    c = a[y0:y0 + ch, x0:x0 + cw]
    z = cv2.resize(c, (W, H), interpolation=cv2.INTER_LANCZOS4)
    bl = cv2.GaussianBlur(z, (0, 0), .9 / f)
    z = cv2.addWeighted(z, 1.35, bl, -.35, 0)
    return Image.fromarray(z)


_WM = {}
def dr_logo(lw):
    if lw not in _WM:
        lg = Image.open(os.path.join(OUT, 'logo-kem.png')).convert('RGBA')
        lh = round(lg.size[1] * lw / lg.size[0])
        _WM[lw] = lg.resize((lw, lh), Image.LANCZOS)
    return _WM[lw]


def stamp(im, box_fn):
    """Đóng logo Dr.Hung (bản kem, € vàng) vào chỗ logo MeDili cũ, cùng cách đóng (logo 62%, bóng nâu 38%).
    Logo Dr.Hung là huy hiệu gần vuông (rộng/cao ~1,47) nên thu còn 62% bề rộng logo cũ, canh đáy và mép phải như cũ."""
    W, H = im.size
    x, y, lw, lh, _ = box_fn(W, H)
    bw = max(24, round(lw * .62))
    lg = dr_logo(bw)
    bh = lg.size[1]
    if x + lw / 2 > W * .45 and x + lw / 2 < W * .55: bx = round(x + (lw - bw) / 2)   # logo giữa đáy (ảnh rất ngang)
    else: bx = x + lw - bw
    by = y + lh - bh
    a = lg.getchannel('A')
    pad = max(4, round(bw * .05))
    sh = Image.new('L', (bw + 2 * pad, bh + 2 * pad), 0)
    sh.paste(a, (pad, pad))
    sh = sh.filter(ImageFilter.GaussianBlur(max(2, bw * .02))).point(lambda v: round(v * .38))
    base = im.convert('RGBA')
    shadow = Image.new('RGBA', sh.size, (20, 12, 8, 0)); shadow.putalpha(sh)
    base.alpha_composite(shadow, (bx - pad, by - pad + max(1, round(bw * .008))))
    lg2 = lg.copy(); lg2.putalpha(a.point(lambda v: round(v * .62)))
    base.alpha_composite(lg2, (bx, by))
    return base.convert('RGB')


def save_jpg(im, path, q):
    im.save(path, 'JPEG', quality=q, optimize=True, progressive=True)


def photos(only=None):
    """Mọi ảnh g-, p-, bg- có logo MeDili (trừ ảnh bỏ). Ghi ảnh mới + khung cắt (để dời tiêu điểm ảnh trong thư viện)."""
    os.makedirs(CLEAN, exist_ok=True)
    drop = set(CFG['bo_anh'])
    groups = {}
    for f in sorted(os.listdir(SRC)):
        m = re.fullmatch(r'((?:g|p|bg)-[a-z0-9-]+?)(-s|-m)?\.jpg', f)
        if m: groups.setdefault(m.group(1), {})[m.group(2) or ''] = f
    khung = {}
    for b, vs in groups.items():
        if b in drop or b in SQ or '' not in vs or (only and b not in only): continue
        big = Image.open(os.path.join(SRC, vs['']))
        W, H = big.size
        if W <= 16: continue   # ảnh trống giữ chỗ
        box_fn = bg_box if b.startswith('bg-') else medili_box
        p = crop_params(W, H, box_fn(W, H))
        clean = recrop(big, p)
        save_jpg(clean, os.path.join(CLEAN, vs['']), 90)
        save_jpg(stamp(clean, box_fn), os.path.join(OUT, vs['']), 80)
        khung[b] = [round(v, 4) for v in p]
        for v, f in vs.items():
            if not v: continue
            im = Image.open(os.path.join(SRC, f)); w, h = im.size
            if abs(w / h - W / H) < .006:   # cùng khung: thu nhỏ từ ảnh lớn đã sửa
                c = clean.resize((w, h), Image.LANCZOS)
            else:   # khung khác (ảnh nền điện thoại): sửa riêng
                c = recrop(im, crop_params(w, h, box_fn(w, h)))
            save_jpg(stamp(c, box_fn), os.path.join(OUT, f), 78 if v == '-s' else 80)
        print(f'{b:34s} {W}x{H} cắt {p[2]:.3f}' + (' trái' if p[0] == 0 else ''))
    old = {}
    kp = os.path.join(OUT, '_khung.json')
    if only and os.path.exists(kp): old = json.load(open(kp))
    old.update(khung)
    json.dump(old, open(kp, 'w'), indent=0, sort_keys=True)


# ---------------- thẻ sản phẩm (thay ảnh bao bì MeDili) ----------------
SP = json.load(open(os.path.join(HERE, '..', 'art', 'data', 'san-pham.json'), encoding='utf8'))
# ảnh thẻ: khóa sản phẩm, ảnh nền (ảnh vườn đã bỏ logo), dòng chữ nhỏ trên tên, hai thông số, tiêu điểm ảnh (x, y)
CARDS = {
    'sp-phin-robusta-classic': ('pc', 'g-vuon-robusta-chum', 'ROBUSTA · DI LINH', ['PHA PHIN', 'CLASSIC'], (.5, .45)),
    'sp-phin-robusta-premium': ('pp', 'p-robusta-canh', 'ROBUSTA · DI LINH', ['PHA PHIN', 'PREMIUM'], (.5, .5)),
    'sp-phin-arabica-premium': ('pa', 'g-vuon-chin-khong-deu', 'ARABICA · CẦU ĐẤT', ['PHA PHIN', 'PREMIUM'], (.5, .45)),
    'sp-may-robusta-classic': ('mc', 'g-vuon-chin-sam', 'ROBUSTA · DI LINH', ['PHA MÁY', 'CLASSIC'], (.5, .4)),
    'sp-may-robusta-premium': ('mp', 'p-mua-chin', 'ROBUSTA · DI LINH', ['PHA MÁY', 'PREMIUM'], (.5, .45)),
    'sp-may-robusta-specialty': ('ms', 'g-hai-vo-trai-chin', 'ROBUSTA · DI LINH', ['PHA MÁY', 'SPECIALTY'], (.5, .55)),
    'sp-may-arabica-premium': ('ma', 'g-vuon-doc-canh', 'ARABICA · CẦU ĐẤT', ['PHA MÁY', 'PREMIUM'], (.5, .5)),
    'sp-may-blend-premium-9-1': ('b91', 'bg-tc-hat', 'BLEND · DI LINH · CẦU ĐẤT', ['ROBUSTA 9', 'ARABICA 1'], (.62, .5)),
    'sp-may-blend-premium-8-2': ('b82', 'p-may-rang-dung', 'BLEND · DI LINH · CẦU ĐẤT', ['ROBUSTA 8', 'ARABICA 2'], (.5, .5)),
    'sp-may-blend-premium-7-3': ('b73', 'bg-tc-rang', 'BLEND · DI LINH · CẦU ĐẤT', ['ROBUSTA 7', 'ARABICA 3'], (.55, .5)),
    'sp-may-blend-premium-5-5': ('b55', 'g-gian-honey-can-canh', 'BLEND · DI LINH · CẦU ĐẤT', ['ROBUSTA 5', 'ARABICA 5'], (.5, .5)),
    'sp-blend-medili': ('bm', 'g-vuon-ba-mau', 'SIGNATURE · DI LINH · CẦU ĐẤT', ['CULI', 'ROBUSTA', 'ARABICA'], (.55, .4)),
    'sp-catimor': ('cat', 'g-vuon-chum-can', 'CATIMOR · LÂM ĐỒNG', ['ARABICA LAI', 'ĐẶC SẢN'], (.5, .5)),
    'sp-culi': ('cul', 'g-xay-nhan-xanh', 'CULI · LÂM ĐỒNG', ['NHÂN TRÒN', 'ĐẶC SẢN'], (.5, .5)),
    'sp-ngu-hanh-suong': ('ng-suong', 'bg-tc-canh', 'HÀNH KIM · NGŨ HÀNH', ['ARABICA CẦU ĐẤT'], (.45, .45)),
    'sp-ngu-hanh-rung': ('ng-rung', 'g-vuon-cay-triu-trai', 'HÀNH MỘC · NGŨ HÀNH', ['BA HẠT', 'MỘT NHỊP'], (.5, .45)),
    'sp-ngu-hanh-suoi': ('ng-suoi', 'bg-tc-ro', 'HÀNH THỦY · NGŨ HÀNH', ['BA HẠT', 'MỘT DÒNG'], (.55, .5)),
    'sp-ngu-hanh-nang': ('ng-nang', 'g-hai-nang-chum', 'HÀNH HỎA · NGŨ HÀNH', ['ROBUSTA HONEY'], (.5, .5)),
    'sp-ngu-hanh-nui': ('ng-nui', 'g-phoi-san-doi', 'HÀNH THỔ · NGŨ HÀNH', ['ROBUSTA', 'NATURAL'], (.5, .35)),
    'sp-ngu-hanh-may': ('ng-may', 'g-vuon-troi-xanh', 'MÂY · NGŨ HÀNH', ['PHIN', 'ESPRESSO'], (.5, .35)),
    'hop-mecold-brew': ('h-cb', 'p-natural', 'CÀ PHÊ Ủ LẠNH · COLD BREW', ['20 TÚI LỌC × 25 G'], (.5, .5)),
    'hop-mephin-coffee': ('h-ph', 'p-honey', 'CÀ PHÊ PHIN · PHIN COFFEE', ['20 GÓI × 25 G'], (.5, .5)),
    'hop-tra-cascara': ('h-cas', 'g-gian-vo-natural', 'TRÀ VỎ TRÁI CÀ PHÊ · CASCARA', ['5 GÓI × 50 G'], (.5, .55)),
    'hop-tui-thom-ca-phe': ('h-tt', 'g-gian-honey-tren-tay', 'HẠT CÀ PHÊ RANG · TÚI THƠM', ['TREO XE', 'TỦ ÁO'], (.5, .5)),
}
DONG = {   # ảnh cả dòng: các thẻ theo thứ tự trong art/cuahang.py LINE_PH, nền ảnh vườn làm mờ
    'dong-classic': (['sp-phin-robusta-classic', 'sp-may-robusta-classic'], 'bg-anh-vuon-2'),
    'dong-premium-robusta': (['sp-phin-robusta-premium', 'sp-may-robusta-premium'], 'g-vuon-canh-do'),
    'dong-arabica-cau-dat': (['sp-phin-arabica-premium', 'sp-may-arabica-premium'], 'g-vuon-chin-mong'),
    'dong-blend': (['sp-may-blend-premium-9-1', 'sp-may-blend-premium-8-2', 'sp-may-blend-premium-7-3', 'sp-may-blend-premium-5-5'], 'bg-tc-hat'),
    'dong-dac-san': (['sp-may-robusta-specialty', 'sp-blend-medili', 'sp-catimor', 'sp-culi'], 'g-gian-honey-rai'),
    'dong-ngu-hanh': (['sp-ngu-hanh-suong', 'sp-ngu-hanh-rung', 'sp-ngu-hanh-suoi', 'sp-ngu-hanh-nang', 'sp-ngu-hanh-nui'], 'bg-mua-vu'),
    'dong-hop-20-goi': (['hop-mecold-brew', 'hop-mephin-coffee'], 'g-phoi-honey'),
}


FOOT = {'hop-mecold-brew': 'Di Linh · Cầu Đất — Lâm Đồng', 'hop-mephin-coffee': 'Di Linh · Cầu Đất — Lâm Đồng'}


def brand(s):
    return (s.replace('MeCold Brew', 'Dr.Hung Cold Brew').replace('MePhin Coffee', 'Dr.Hung Phin Coffee')
             .replace('Túi thơm cà phê MeDili', 'Túi thơm cà phê').replace('MeDili', 'Dr.Hung'))


def clean_photo(name):
    p = os.path.join(CLEAN, name + '.jpg')
    return Image.open(p).convert('RGB')


def cover(im, w, h, fx=.5, fy=.5):
    """Cắt ảnh vừa khung w×h quanh tiêu điểm (fx, fy)."""
    W, H = im.size
    s = max(w / W, h / H)
    nw, nh = round(W * s), round(H * s)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = min(max(0, round(fx * nw - w / 2)), nw - w); y = min(max(0, round(fy * nh - h / 2)), nh - h)
    return im.crop((x, y, x + w, y + h))


def wrap(text, f, max_w, lines=2):
    words, out, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if text_w(t, f) <= max_w or not cur: cur = t
        else: out.append(cur); cur = w
    out.append(cur)
    if len(out) > lines:   # gộp phần dư vào dòng cuối rồi thu chữ khi cần
        out = out[:lines - 1] + [' '.join(out[lines - 1:])]
    return out


def diamond(d, cx, cy, r, fill):
    d.polygon([(cx - r, cy), (cx, cy - r), (cx + r, cy), (cx, cy + r)], fill=fill)


def card(key):
    pid, photo, kicker, specs, (fx, fy) = CARDS[key]
    x = SP[pid]
    name = brand(x['ten'])
    tag = brand(x.get('head') or x.get('use') or '')
    S = 2   # vẽ gấp đôi cho chữ mịn
    W, H, PH = 960 * S, 1200 * S, 700 * S
    im = Image.new('RGB', (W, H), (40, 19, 7))
    ph = cover(clean_photo(photo), W, PH, fx, fy)
    im.paste(ph, (0, 0))
    # dải tối trên ảnh để logo đọc rõ, và chân ảnh chìm dần vào nhãn
    g = np.zeros((PH, 1), np.float32)
    yy = np.arange(PH, dtype=np.float32)[:, None]
    g += np.clip(1 - yy / (PH * .40), 0, 1) ** 1.4 * .62
    g += np.clip((yy - PH * .78) / (PH * .22), 0, 1) ** 1.4 * .55
    a = np.asarray(im.crop((0, 0, W, PH)), np.float32)
    a = a * (1 - g[..., None]) + np.array([30, 14, 5], np.float32) * g[..., None]
    im.paste(Image.fromarray(a.astype(np.uint8)), (0, 0))
    d = ImageDraw.Draw(im)
    # nhãn nâu sô-cô-la
    for i in range(H - PH):
        t = i / (H - PH)
        c = tuple(round(58 * (1 - t) + 34 * t + 0 * k) for k in range(1))[0]
        d.line([(0, PH + i), (W, PH + i)], fill=(round(62 - 22 * t), round(30 - 11 * t), round(11 - 4 * t)))
    d.rectangle([0, PH - 3 * S, W, PH], fill=GOLD)
    d.rectangle([0, PH + 6 * S, W, PH + 7 * S], fill=GOLD_D)
    m = 26 * S
    d.rectangle([m, PH + 26 * S, W - m, H - m], outline=(*GOLD_D,), width=max(1, int(1.5 * S)))
    # logo trên ảnh
    lg = Image.open(os.path.join(OUT, 'logo-kem.png')).convert('RGBA')
    lw = 200 * S; lg = lg.resize((lw, round(lg.size[1] * lw / lg.size[0])), Image.LANCZOS)
    im.paste(lg, ((W - lw) // 2, 22 * S), lg)
    # chữ trên nhãn: khối chữ căn giữa theo chiều dọc trong khung viền vàng
    cx = W / 2
    fk = corm(30 * S, 700)
    fn = fit(name, lambda s: corm(s, 600), W - 150 * S, 100 * S)
    ft = cormi(40 * S, 500)
    ls = wrap(tag, ft, W - 200 * S, 2) if tag else []
    if any(text_w(l, ft) > W - 160 * S for l in ls):
        ft = fit(max(ls, key=lambda l: text_w(l, ft)), lambda s: cormi(s, 500), W - 160 * S, 40 * S)
    fs = corm(25 * S, 700)
    fo = cormi(28 * S, 500)
    k_up = 'CẦU ĐẤT' in kicker or any('CẦU ĐẤT' in v for v in specs)
    foot = FOOT.get(key) or ('Di Linh · Cầu Đất — Lâm Đồng' if k_up and 'DI LINH' in kicker else 'Cầu Đất — Lâm Đồng' if k_up
                             else 'Cao nguyên Lâm Đồng' if 'LÂM ĐỒNG' in kicker else 'Cao Nguyên Di Linh — Lâm Đồng')
    # các mốc (đường chân chữ) tính từ đỉnh khối
    steps = [('k', 0), ('n', 98 * S)] + [('t', 98 * S + 62 * S + 50 * S * i) for i in range(len(ls))]
    last = steps[-1][1]
    yo = last + 62 * S; ysp = yo + 58 * S; yft = ysp + 52 * S
    top_cap = 22 * S   # phần chữ nhô trên đường chân của dòng đầu
    block = yft - 0 + top_cap
    fy0, fy1 = PH + 26 * S, H - m
    y0 = fy0 + (fy1 - fy0 - block) / 2 + top_cap
    tracked(d, (cx, y0), kicker, fk, GOLD, .18, 'ms')
    d.text((cx, y0 + 98 * S), name, font=fn, fill=CREAM, anchor='ms', features=FEAT)
    for i, l in enumerate(ls):
        d.text((cx, y0 + 160 * S + 50 * S * i), l, font=ft, fill=(227, 201, 135), anchor='ms', features=FEAT)
    yo += y0; ysp += y0; yft += y0
    d.line([(cx - 150 * S, yo), (cx - 18 * S, yo)], fill=GOLD_D, width=2 * S)
    d.line([(cx + 18 * S, yo), (cx + 150 * S, yo)], fill=GOLD_D, width=2 * S)
    diamond(d, cx, yo, 7 * S, GOLD)
    tracked(d, (cx, ysp), '   ◆   '.join(specs), fs, (240, 226, 200), .14, 'ms')
    d.text((cx, yft), foot, font=fo, fill=(201, 168, 76), anchor='ms', features=FEAT)
    return im.resize((960, 1200), Image.LANCZOS)


def cards():
    made = {}
    for key in CARDS:
        c = card(key)
        made[key] = c
        save_jpg(c, os.path.join(OUT, key + '.jpg'), 84)
        save_jpg(c.resize((480, 600), Image.LANCZOS), os.path.join(OUT, key + '-s.jpg'), 82)
        save_jpg(c.resize((120, 150), Image.LANCZOS), os.path.join(OUT, key + '-t.jpg'), 82)
    for key, (keys, bg) in DONG.items():
        W, H = 1440, 960
        b = cover(clean_photo(bg), W, H).filter(ImageFilter.GaussianBlur(9))
        a = np.asarray(b, np.float32)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        v = ((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .55) / (H * .75)) ** 2
        k = .42 + .38 * np.clip(v, 0, 1)
        a = a * (1 - k[..., None]) + np.array([28, 13, 5], np.float32) * k[..., None]
        im = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
        n = len(keys)
        # trang sản phẩm hiện ảnh này ở khung 16:9 neo đáy (bỏ 150 px phía trên): logo và thẻ nằm trong phần còn thấy
        top = 150
        gap = 34 if n <= 2 else 26
        cw = min(480, (W - 120 - gap * (n - 1)) / n); ch = cw * 1.25
        if ch > 600: ch = 600; cw = ch / 1.25
        cw, ch = round(cw), round(ch)
        band0, band1 = top + 150, H - 36
        x0 = round((W - (cw * n + gap * (n - 1))) / 2); y0 = round(band0 + (band1 - band0 - ch) / 2)
        lg = Image.open(os.path.join(OUT, 'logo-kem.png')).convert('RGBA')
        lw = 180; lg = lg.resize((lw, round(lg.size[1] * lw / lg.size[0])), Image.LANCZOS)
        im.alpha_composite(lg, ((W - lw) // 2, round(top + (y0 - top - lg.size[1]) / 2)))
        for i, kk in enumerate(keys):
            c = made[kk].resize((cw, ch), Image.LANCZOS)
            x = x0 + i * (cw + gap)
            sh = Image.new('L', (cw + 80, ch + 80), 0)
            ImageDraw.Draw(sh).rectangle([40, 48, 40 + cw, 48 + ch], fill=150)
            sh = sh.filter(ImageFilter.GaussianBlur(16))
            shadow = Image.new('RGBA', sh.size, (10, 5, 2, 0)); shadow.putalpha(sh)
            im.alpha_composite(shadow, (x - 40, y0 - 40))
            im.paste(c, (x, y0))
        im = im.convert('RGB')
        save_jpg(im, os.path.join(OUT, key + '.jpg'), 84)
        save_jpg(im.resize((720, 480), Image.LANCZOS), os.path.join(OUT, key + '-s.jpg'), 82)
    print('thẻ sản phẩm:', len(CARDS), 'ảnh dòng:', len(DONG))


# ---------------- ảnh vuông thay cho ảnh có người mặc áo MeDili ----------------
SQ = {   # tên ảnh mới: (ảnh vườn đã bỏ logo, tiêu điểm x, y). Nội dung khớp chú thích sẵn có trên web.
    'p-sq-duong-lo': ('g-thu-noi-duoi', .5, .55),   # "Những chiếc máy cày chở bao cà phê nối đuôi trên đường lô"
    'p-sq-trong-kho': ('g-thu-trong-kho', .55, .5),   # "Xe xúc làm việc trong kho cà phê dưới ánh đèn vàng" (thay p-sq-may-cay)
}


def squares():
    for k, (src, fx, fy) in SQ.items():
        c = cover(clean_photo(src), 900, 900, fx, fy)
        save_jpg(stamp(c, medili_box), os.path.join(OUT, k + '.jpg'), 80)
    print('ảnh vuông:', ', '.join(SQ))


# ---------------- tranh minh họa: nhãn "Medili Coffee Farm" ----------------
ILL = {
    'pha': 'Dr.Hung Coffee Farm - Di Linh',
    'rang': 'Dr.Hung Coffee Farm - Di Linh',
    'men-bia': 'Dr.Hung Coffee Farm - Di Linh',
    'trai-cay': 'Dr.Hung Farm - Di Linh',
    'mua': 'Dr.Hung Coffee Farm - Di Linh',
    'vuon': 'Dr.Hung - Farm Robusta Cà Sẻ Di Linh',
}


def _title_box(a):
    """Dòng tên vườn (chữ đỏ nghiêng) trong khung nhãn góc dưới phải: dải hàng có nhiều điểm đỏ nhất."""
    H, W = a.shape[:2]
    ry0, rx0 = int(H * .885), int(W * .765)
    reg = a[ry0:int(H * .975), rx0:int(W * .985)].astype(int)
    R, G, B = reg[..., 0], reg[..., 1], reg[..., 2]
    red = (R > 100) & (R - G > 40) & (R - B > 30)
    rows = red.sum(1) > 3
    runs, y, n = [], 0, len(rows)
    while y < n:
        if rows[y]:
            s0 = y
            while y < n and rows[y]: y += 1
            runs.append((s0, y))
        else: y += 1
    if not runs: return None
    y0, y1 = max(runs, key=lambda r: red[r[0]:r[1]].sum())
    cols = np.nonzero(red[y0:y1].sum(0))[0]
    return rx0 + cols.min(), ry0 + y0, rx0 + cols.max() + 1, ry0 + y1


def ill():
    for k, text in ILL.items():
        im = Image.open(os.path.join(SRC, k + '.jpg')).convert('RGB')
        a = np.asarray(im).copy()
        bx = _title_box(a)
        if not bx:
            print('!! không thấy nhãn trong', k); continue
        x0, y0, x1, y1 = bx
        bgc = np.median(a[max(0, y0 - 8):y0 - 3, x0:x1].reshape(-1, 3), axis=0).astype(np.uint8)
        a[y0 - 3:y1 + 4, x0 - 3:x1 + 4] = bgc
        im = Image.fromarray(a)
        S = 4
        f = fit(text, lambda s: cormi(s, 700), (x1 - x0 + 2) * S, int((y1 - y0) * 1.9 * S))
        lay = Image.new('RGBA', (im.size[0] * S, im.size[1] * S), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((x0 * S, (y1 - 1) * S), text, font=f, fill=(*CHOC, 255), anchor='ls', features=FEAT)
        lay = lay.resize(im.size, Image.LANCZOS)
        im = im.convert('RGBA'); im.alpha_composite(lay); im = im.convert('RGB')
        if k == 'rang': im = rang_extra(im)
        save_jpg(im, os.path.join(OUT, k + '.jpg'), 88)
        print('nhãn', k, bx)


def rang_extra(im):
    """Tranh Rang: tấm biển vàng ghi tên vườn (chữ xoay theo bệ máy) và chữ nhỏ trên hai hộp giấy."""
    a = np.asarray(im).copy()
    X0, Y0, X1, Y1 = 400, 390, 620, 540
    reg = a[Y0:Y1, X0:X1].astype(int)
    R, G, B = reg[..., 0], reg[..., 1], reg[..., 2]
    gold = ((R > 175) & (G > 135) & (B < 150) & (R - B > 60)).astype(np.uint8)
    cnts, _ = cv2.findContours(gold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cnts, key=cv2.contourArea)
    hull = cv2.convexHull(c)
    rect = cv2.minAreaRect(hull)   # ((cx, cy), (w, h), góc)
    mask = np.zeros(gold.shape, np.uint8); cv2.drawContours(mask, [hull], -1, 1, -1)
    mask = cv2.erode(mask, np.ones((3, 3), np.uint8), iterations=1)
    gc = np.median(reg[gold.astype(bool)], axis=0)
    dark = mask.astype(bool) & ~gold.astype(bool)
    # giữ hai đinh tán ở hai đầu biển
    n, lab, st, cen = cv2.connectedComponentsWithStats(dark.astype(np.uint8), 8)
    (cx, cy), (rw, rh), ang = rect
    if rw < rh: rw, rh = rh, rw; ang += 90
    ux, uy = np.cos(np.radians(ang)), np.sin(np.radians(ang))
    rivets = []
    for i in range(1, n):
        px, py = cen[i]
        t = (px - cx) * ux + (py - cy) * uy
        if abs(t) > rw / 2 - 9 and st[i, 4] < 30: rivets.append((px, py))
    reg2 = reg.copy(); reg2[dark] = gc
    a[Y0:Y1, X0:X1] = reg2.astype(np.uint8)
    for px, py in rivets:
        cv2.circle(a, (int(round(X0 + px)), int(round(Y0 + py))), 1, (60, 40, 22), -1, cv2.LINE_AA)
    # chữ mới, xoay theo biển
    S = 4
    text = 'Dr.Hung Coffee Farm - Di Linh'
    f = fit(text, lambda s: corm(s, 700), (rw - 26) * S, int(rh * .78 * S))
    tw = int(text_w(text, f)) + 8 * S; th = int(f.size * 1.4)
    lay = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((tw / 2, th / 2), text, font=f, fill=(58, 34, 16, 255), anchor='mm', features=FEAT)
    lay = lay.rotate(-ang, resample=Image.BICUBIC, expand=True)
    lay = lay.resize((max(1, lay.size[0] // S), max(1, lay.size[1] // S)), Image.LANCZOS)
    im = Image.fromarray(a).convert('RGBA')
    im.alpha_composite(lay, (int(round(X0 + cx - lay.size[0] / 2)), int(round(Y0 + cy - lay.size[1] / 2))))
    # hai hộp giấy: xóa chữ nhỏ ở đầu mặt trước
    a = np.asarray(im.convert('RGB')).copy()
    for (bx0, by0, bx1, by1) in ((690, 444, 703, 462), (712, 457, 726, 474)):
        sub = a[by0:by1, bx0:bx1].astype(int)
        kraft = np.median(a[by1 + 2:by1 + 10, bx0 + 2:bx1 - 2].reshape(-1, 3), axis=0)
        dk = (sub.sum(-1) < kraft.sum() - 60)
        sub[dk] = kraft; a[by0:by1, bx0:bx1] = sub.astype(np.uint8)
    return Image.fromarray(a)


def hd_label():
    """Ảnh dự phòng của mô hình 3D (chai Cold Brew, trang Hướng dẫn pha): chữ MeDili và 'MÊ VỊ DI LINH' trên nhãn chai
    xóa bằng tô lấp (inpaint) theo nền nhãn, viết lại 'Dr.Hung' và 'CAO NGUYÊN DI LINH' cùng chỗ. Khớp với assets/hd3d.js đã đổi chữ."""
    im = Image.open(os.path.join(SRC, 'hd-cold-brew.webp')).convert('RGB')
    a = np.asarray(im).copy()
    bgr = cv2.cvtColor(a, cv2.COLOR_RGB2BGR)
    mask = np.zeros(a.shape[:2], np.uint8)
    R, G, B = (a[..., k].astype(int) for k in range(3))
    # chữ đỏ trên nền kem
    box = (194, 430, 290, 476)
    sub = (R - G > 40) & (R - B > 30)
    m1 = np.zeros_like(mask); m1[box[1]:box[3], box[0]:box[2]] = sub[box[1]:box[3], box[0]:box[2]]
    # chữ kem trên dải đỏ
    box2 = (206, 568, 278, 590)
    sub2 = (G > 120) & (B > 100)
    m2 = np.zeros_like(mask); m2[box2[1]:box2[3], box2[0]:box2[2]] = sub2[box2[1]:box2[3], box2[0]:box2[2]]
    mask = cv2.dilate(((m1 | m2) > 0).astype(np.uint8) * 255, np.ones((3, 3), np.uint8), iterations=3)
    bgr = cv2.inpaint(bgr, mask, 7, cv2.INPAINT_TELEA)
    im = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).convert('RGBA')
    S = 4
    lay = Image.new('RGBA', (im.size[0] * S, im.size[1] * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    red = (160, 50, 38, 255)
    f = fit('Dr.Hung', lambda s: cormi(s, 700), 104 * S, 62 * S)
    d.text((241 * S, 470 * S), 'Dr.Hung', font=f, fill=red, anchor='ms', features=FEAT)
    fb = fit('CAO NGUYÊN DI LINH', lambda s: font('BeVietnamPro-Bold.ttf', s), 92 * S, 11 * S)
    d.text((241 * S, 584 * S), 'CAO NGUYÊN DI LINH', font=fb, fill=(243, 230, 207, 255), anchor='ms')
    im.alpha_composite(lay.resize(im.size, Image.LANCZOS))
    im.convert('RGB').save(os.path.join(OUT, 'hd-cold-brew.webp'), 'WEBP', quality=86, method=6)
    print('nhãn chai cold brew: xong')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    what = sys.argv[1:] or ['logo', 'anh', 'the', 'tranh']
    if 'logo' in what:
        logos()
    if 'anh' in what:
        photos()
    if 'thu' in what:   # thử vài ảnh: python3 drhung/anh.py thu g-vuon-ba-mau ...
        photos(only=set(sys.argv[sys.argv.index('thu') + 1:]))
    if 'the' in what:
        if not os.path.isdir(CLEAN): photos()
        cards()
        squares()
    if 'tranh' in what:
        ill()
        hd_label()
