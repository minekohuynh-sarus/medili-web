# Trang Ảnh vườn MeDili (21/11/2026) và khối ảnh nền toàn khung dùng chung (đầu trang, dải ảnh).
# Ảnh do chị Ngân gửi: thư mục Google Drive "11/2026" và ảnh đính kèm trong cuộc trò chuyện. Mọi ảnh đều có logo chìm MeDili.
from kit import *
from kit import _psize

A = lambda k: k           # mã ảnh đính kèm, xem make_photos.SRC
D = lambda p: p            # đường dẫn trong thư mục ảnh Drive đã tải về, xem make_photos.SRC2

# Nhóm ảnh, danh sách ảnh và 12 ảnh của trang Vùng trồng nằm trong art/data/anh-vuon.json (27/11/2026), sửa được ở trang quản trị
# medili.vn/quan-tri: thêm ảnh (trình duyệt thu nhỏ và đóng logo chìm trước khi tải lên), sửa chú thích, đổi nhóm, đổi thứ tự, ẩn.
# Mỗi ảnh: nhom, ten (tên tệp assets/g-<ten>.jpg và g-<ten>-s.jpg), nguon (ảnh gốc cho make_gallery.py; ảnh tải lên ở trang quản trị
# thì null), ty_le (tỷ lệ cắt, null = giữ khung gốc), x, y (tâm cắt), alt, cap (chú thích), an (true = ẩn khỏi web).
# Ảnh đợt 3 (26/11/2026, thư mục Drive "LỌC 10 ẢNH CHỊ NGÂN" và "ĐIỆN THOẠI"): không dùng ảnh có người chụp rõ mặt
# (IMG_0214, IMG_0220, IMG_0253) và ảnh người nữ đội mũ MeDili.
# Ảnh đợt 4 (02/12/2026, thư mục Drive "ẢNH CHỌN LỌC", nguồn dot4/): Cành cà phê (bản chỉnh màu của IMG_0582), Hái cà, Rổ cà phê, Team,
# 20261114_110244 (thay ảnh 110252 cùng cảnh). Không dùng lại IMG_0638: chị Ngân đã xóa khỏi web ngày 27/11/2026. Các ảnh 0582, 0585, 0612, 0614
# đã có từ đợt 3; ảnh vuon-chum-do-xen (IMG_0582 gốc) ẩn khỏi thư viện vì trùng bản chỉnh vuon-chin-mong. IMG_0586 là cùng chùm trái, không đăng thêm.
# Ảnh đợt 5 (18/12/2026, thư mục Drive "HÌNH ẢNH" của chị Nhi, 280 ảnh RAW Sony A7C II chụp 13/12/2026, nguồn dot5/): chị Ngân nhờ lọc ảnh đẹp theo quy trình
# vườn, hái, sơ chế, làm sáng rồi đóng logo. Chọn 15 ảnh: 1 vườn, 6 hái, 8 phơi giàn (nhóm mới "gian"); lấy ảnh JPEG cỡ đầy đủ nhúng trong file ARW,
# nâng vùng tối, giữ màu thật. Không dùng ảnh rõ mặt người, ảnh người nữ đội mũ MeDili (DSC04751-4753) và ảnh chụp bao bì sản phẩm. Đợt này không có ảnh ủ.
# Ảnh đợt 6 (25/12/2026, thư mục Drive "HÌNH (MÁY ẢNH)/RETOUCH SƠ CHẾ NBAN", 58 ảnh đã chỉnh màu cùng buổi chụp 13/12, nguồn dot6/): chị Ngân nhờ lọc 20 ảnh đẹp
# đăng web. Chọn 8 ảnh hái, 12 ảnh phơi giàn, không trùng ảnh đợt 5; vẫn không dùng ảnh rõ mặt và ảnh chụp bao bì. Ảnh tải bản 2400 px từ Drive, chỉ đóng logo.
DATA = os.path.join(HERE, 'data', 'anh-vuon.json')
_J = json.load(open(DATA, encoding='utf8'))
GROUPS = [(g['ma'], g['ten'], g['h2'], g['lead'], [tuple(l) for l in g['links']]) for g in _J['nhom']]
_GK = {g[0] for g in GROUPS}


def _ok(x):
    return (isinstance(x, dict) and not x.get('an') and x.get('nhom') in _GK and re.fullmatch(r'[a-z0-9-]{2,60}', str(x.get('ten', '')))
            and os.path.isfile(os.path.join(OUT, 'assets', f"g-{x['ten']}.jpg")) and os.path.isfile(os.path.join(OUT, 'assets', f"g-{x['ten']}-s.jpg")))


def _t(v, n):
    return re.sub(r'\s+', ' ', re.sub(r'<[^<>]*>|[<>]', '', v)).strip()[:n] if isinstance(v, str) else ''


# (nhóm, tên ảnh, nguồn, tỷ lệ cắt hoặc None = giữ khung gốc, tâm x, tâm y, alt, chú thích): chỉ ảnh đang hiện trên web
GAL = [(x['nhom'], x['ten'], x.get('nguon'), x.get('ty_le'), x.get('x', .5), x.get('y', .5), _t(x.get('alt'), 200) or 'Ảnh vườn MeDili',
        _t(x.get('cap'), 120)) for x in _J['anh'] if _ok(x)]
GAL_ALL = [x for x in _J['anh'] if isinstance(x, dict)]   # gồm cả ảnh đang ẩn, cho make_gallery.py
VUNG_TRONG = [n for n in _J.get('vung_trong', []) if n in {x[1] for x in GAL}][:12]

# ảnh nền: tên -> (nguồn, máy tính (tỷ lệ, tâm x, tâm y, rộng ra), điện thoại (...))
BG = {
    # đầu trang chủ: 5 ảnh nền tự đổi theo hành trình từ vườn đến xưởng rang (chị Ngân 02/12/2026: chọn 5 ảnh đẹp nhất, nền tự đổi ảnh).
    # Không dùng ảnh bàn tay (chị Ngân 27/11/2026: ảnh bàn tay hái trước đây bị xấu). Máy tính 16:9, chủ thể nằm nửa phải vì chữ ở nửa trái;
    # điện thoại 3:5, chủ thể đặt ở phần trên khung vì chữ phủ từ khoảng 1/5 chiều cao trở xuống. Số thứ 5 trong cấu hình là độ phóng to.
    'bg-tc-canh': (D('dot4/canh-ca-phe.jpg'), (16 / 9, .5, .5, 1920), (3 / 5, .52, .5, 900)),
    'bg-tc-ro': (D('dot4/ro-ca-phe.jpg'), (16 / 9, .38, .5, 1920, 1.33), (3 / 5, .585, .5, 900)),
    'bg-tc-phoi': (A('ce2fd9de'), (16 / 9, .5, .55, 1920), (3 / 5, .55, .5, 900)),
    'bg-tc-rang': (A('e9fd1566'), (16 / 9, .5, .56, 1920), (3 / 5, .65, .66, 900, 1.5)),
    'bg-tc-hat': (A('2149f183'), (16 / 9, .5, .35, 1920), (3 / 5, .53, .51, 900, 1.6)),
    'bg-mua-vu': (A('e7526603'), (12 / 5, .5, .5, 1920), (3 / 4, .55, .5, 900)),
    'bg-trong-kho': (A('b75910ab'), (12 / 5, .5, .62, 1920), (3 / 4, .42, .55, 900)),
    # đầu trang Ảnh vườn (02/12/2026): ảnh "Cành cà phê" trong thư mục Drive "ẢNH CHỌN LỌC" thay ảnh bàn tay; tên tệp mới để khách không thấy ảnh cũ còn lưu
    'bg-anh-vuon-2': (D('dot4/canh-ca-phe.jpg'), (12 / 5, .5, .45, 1920), (4 / 5, .62, .4, 900)),
}

# ---------- ảnh nền toàn khung ----------
PHOTO_CSS = r'''
/* Ảnh nền toàn khung: đầu trang và dải ảnh. Ảnh neo góc dưới phải để logo chìm luôn còn trong khung; lớp phủ nâu cà phê, không đen. */
.phero,.pband{position:relative;isolation:isolate;overflow:hidden;background:#2A1810;color:#FFF3E4}
.phero>picture,.pband>picture{position:absolute;inset:0;z-index:-2;display:block}
.phero>picture img,.pband>picture img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;object-position:100% 100%}
.phero::before,.pband::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;
  background:linear-gradient(90deg,rgba(36,20,11,.9) 0%,rgba(36,20,11,.76) 30%,rgba(36,20,11,.34) 58%,rgba(36,20,11,.06) 80%),linear-gradient(0deg,rgba(36,20,11,.32),rgba(36,20,11,0) 34%)}
.ph-in{max-width:1320px;margin:auto;display:grid;align-content:center;min-height:min(86vh,860px);padding-block:56px 64px;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.ph-txt{max-width:610px;min-width:0}
.phero .lgk{display:block;width:min(240px,64vw);height:auto;margin:0 0 14px}
.phero h1{font:800 clamp(2.5rem,5.8vw,4.6rem)/1.07 var(--display);margin:10px 0;color:#FFF3E4;text-wrap:balance;text-shadow:0 2px 22px rgba(24,12,6,.4)}
.pband h2{font:800 clamp(2rem,4.2vw,3.2rem)/1.1 var(--display);margin:8px 0;color:#FFF3E4;text-wrap:balance;text-shadow:0 2px 22px rgba(24,12,6,.4)}
.phero h1 em,.pband h2 em{font-style:normal;color:#F4B47C}
.phero .eye,.pband .eye{color:#F4CC97}
.phero .sub,.pband p.sub{font-size:1.06rem;line-height:1.62;color:rgba(255,243,228,.93);max-width:56ch;margin:0;text-wrap:pretty}
.pband .k{color:rgba(255,243,228,.8)}
.phero .btn,.pband .btn{border-color:rgba(255,243,228,.72);color:#FFF3E4;background:rgba(42,24,14,.28)}
.phero .btn:hover,.pband .btn:hover{border-color:#FFF3E4;background:rgba(255,243,228,.14)}
.phero .btn.main,.pband .btn.main{background:#B9442A;border-color:#B9442A;color:#FFF6EC}
.phero .btn.main:hover,.pband .btn.main:hover{background:#CC5536;border-color:#CC5536}
.phero .btn:focus-visible,.pband .btn:focus-visible{outline:3px solid #F4CC97;outline-offset:2px}
.phero.ph-s .ph-in{min-height:clamp(380px,40vw,560px)}
.pband .ph-in{min-height:clamp(400px,42vw,620px)}
.ph-nav{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.ph-nav a{display:inline-flex;align-items:baseline;gap:6px;border:1px solid rgba(255,243,228,.6);border-radius:999px;padding:7px 14px;color:#FFF3E4;text-decoration:none;font:600 .9rem var(--body);background:rgba(42,24,14,.3)}
.ph-nav a small{font:700 12px var(--mono);color:#F4CC97}
.ph-nav a:hover{background:rgba(255,243,228,.16);border-color:#FFF3E4}
@media (max-width:820px){
  .phero::before,.pband::before{background:linear-gradient(180deg,rgba(36,20,11,.08) 0%,rgba(36,20,11,.5) 20%,rgba(36,20,11,.82) 40%,rgba(36,20,11,.84) 78%,rgba(36,20,11,.4) 100%)}
  .ph-in,.phero.ph-s .ph-in,.pband .ph-in{min-height:0;align-content:end;padding-block:42vw 104px}
  .phero.ph-s .ph-in,.pband .ph-in{padding-top:34vw}
}
'''


def _bg(name, alt, first=False):
    w, h = _psize(f'{name}.jpg')
    wm, hm = _psize(f'{name}-m.jpg')
    ld = ' fetchpriority="high"' if first else ' loading="lazy"'
    return (f'<picture><source media="(max-width:820px)" srcset="assets/{name}-m.jpg" width="{wm}" height="{hm}">'
            f'<img src="assets/{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" decoding="async"{ld}></picture>')


def band(name, alt, eye, h2, sub, cta='', label=''):
    return (f'<section class="pband" aria-label="{esc(label or re.sub("<[^>]+>", "", h2))}">{_bg(name, alt)}<div class="ph-in"><div class="ph-txt">'
            f'<p class="eye">{eye}</p><h2>{h2}</h2><p class="sub">{sub}</p>' + (f'<div class="cta">{cta}</div>' if cta else '') + '</div></div></section>')


TC_SLIDES = ['bg-tc-canh', 'bg-tc-ro', 'bg-tc-phoi', 'bg-tc-rang', 'bg-tc-hat']   # trái chín, thu hái, phơi, rang, hạt rang

SLIDE_CSS = r'''
/* Ảnh nền đầu trang chủ tự đổi (02/12/2026): mỗi ảnh 6 giây, chuyển mờ dần, phóng nhẹ; ảnh 2-5 chỉ tải sau khi trang tải xong.
   Nút chấm chọn ảnh và nút dừng: máy tính ở giữa mép dưới, điện thoại ở góc trên phải (vùng ảnh không có chữ). */
.phero>.sl-w{position:absolute;inset:0;z-index:-2;overflow:hidden;background:#2A1810}
/* Tiêu đề trang chủ chị Ngân viết dài hơn câu cũ: chữ nhỏ lại một chút để mỗi câu nằm gọn một dòng trên máy tính;
   tiếng Anh, Nhật, Trung có cỡ riêng cho vừa khung chữ 610px. */
.phero[data-sl] h1{font-size:clamp(2.3rem,5vw,4rem)}
.phero[data-sl] h1:lang(en){font-size:clamp(2.3rem,4.5vw,3.6rem)}
.phero[data-sl] h1:lang(ja),.phero[data-sl] h1:lang(zh){font-size:clamp(2rem,3.9vw,3.1rem)}
.sl-w>.sl{position:absolute;inset:0;opacity:0;transition:opacity 1.4s ease}
.sl-w>.sl.on{opacity:1}
.sl-w picture{display:block;width:100%;height:100%}
.sl-w img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;object-position:100% 100%;transform-origin:100% 100%}
@media (prefers-reduced-motion:no-preference){.sl-w>.sl.on img{animation:sl-kb 9s ease-out both}}
@media (prefers-reduced-motion:reduce){.sl-w>.sl{transition:none}}
@keyframes sl-kb{from{transform:scale(1.06)}to{transform:none}}
.sl-c{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);display:flex;align-items:center;padding:0 4px;border-radius:999px;
  background:rgba(42,24,14,.34);border:1px solid rgba(255,243,228,.22);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.sl-d,.sl-p{display:grid;place-items:center;height:40px;min-height:40px;margin:0;padding:0;border:0;border-radius:999px;background:none;color:#FFF3E4;cursor:pointer;-webkit-tap-highlight-color:transparent}
.sl-d{width:26px}
.sl-d i{display:block;width:7px;height:7px;border-radius:999px;background:rgba(255,243,228,.5);transition:width .45s ease,background .45s ease}
.sl-d:hover i{background:rgba(255,243,228,.85)}
.sl-d.on i{width:22px;background:#F4CC97}
.sl-p{width:38px}
.sl-p svg{display:block;width:14px;height:14px;fill:currentColor}
.sl-p .i-pl,.phero.sl-stop .sl-p .i-pa{display:none}
.phero.sl-stop .sl-p .i-pl{display:block}
.sl-d:focus-visible,.sl-p:focus-visible{outline:2px solid #F4CC97;outline-offset:-4px}
@media (max-width:820px){.sl-c{left:auto;right:max(12px,env(safe-area-inset-right,0px));top:12px;bottom:auto;transform:none}}
'''

SLIDE_JS = r'''
(()=>{const h=document.querySelector('.phero[data-sl]');if(!h)return;
const S=[...h.querySelectorAll('.sl-w>.sl')],D=[...h.querySelectorAll('.sl-d')],B=h.querySelector('.sl-p');if(S.length<2||!B)return;
const RM=matchMedia('(prefers-reduced-motion: reduce)'),SD=!!(navigator.connection&&navigator.connection.saveData),T=6000;
let i=0,tm=0,stop=RM.matches||SD,inV=true,busy=false;
const mk=s=>new Promise(r=>{if(s.firstElementChild)return r();
  const p=document.createElement('picture'),so=document.createElement('source'),im=document.createElement('img');
  so.media='(max-width:820px)';so.srcset=s.dataset.m;so.setAttribute('width',s.dataset.mw);so.setAttribute('height',s.dataset.mh);
  im.alt='';im.decoding='async';im.width=+s.dataset.w;im.height=+s.dataset.h;
  im.onload=()=>(im.decode?im.decode().catch(()=>{}):Promise.resolve()).then(r);im.onerror=r;
  im.src=s.dataset.d;p.append(so,im);s.append(p)});
const go=k=>{k=(k+S.length)%S.length;if(k===i||busy)return;busy=true;
  mk(S[k]).then(()=>{S[i].classList.remove('on');D[i].classList.remove('on');D[i].removeAttribute('aria-current');
    i=k;S[i].classList.add('on');D[i].classList.add('on');D[i].setAttribute('aria-current','true');busy=false;
    if(!stop)mk(S[(i+1)%S.length])})};
const run=()=>{clearTimeout(tm);if(stop||!inV||document.hidden)return;tm=setTimeout(()=>{go(i+1);run()},T)};
const sync=()=>{B.setAttribute('aria-pressed',stop?'true':'false');h.classList.toggle('sl-stop',stop)};
D.forEach((d,k)=>d.addEventListener('click',()=>{go(k);run()}));
B.addEventListener('click',()=>{stop=!stop;sync();if(!stop)mk(S[(i+1)%S.length]);run()});
document.addEventListener('visibilitychange',run);
if('IntersectionObserver'in window)new IntersectionObserver(e=>{inV=e[e.length-1].isIntersecting;run()}).observe(h);
if(RM.addEventListener)RM.addEventListener('change',e=>{if(e.matches){stop=true;sync();run()}});
sync();
const start=()=>{if(!stop)mk(S[1]).then(run)};
if(document.readyState==='complete')setTimeout(start,600);else addEventListener('load',()=>setTimeout(start,600),{once:true});
})();
'''


def hero_slides(names, alt, inner, label='Ảnh đầu trang'):
    """Đầu trang có ảnh nền tự đổi. Ảnh đầu tải ngay (ảnh lớn nhất màn hình đầu); các ảnh sau chỉ là chỗ giữ, SLIDE_JS tạo ảnh khi cần."""
    sl = []
    for k, name in enumerate(names):
        w, h = _psize(f'{name}.jpg')
        wm, hm = _psize(f'{name}-m.jpg')
        if k == 0:
            sl.append(f'<div class="sl on"><picture><source media="(max-width:820px)" srcset="assets/{name}-m.jpg" width="{wm}" height="{hm}">'
                      f'<img src="assets/{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" decoding="async" fetchpriority="high"></picture></div>')
        else:
            sl.append(f'<div class="sl" data-d="assets/{name}.jpg" data-m="assets/{name}-m.jpg" data-w="{w}" data-h="{h}" data-mw="{wm}" data-mh="{hm}"></div>')
    dots = ''.join('<button type="button" class="sl-d' + (' on" aria-current="true"' if k == 0 else '"') + f' aria-label="Ảnh {k + 1}"><i></i></button>'
                   for k in range(len(names)))
    ctl = (f'<div class="sl-c" role="group" aria-label="{label}">{dots}<button type="button" class="sl-p" aria-pressed="false" aria-label="Dừng chuyển ảnh">'
           '<svg class="i-pa" viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="2.5" width="3" height="11" rx="1"/><rect x="9.5" y="2.5" width="3" height="11" rx="1"/></svg>'
           '<svg class="i-pl" viewBox="0 0 16 16" aria-hidden="true"><path d="M5 2.8v10.4c0 .5.5.8.9.5l8-5.2c.4-.3.4-.8 0-1.1l-8-5.2c-.4-.2-.9.1-.9.6z"/></svg></button></div>')
    return (f'<section class="phero ph-sl" aria-label="Đầu trang" data-sl><div class="sl-w">{"".join(sl)}</div>'
            f'<div class="ph-in"><div class="ph-txt">{inner}</div></div>{ctl}</section>')


def hero(name, alt, inner, cls='phero', first=True):
    return f'<section class="{cls}" aria-label="Đầu trang">{_bg(name, alt, first)}<div class="ph-in"><div class="ph-txt">{inner}</div></div></section>'


def logo_kem():
    return '<img class="lgk" src="assets/logo-kem.png" alt="MeDili Café Di Linh" width="240" height="77">'


# ---------- trang Ảnh vườn ----------
GAL_CSS = r'''
.wrap.av{gap:40px;padding-top:34px}
.gv-grp{display:grid;gap:14px;scroll-margin-top:80px}
.gv-hd{display:grid;gap:4px}
.gv-hd .lead{margin:4px 0 0;max-width:64ch;color:var(--muted)}
.gv-hd .lnks{margin-top:4px}
.gv{columns:4;column-gap:12px}
.gv-i{position:relative;display:block;break-inside:avoid;margin:0 0 12px;border-radius:12px;overflow:hidden;background:var(--tint);border:1px solid var(--rule);transform:translateZ(0)}
.gv-i img{display:block;width:100%;height:auto;aspect-ratio:var(--r);object-fit:cover}
.gv-i:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:no-preference){.gv-i img{transition:transform .5s ease}.gv-i:hover img{transform:scale(1.03)}}
@media (max-width:1100px){.gv{columns:3}}
@media (max-width:700px){.gv{columns:2;column-gap:8px}.gv-i{margin-bottom:8px;border-radius:10px}}
.av-note{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px 16px;align-items:start}
.av-note svg.pi{width:34px;height:34px;color:var(--accent)}
.av-note p{margin:0}
/* xem ảnh lớn */
dialog.lb{position:fixed;inset:0;width:100%;height:100%;max-width:none;max-height:none;margin:0;padding:0;border:0;background:transparent;color:#FFF3E4;overflow:hidden}
dialog.lb::backdrop{background:rgba(26,15,9,.94)}
.lb-f{margin:0;position:absolute;inset:0;display:grid;grid-template-rows:auto auto;align-content:center;justify-items:center;gap:12px;
  padding:max(56px,env(safe-area-inset-top,0px)) 16px max(18px,env(safe-area-inset-bottom,0px))}
.lb-f img{display:block;max-width:min(100%,1600px);max-height:calc(100vh - 190px);max-height:calc(100dvh - 190px);width:auto;height:auto;object-fit:contain;border-radius:8px}
.lb-f figcaption{display:flex;flex-wrap:wrap;gap:4px 14px;justify-content:center;font:500 .95rem/1.4 var(--body);text-align:center;max-width:70ch}
.lb-f figcaption b{font:700 .8rem var(--mono);color:#F4CC97}
.lb button{position:absolute;display:grid;place-items:center;width:46px;height:46px;border-radius:999px;border:1px solid rgba(255,243,228,.6);background:rgba(42,24,14,.55);color:#FFF3E4;cursor:pointer;padding:0}
.lb button svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.lb button:hover{background:rgba(255,243,228,.16);border-color:#FFF3E4}
.lb button:focus-visible{outline:3px solid #F4CC97;outline-offset:2px}
.lb .lb-x{top:max(10px,env(safe-area-inset-top,0px));right:max(12px,env(safe-area-inset-right,0px))}
.lb .lb-p,.lb .lb-n{top:50%;transform:translateY(-50%)}
.lb .lb-p{left:max(12px,env(safe-area-inset-left,0px))}.lb .lb-n{right:max(12px,env(safe-area-inset-right,0px))}
@media (max-width:620px){.lb .lb-p,.lb .lb-n{top:auto;bottom:max(14px,env(safe-area-inset-bottom,0px));transform:none}.lb-f{padding-bottom:max(76px,env(safe-area-inset-bottom,0px))}}
'''

GAL_JS = r'''
(()=>{const L=document.getElementById('lb');if(!L||typeof L.showModal!=='function')return;
const items=[...document.querySelectorAll('.gv-i')],im=L.querySelector('img'),cap=L.querySelector('.lb-c'),num=L.querySelector('.lb-k');let i=0,x0=null;
function show(k){i=(k+items.length)%items.length;const a=items[i],t=a.querySelector('img');im.src=a.getAttribute('href');im.alt=t.alt;cap.textContent=a.dataset.cap||t.alt;num.textContent=(i+1)+' / '+items.length;
 [i+1,i-1].forEach(j=>{const b=items[(j+items.length)%items.length];if(b){const p=new Image();p.src=b.getAttribute('href')}})}
items.forEach((a,k)=>a.addEventListener('click',e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();show(k);L.showModal()}));
L.querySelector('.lb-x').addEventListener('click',()=>L.close());
L.querySelector('.lb-p').addEventListener('click',()=>show(i-1));
L.querySelector('.lb-n').addEventListener('click',()=>show(i+1));
L.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){e.preventDefault();show(i-1)}else if(e.key==='ArrowRight'){e.preventDefault();show(i+1)}});
L.addEventListener('click',e=>{if(e.target===L||e.target.classList.contains('lb-f'))L.close()});
L.addEventListener('pointerdown',e=>{x0=e.clientX});
L.addEventListener('pointerup',e=>{if(x0===null)return;const d=e.clientX-x0;x0=null;if(Math.abs(d)>48)show(i+(d<0?1:-1))});
L.addEventListener('close',()=>{im.removeAttribute('src');const a=items[i];if(a)a.focus({preventScroll:true})});
})();
'''

SVG_X = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
SVG_P = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>'
SVG_N = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
FILE = 'anh-vuon.html'


def _tile(name, alt, cap):
    w, h = _psize(f'g-{name}-s.jpg')
    r = f'{w / h:.4f}'.rstrip('0').rstrip('.')
    return (f'<a class="gv-i" href="assets/g-{name}.jpg" data-cap="{esc(cap)}" style="--r:{r}">'
            f'<img src="assets/g-{name}-s.jpg" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></a>')


def tiles(names):
    """Ô ảnh lấy theo tên trong GAL, đúng thứ tự truyền vào (dùng lại ở trang Vùng trồng Di Linh)."""
    by = {x[1]: x for x in GAL}
    return ''.join(_tile(n, by[n][6], by[n][7]) for n in names if n in by)


def lb_dialog():
    """Khung xem ảnh lớn dùng chung cho mọi trang có lưới ảnh .gv-i (GAL_JS)."""
    return (f'<dialog class="lb" id="lb" aria-label="Xem ảnh lớn"><figure class="lb-f"><img alt=""><figcaption><span class="lb-c"></span><b class="lb-k"></b></figcaption></figure>'
            f'<button class="lb-x" type="button" aria-label="Đóng">{SVG_X}</button><button class="lb-p" type="button" aria-label="Ảnh trước">{SVG_P}</button>'
            f'<button class="lb-n" type="button" aria-label="Ảnh sau">{SVG_N}</button></dialog>')


def counts():
    return {g: sum(1 for x in GAL if x[0] == g) for g, *_ in GROUPS}


def page():
    n = counts()
    nav = ''.join(f'<a href="#{g}">{t} <small>{n[g]}</small></a>' for g, t, *_ in GROUPS if n[g])
    dry = 'phơi trên giàn cao và sân phơi, xay xát' if n.get('gian') else 'phơi và xay xát'   # nhóm Phơi giàn (đợt 5, 18/12/2026)
    top = hero('bg-anh-vuon-2', 'Những chùm cà phê chín đỏ mọng trên cành, nền lá xanh',
               f'<p class="eye">Ảnh vườn MeDili · {len(GAL)} ảnh</p><h1>Từ cành chín <em>đến sân phơi.</em></h1>'
               + (f'<p class="sub">Mùa vụ cà phê qua từng tấm ảnh: trái chín trên cành, bàn tay hái, máy cày chở bao rời vườn, {dry}, rồi pha cà phê giữa đồi. Bấm vào ảnh để xem lớn.</p>'
                  if n.get('doi') else f'<p class="sub">Mùa vụ cà phê qua từng tấm ảnh: trái chín trên cành, bàn tay hái, máy cày chở bao rời vườn, rồi {dry}. Bấm vào ảnh để xem lớn.</p>') +
               f'<nav class="ph-nav" aria-label="Nhóm ảnh">{nav}</nav>', cls='phero ph-s')
    body = ''
    for k, (g, t, h2, lead, links) in enumerate([x for x in GROUPS if n[x[0]]], 1):
        tiles = ''.join(_tile(name, alt, cap) for gg, name, src, ratio, fx, fy, alt, cap in GAL if gg == g)
        lk = ''.join(f'<a class="lnk" href="{h}">{x}</a>' for h, x in links)
        body += (f'<section class="gv-grp" id="{g}" aria-labelledby="h-{g}"><div class="gv-hd"><p class="eye">{k:02d} · {t}</p>'
                 f'<h2 class="p-h2" id="h-{g}" style="margin:0">{h2}</h2><p class="lead">{lead}</p><div class="lnks">{lk}</div></div>'
                 f'<div class="gv">{tiles}</div></section>\n')
    body += (f'<section class="box av-note">{icon("ghim")}<div class="p-sec" style="gap:6px"><h2 class="p-h2" style="margin:0;font-size:1.6rem">Muốn ghé vườn <em>hoặc xưởng rang?</em></h2>'
             f'<p>Vườn và xưởng rang ở {ADDR_FARM}. Gọi trước để MeDili hẹn lịch: <span class="sel">{PHONE}</span>.</p>'
             '<p class="note">Ảnh trên trang có logo MeDili. Nếu cần dùng ảnh cho bài viết hay sự kiện, bạn vui lòng liên hệ MeDili.</p>'
             f'<div class="cta"><a class="btn main" href="{ZALO}" target="_blank" rel="noopener">Nhắn Zalo MeDili</a><a class="btn" href="vung-trong.html">Vùng trồng Di Linh</a><a class="btn" href="cua-hang.html">Chọn cà phê</a></div></div></section>')
    dlg = lb_dialog()
    return doc(FILE, 'Ảnh vườn MeDili',
               f'Ảnh mùa vụ cà phê của MeDili: vườn vào mùa, hái bằng tay, máy cày chở bao rời vườn, {dry}' + (', pha cà phê giữa đồi.' if n.get('doi') else '.'),
               body + dlg, css=PHOTO_CSS + GAL_CSS, js=GAL_JS, wrap_cls='wrap av', hero=top)
