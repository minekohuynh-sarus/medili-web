# Khối "Clip quay tại vườn MeDili" ở trang Vùng trồng Di Linh (chị Ngân 26/11/2026: bổ sung ảnh và video, rồi "ghép clip lại cho hay").
# Một clip ghép khoảng 40 giây (art/make_montage.py): hoa nở → nắng qua tán → chùm chín → một chùm nhiều độ chín →
# người vườn nhặt cành lá → đồi cà phê trong sương → logo MeDili. Bên cạnh (điện thoại: bên dưới) là danh sách 6 cảnh,
# bấm vào cảnh nào thì clip nhảy tới cảnh đó; cảnh đang chiếu được tô đậm.
# Cách chạy: clip tự chạy (tắt tiếng, lặp lại) khi cuộn tới hơn nửa khung, dừng khi cuộn qua; không tự chạy khi máy bật giảm
# chuyển động hoặc tiết kiệm dữ liệu. Có nút Phát/Dừng và Toàn màn hình (WCAG 2.2.2). Chọn bản tải theo màn hình và mạng: xem
# ghi chú "Chất lượng phát" ở hàm _player (03/12/2026).
# Dữ liệu clip (tệp video, ảnh chờ, lời giới thiệu, tên và mốc giây từng cảnh) nằm trong art/data/clip-vuon.json (27/11/2026),
# "tieng": true khi clip có nhạc (02/12/2026, phim giới thiệu vườn 62 giây có nhạc "Mê Vị Di Linh"): thêm nút Bật tiếng,
# clip vẫn tự chạy ở chế độ tắt tiếng, khách bấm nút mới nghe nhạc.
# sửa được ở trang quản trị medili.vn/quan-tri. make_montage.py dựng lại clip thì ghi lại mốc cảnh vào file này.
from kit import *

DATA = os.path.join(HERE, 'data', 'clip-vuon.json')
# Phim thứ hai (chị Ngân 02/12/2026: "thêm 1 video nữa" từ thư mục Drive "VIDEO", cảnh không trùng phim thứ nhất):
# "Phơi và xay", quay dọc 9:16, khối riêng ngay dưới phim thứ nhất. Dữ liệu ở art/data/clip-vuon-2.json; tiêu đề lấy từ
# khóa "h2" và "h2em" (phần in nghiêng), liên kết dưới khối ở "lnks". Khung dọc: video bên trái, danh sách công đoạn bên phải.
# Chị Ngân 02/12/2026: phim này là cách sơ chế nhân truyền thống của Cà Sẻ Robusta, dành cho gu pha phin Việt Nam
# (khác dòng specialty ở phim thứ nhất).
DATA2 = os.path.join(HERE, 'data', 'clip-vuon-2.json')


def _t(v, n):
    return re.sub(r'\s+', ' ', re.sub(r'<[^<>]*>|[<>]', '', v)).strip()[:n] if isinstance(v, str) else ''


def _f(v):
    v = str(v or '')
    return v if re.fullmatch(r'[a-z0-9-]+\.(mp4|jpg)', v) and os.path.isfile(os.path.join(OUT, 'assets', v)) else ''


def load(path=DATA):
    try:
        d = json.load(open(path, encoding='utf8'))
    except (FileNotFoundError, ValueError):
        return None
    if not isinstance(d, dict) or d.get('an') or not _f(d.get('hd')) or not _f(d.get('poster')):
        return None
    canh = []
    for c in d.get('canh') or []:
        if isinstance(c, dict) and isinstance(c.get('t'), (int, float)) and isinstance(c.get('s'), (int, float)) and _t(c.get('cap'), 90) and _f(c.get('anh')):
            canh.append(dict(t=round(float(c['t']), 2), s=round(float(c['s']), 2), cap=_t(c['cap'], 90), anh=c['anh']))
    return dict(hd=d['hd'], fhd=_f(d.get('fhd')), sd=_f(d.get('sd')) or d['hd'], poster=d['poster'], w=int(d.get('w') or 1280), h=int(d.get('h') or 720),
                lead=_t(d.get('lead'), 400), label=_t(d.get('label'), 300) or 'Clip quay tại vườn MeDili', canh=sorted(canh, key=lambda c: c['s'])[:8],
                tieng=d.get('tieng') is True, eye=_t(d.get('eye'), 80), h2=_t(d.get('h2'), 80), h2em=_t(d.get('h2em'), 80),
                lnks=[(l['href'], _t(l.get('text'), 60)) for l in (d.get('lnks') or [])[:3] if isinstance(l, dict)
                      and re.fullmatch(r'[a-z0-9-]+\.html([?#][a-z0-9=&-]+)?', str(l.get('href', ''))) and _t(l.get('text'), 60)])

CSS = r'''
/* Clip ghép từ vườn: khung 16:9 + danh sách cảnh. Nút tròn góc dưới trái (logo chìm nằm góc dưới phải). */
.vcg-sec{display:grid;gap:14px;scroll-margin-top:80px}
.vm{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:16px;align-items:start}.vm.vm-1{grid-template-columns:minmax(0,1fr)}
.vcg-sec+.vcg-sec{margin-top:8px}
.vm.vm-d{grid-template-columns:minmax(0,360px) minmax(0,560px);gap:26px;align-items:center}.vm-d .vm-f{aspect-ratio:9/16}
.vm-d .vm-ch{gap:12px}.vm-d .vm-c{grid-template-columns:150px minmax(0,1fr);gap:16px;padding:8px}.vm-d .vm-c img{width:150px;height:84px}
.vm-d .vm-c button{font-size:1rem}
.vm-f{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#231812;border:1px solid var(--rule)}
.vm-f video{display:block;width:100%;height:100%;object-fit:cover;cursor:pointer}
.vm-bar{position:absolute;left:0;right:0;bottom:0;height:4px;background:rgba(255,243,228,.22);pointer-events:none}
.vm-bar i{display:block;height:100%;background:#F4B47C;transform-origin:0 50%;transform:scaleX(0);transition:transform .25s linear}
.vc-b{position:absolute;bottom:14px;display:grid;place-items:center;width:44px;height:44px;padding:0;border-radius:999px;
  border:1px solid rgba(255,243,228,.62);background:rgba(42,24,14,.58);color:#FFF3E4;cursor:pointer;transition:background .2s}
.vc-p{left:14px}.vc-x{left:66px}.vc-s{left:118px}
.vc-b svg{width:19px;height:19px}
.vc-p .i-pa,.vc-p.on .i-pl{display:none}.vc-p.on .i-pa{display:block}
.vc-s .i-on,.vc-s.on .i-off{display:none}.vc-s.on .i-on{display:block}
.vc-b .fi{fill:currentColor;stroke:none}.vc-b .st{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.vc-b:hover{background:#B9442A;border-color:#B9442A}
.vc-b:focus-visible{outline:3px solid #F4CC97;outline-offset:2px}
.vm-ch{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.vm-c{position:relative;display:grid;grid-template-columns:112px minmax(0,1fr);gap:12px;align-items:center;padding:6px;border:1px solid var(--rule);
  border-radius:12px;background:var(--panel);transition:border-color .2s,background .2s}
.vm-c img{display:block;width:112px;height:63px;object-fit:cover;border-radius:8px;background:var(--tint)}
.vm-c button{display:flex;gap:8px;align-items:baseline;min-height:44px;margin:0;padding:4px 2px;border:0;background:none;color:var(--ink);text-align:left;
  font:500 .93rem/1.35 var(--body);cursor:pointer}
.vm-c button::after{content:"";position:absolute;inset:0;border-radius:12px}
.vm-c button b{font:700 .78rem var(--mono);color:var(--accent);flex:none}
.vm-c:hover,.vm-c.on{border-color:var(--accent)}
.vm-c.on{background:var(--tint)}
.vm-c.on button{font-weight:700}
.vm-c button:focus-visible{outline:none}.vm-c button:focus-visible::after{outline:3px solid var(--accent);outline-offset:2px}
@media (max-width:1100px){.vm,.vm.vm-d{grid-template-columns:minmax(0,1fr)}.vm-ch{grid-template-columns:repeat(3,minmax(0,1fr))}
  .vm-d .vm-f{width:100%;max-width:400px;justify-self:center}.vm-d .vm-ch{grid-template-columns:repeat(2,minmax(0,1fr))}
  .vm-c{grid-template-columns:minmax(0,1fr);align-items:start;gap:6px}.vm-c img{width:100%;height:auto;aspect-ratio:16/9}}
@media (max-width:700px){.vc-b{bottom:12px}.vc-p{left:12px}.vc-x{left:62px}.vc-s{left:112px}
  .vm-ch{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:46%;overflow-x:auto;scroll-snap-type:x mandatory;
  overscroll-behavior-x:contain;padding-bottom:6px}.vm-c{scroll-snap-align:start}}
'''

JS = r'''
(()=>{const V=[...document.querySelectorAll('.vm video')];V.forEach(v=>{v.muted=true;
const f=v.closest('.vm-f'),b=f.querySelector('.vc-p'),x=f.querySelector('.vc-x'),bar=f.querySelector('.vm-bar i');
const C=[...v.closest('.vm').querySelectorAll('.vm-c')].map(li=>({li,btn:li.querySelector('button'),t:+li.dataset.t,s:+li.dataset.s}));
const rm=matchMedia('(prefers-reduced-motion: reduce)'),cn=navigator.connection||{},et=String(cn.effectiveType||''),sd=!!cn.saveData,slow=sd||/2g/.test(et);
const auto=()=>!rm.matches&&!sd;let src='';
const pick=()=>{if(src)return;src=slow?v.dataset.sd:(v.dataset.fhd&&et!=='3g'&&matchMedia('(min-width: 900px)').matches?v.dataset.fhd:v.dataset.hd);v.src=src};
const up=()=>{const f=v.dataset.fhd;if(!f||slow||src===f)return;const t=v.currentTime;src=f;v.src=f;v.addEventListener('loadedmetadata',()=>{v.currentTime=t},{once:true})};
const go=()=>{pick();return v.play().catch(()=>{})};
const sync=()=>{const on=!v.paused;b.classList.toggle('on',on);b.setAttribute('aria-label',on?b.dataset.pa:b.dataset.pl)};
v.addEventListener('play',()=>{sync();V.forEach(o=>{if(o!==v&&!o.paused)o.pause()})});v.addEventListener('pause',sync);
const mark=()=>{const t=v.currentTime;let k=0;C.forEach((c,i)=>{if(t>=c.s)k=i});C.forEach((c,i)=>{const on=i===k;c.li.classList.toggle('on',on);
 if(on)c.btn.setAttribute('aria-current','true');else c.btn.removeAttribute('aria-current')});
 if(v.duration)bar.style.transform='scaleX('+(t/v.duration).toFixed(4)+')'};
v.addEventListener('timeupdate',mark);v.addEventListener('seeked',mark);
b.addEventListener('click',()=>{if(v.paused){v.dataset.u='';go()}else{v.dataset.u='1';v.pause()}});
v.addEventListener('click',()=>b.click());
x.addEventListener('click',()=>{pick();if(v.requestFullscreen){up();v.requestFullscreen().then(go).catch(()=>{})}else if(v.webkitEnterFullscreen){go();v.webkitEnterFullscreen()}});
v.addEventListener('fullscreenchange',()=>{v.controls=document.fullscreenElement===v});
const s=f.querySelector('.vc-s');if(s){const ss=()=>{const on=!v.muted;s.classList.toggle('on',on);s.setAttribute('aria-pressed',on?'true':'false')};
 s.addEventListener('click',()=>{v.muted=!v.muted;ss();if(!v.muted&&v.paused){v.dataset.u='';go()}});v.addEventListener('volumechange',ss);ss()}
C.forEach(c=>c.btn.addEventListener('click',()=>{v.dataset.u='';pick();
 const seek=()=>{v.currentTime=c.t;mark()};if(v.readyState>=1)seek();else v.addEventListener('loadedmetadata',seek,{once:true});go()}));
mark();
if('IntersectionObserver' in window){new IntersectionObserver(es=>es.forEach(e=>{
 if(e.isIntersecting&&e.intersectionRatio>=.5){if(auto()&&!v.dataset.u&&v.paused)go()}
 else if(!v.paused&&document.fullscreenElement!==v)v.pause()}),{threshold:[0,.5]}).observe(v)}
})})();
'''

SVG_PL = '<svg class="i-pl" viewBox="0 0 24 24" aria-hidden="true"><path class="fi" d="M8 5.5v13l10.5-6.5z"/></svg>'
SVG_PA = '<svg class="i-pa" viewBox="0 0 24 24" aria-hidden="true"><path class="fi" d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg>'
SVG_FS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="st" d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg>'
SVG_MU = ('<svg class="i-off" viewBox="0 0 24 24" aria-hidden="true"><path class="fi" d="M3.5 9.2h3.6L12 5v14l-4.9-4.2H3.5z"/>'
          '<path class="st" d="M15.6 9.4l5 5.2M20.6 9.4l-5 5.2"/></svg>')
SVG_SO = ('<svg class="i-on" viewBox="0 0 24 24" aria-hidden="true"><path class="fi" d="M3.5 9.2h3.6L12 5v14l-4.9-4.2H3.5z"/>'
          '<path class="st" d="M15.4 9.2a4 4 0 0 1 0 5.6M18.2 6.6a7.6 7.6 0 0 1 0 10.8"/></svg>')


def _num(v):
    return str(float(v))   # 0.0, 7.3 như bản dựng từ make_montage.chapters()


# Chất lượng phát (chị Ngân 03/12/2026: đưa bản "phim giới thiệu vườn chất lượng cao, 1 phút" lên web, cả trang chủ và trang Vùng trồng):
# khóa "fhd" trong clip-vuon.json là bản 1920×1080. Màn hình rộng (từ 900px) tải bản 1080, điện thoại tải bản 1280×720 (vừa độ nét
# màn hình điện thoại), bấm Toàn màn hình thì đổi sang bản 1080 ở đúng giây đang xem. Máy bật tiết kiệm dữ liệu hoặc mạng 2G tải bản
# 854×480; mạng 3G tải bản 720.
def _player(d, doc=False):
    items = ''.join(f'<li class="vm-c" data-t="{_num(c["t"])}" data-s="{_num(c["s"])}"><img src="assets/{c["anh"]}" alt="" width="384" height="216" loading="lazy" decoding="async">'
                    f'<button type="button"><b>{k:02d}</b><span>{esc(c["cap"])}</span></button></li>' for k, c in enumerate(d['canh'], 1))
    chap = f'<ol class="vm-ch" aria-label="Các cảnh trong clip">{items}</ol>' if items else ''
    cls = 'vm' + ('' if chap else ' vm-1') + (' vm-d' if doc else '')
    fhd = f' data-fhd="assets/{d["fhd"]}"' if d.get('fhd') else ''
    return (f'<div class="{cls}"><div class="vm-f">'
            f'<video muted loop playsinline preload="none" poster="assets/{d["poster"]}" width="{d["w"]}" height="{d["h"]}" aria-label="{esc(d["label"])}" '
            f'data-hd="assets/{d["hd"]}"{fhd} data-sd="assets/{d["sd"]}"><source src="assets/{d["hd"]}" type="video/mp4"></video>'
            f'<span class="vm-bar" aria-hidden="true"><i></i></span>'
            f'<button class="vc-b vc-p" type="button" aria-label="Phát clip" data-pl="Phát clip" data-pa="Dừng clip">{SVG_PL}{SVG_PA}</button>'
            f'<button class="vc-b vc-x" type="button" aria-label="Xem toàn màn hình">{SVG_FS}</button>'
            + (f'<button class="vc-b vc-s" type="button" aria-label="Bật tiếng" aria-pressed="false">{SVG_MU}{SVG_SO}</button>' if d['tieng'] else '')
            + '</div>'
            f'{chap}</div>')


def _block(d, sid, eye, h2, h2em, doc=False):
    return (f'<section class="vcg-sec" id="{sid}" aria-labelledby="h-{sid}"><div class="gv-hd"><p class="eye">{esc(eye)}</p>'
            f'<h2 class="p-h2" id="h-{sid}" style="margin:0">{esc(h2)} <em>{esc(h2em)}</em></h2>'
            + (f'<p class="lead">{esc(d["lead"])}</p>' if d['lead'] else '') + '</div>'
            + _player(d, doc)
            + (('<div class="lnks" style="margin-top:0">' + ''.join(f'<a class="lnk" href="{h}">{esc(t)}</a>' for h, t in d['lnks']) + '</div>') if d['lnks'] else '')
            + '</section>')


def home():
    """Phim giới thiệu vườn trên trang chủ, chương 04 · Vùng đất Di Linh, ngay dưới lời giới thiệu (chị Ngân 03/12/2026: "cả hai chỗ")."""
    d = load()
    return f'<div class="pgal vcg-home"><p class="k">Clip quay tại vườn MeDili</p>{_player(d)}</div>' if d else ''


def section():
    out = ''
    d = load()
    if d:
        out += _block(d, 'clip-vuon', 'Clip quay tại vườn MeDili', 'Một mùa', 'ở vườn Di Linh.')
    d2 = load(DATA2)
    if d2 and d2['h2']:
        out += _block(d2, 'clip-vuon-2', d2['eye'] or 'Clip quay tại vườn MeDili', d2['h2'], d2['h2em'], doc=d2['h'] > d2['w'])
    return out
