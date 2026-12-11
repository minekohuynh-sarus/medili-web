# Trang Lịch MeDili 2027 · Xuân Đinh Mùi (chị Ngân yêu cầu 11/12/2026: đưa lịch tờ A1 lên web).
# - Ảnh lịch A1 và hai tệp tải về: assets/lich-medili-2027-A1.pdf (bản in, vector) và assets/lich-medili-2027.jpg.
#   Ảnh và PDF xuất từ bản thiết kế "Lịch MeDili 2027" (canvas Claude Design, bản 2), không dựng lại ở đây.
# - Công cụ xem ngày: âm lịch, can chi, xếp hạng ngày, giờ hoàng đạo, tiết khí, ngày lễ. Dữ liệu tính sẵn ở art/data/lich-2027.json
#   (âm lịch Việt Nam giờ UTC+7, thuật toán Hồ Ngọc Đức, khớp ngày trăng mới thiên văn cả 365 ngày; xếp hạng theo Hoàng đạo theo tháng tiết khí,
#   Thập nhị trực, Nhị thập bát tú, Thiên đức, Nguyệt đức, Thọ tử, Dương công kỵ nhật; Tam nương, Nguyệt kỵ không xếp Rất tốt).
# - Bánh xe năm Đinh Mùi (art/data/lich-2027-banh-xe.svg, chữ trên hình giữ tiếng Việt như bản in; phần giải thích bên cạnh được dịch).
# - Ngũ Hành × 5 dòng cà phê đặc sản, dẫn tới trang sản phẩm.
import os, json
from kit import *

FILE = 'lich-2027.html'
TITLE = 'Lịch MeDili 2027 · Xuân Đinh Mùi'
DESC = ('Lịch MeDili 2027 khổ A1: âm lịch từng ngày, ngày lễ Tết, 24 tiết khí, ngày tốt xấu, giờ hoàng đạo và bánh xe năm Đinh Mùi. '
        'Tải bản in miễn phí hoặc xem ngày ngay trên web.')
_D = os.path.join(HERE, 'data')
DATA = json.load(open(os.path.join(_D, 'lich-2027.json'), encoding='utf8'))
WHEEL = open(os.path.join(_D, 'lich-2027-banh-xe.svg'), encoding='utf8').read()
COUNTS = [sum(1 for d in DATA['days'] if d[4] == k) for k in range(5)]

# Ngũ Hành · 5 dòng cà phê đặc sản (chữ lấy đúng trang sản phẩm; vùng trồng chỉ ghi Di Linh)
NH = [('sp-ngu-hanh-suong.html', 'Sương', 'Mist', 'Kim', '#3B4048', 'Một khoảng lặng giữa ngày', '100% Arabica, Cầu Đất, Lâm Đồng',
       'Socola, cam chanh, chua nhẹ, đắng vừa, ngọt hậu'),
      ('sp-ngu-hanh-rung.html', 'Rừng', 'Forest', 'Mộc', '#0E3B20', 'Ba hạt, một nhịp', '60% Robusta Di Linh, 20% Arabica Cầu Đất, 20% Culi',
       'Đậm, thơm, hậu ngọt'),
      ('sp-ngu-hanh-suoi.html', 'Suối', 'Stream', 'Thủy', '#4A0612', 'Ba hạt chảy chung một dòng', '70% Robusta Honey Di Linh, 20% Arabica Cầu Đất, 10% Culi',
       'Đậm vừa, ngọt mật, thơm, hậu dài'),
      ('sp-ngu-hanh-nang.html', 'Nắng', 'Sunshine', 'Hỏa', '#940C18', 'Đắng đầu lưỡi, ngọt ở hậu vị', '100% Robusta Premium, Di Linh, Lâm Đồng',
       'Cân bằng, đường nâu, caramel, hậu ngọt'),
      ('sp-ngu-hanh-nui.html', 'Núi', 'Mountain', 'Thổ', '#5E2410', 'Đậm, đắng rõ, cho buổi sáng tỉnh táo', '100% Robusta Sẻ tuyển chọn, Di Linh',
       'Đậm đà, đắng rõ, hậu tròn, socola đen')]

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def page():
    nh = ''.join(f'''
  <a class="lc-nh" href="{h}" style="--c:{c}">
   <span class="k">Hành {el}</span>
   <b translate="no">{vi}</b><i translate="no">{en}</i>
   <span class="tag">{tag}</span>
   <span class="o">{orig}</span>
   <span class="t">{taste}</span>
   <span class="go">Xem sản phẩm {ARROW}</span>
  </a>''' for h, vi, en, el, c, tag, orig, taste in NH)
    lv = [('4', 'Rất tốt'), ('3', 'Tốt'), ('2', 'Bình thường'), ('1', 'Xấu'), ('0', 'Rất xấu')]
    legend = ''.join(f'<li><span class="sw lv{k}" aria-hidden="true"></span>{t}<b>{COUNTS[int(k)]} ngày</b></li>' for k, t in lv)
    hero = f'''
<section class="lc-hero" aria-labelledby="h-lc">
 <div>
  <p class="eye">Xuân Đinh Mùi · Lịch MeDili 2027</p>
  <h1 id="h-lc">Lịch MeDili 2027, <em>xem ngày tốt xấu cả năm.</em></h1>
  <p class="lead">Lịch tờ khổ A1 của MeDili cho năm Đinh Mùi: âm lịch từng ngày, ngày lễ Tết, 24 tiết khí, xếp hạng ngày tốt xấu và bánh xe năm 2027. Bạn tải về để in, hoặc chọn ngày ngay trên trang này.</p>
  <div class="cta"><a class="btn main" href="assets/lich-medili-2027-A1.pdf" download>Tải lịch A1 (PDF)</a><a class="btn" href="assets/lich-medili-2027.jpg" download>Tải ảnh lịch (JPG)</a><a class="btn" href="#xem-ngay">Xem ngày tốt xấu</a></div>
  <p class="note">Bản in A1: 594 × 841 mm, khoảng 440 KB. Ảnh: 3368 × 4769 px, khoảng 2,3 MB.</p>
 </div>
 <figure class="lc-fig">
  <a class="lc-poster" href="assets/lich-medili-2027.jpg" target="_blank" rel="noopener">
   <picture><source type="image/webp" srcset="assets/lich-medili-2027-720.webp 720w, assets/lich-medili-2027-xem.webp 1400w" sizes="(max-width:900px) 92vw, 44vw"><img src="assets/lich-medili-2027-xem.jpg" srcset="assets/lich-medili-2027-720.jpg 720w, assets/lich-medili-2027-xem.jpg 1400w" sizes="(max-width:900px) 92vw, 44vw" width="1400" height="1982" alt="Lịch MeDili 2027 khổ A1: bánh xe năm Đinh Mùi giữa hai núi Brahyang, chú dê ngậm cành cà phê, 12 tháng âm dương tô màu ngày tốt xấu"></picture>
  </a>
  <figcaption>Bấm vào ảnh để xem cỡ lớn.</figcaption>
 </figure>
</section>'''
    body = hero + f'''
<section class="p-sec" id="xem-ngay" aria-labelledby="h-xn">
 <p class="eye">Xem ngày tốt xấu 2027</p>
 <h2 class="p-h2" id="h-xn">Chọn một ngày, <em>xem âm lịch và giờ hoàng đạo.</em></h2>
 <p class="lead">Màu ô cho biết ngày tốt hay xấu theo lịch vạn sự truyền thống. Bấm vào một ngày để xem âm lịch, can chi, sao, trực và giờ hoàng đạo.</p>
 <div class="lc-tool" id="lc">
  <div class="lc-cal">
   <div class="lc-nav"><button type="button" class="lc-prev" aria-label="Tháng trước">{CHEV}</button><h3 id="lc-mt" aria-live="polite"></h3><button type="button" class="lc-next" aria-label="Tháng sau">{CHEV}</button></div>
   <div class="lc-ms" aria-label="Chọn tháng"></div>
   <div class="lc-wk" aria-hidden="true"></div>
   <div class="lc-days"></div>
   <ul class="lc-lg" aria-label="Xếp hạng ngày cả năm">{legend}</ul>
  </div>
  <div class="lc-day" aria-live="polite"></div>
 </div>
 <noscript><p class="note">Bật JavaScript để xem ngày, hoặc tải lịch A1 ở trên.</p></noscript>
</section>

<section class="p-sec" id="ngay-rat-tot" aria-labelledby="h-rt">
 <p class="eye">22 ngày rất tốt</p>
 <h2 class="p-h2" id="h-rt">Ngày rất tốt <em>năm 2027.</em></h2>
 <p class="lead">Ngày hoàng đạo, có sao tốt và trực tốt, không phạm Tam nương, Nguyệt kỵ, Dương công kỵ nhật. Bấm một ngày để xem chi tiết.</p>
 <div class="lc-vg"></div>
</section>

<section class="p-sec" id="banh-xe" aria-labelledby="h-bx">
 <p class="eye">Bánh xe năm Đinh Mùi</p>
 <h2 class="p-h2" id="h-bx">Một vòng tròn, <em>cả năm 2027.</em></h2>
 <p class="lead">Bánh xe trên lịch có bốn vòng: 12 con giáp với sao chiếu năm 2027, tám hướng với Cửu tinh năm 2027, Ngũ Hành với năm dòng cà phê đặc sản MeDili, và ly cà phê ở giữa.</p>
 <div class="lc-bx">
  <div class="lc-wh">{WHEEL}</div>
  <div class="lc-info">
   <dl class="lc-facts">
    <div><dt>Tết Nguyên đán</dt><dd>Thứ Bảy, 6/2/2027</dd></div>
    <div><dt>Giao thừa</dt><dd>Đêm 5/2/2027, 29 tháng Chạp. Năm nay không có ngày 30 Tết.</dd></div>
    <div><dt>Nạp âm</dt><dd>Thiên Hà Thủy, nước trên trời</dd></div>
    <div><dt>Cửu tinh</dt><dd>Cửu Tử nhập trung cung</dd></div>
    <div><dt>Phạm Thái Tuế</dt><dd>Tuổi Mùi; tuổi Sửu xung Thái Tuế</dd></div>
    <div><dt>Tam tai</dt><dd>Tuổi Hợi, Mão, Mùi</dd></div>
    <div><dt>Kỵ động thổ</dt><dd>Bắc (Ngũ Hoàng), Tây (Tam sát), Tây Nam (Thái Tuế), Đông Bắc (Tuế phá)</dd></div>
   </dl>
   <details class="lc-acc"><summary>12 con giáp và sao chiếu năm 2027</summary>
    <ul class="lc-rows">
     <li><b>Tý</b><span>Tử Phù</span></li><li><b>Sửu</b><span>Tuế Phá, xung Thái Tuế</span></li><li class="g"><b>Dần</b><span>Long Đức, sao tốt</span></li>
     <li><b>Mão</b><span>Bạch Hổ, tam tai</span></li><li class="g"><b>Thìn</b><span>Phúc Đức, sao tốt</span></li><li><b>Tỵ</b><span>Điếu Khách</span></li>
     <li><b>Ngọ</b><span>Bệnh Phù</span></li><li><b>Mùi</b><span>Thái Tuế, tam tai</span></li><li class="g"><b>Thân</b><span>Thái Dương, sao tốt</span></li>
     <li><b>Dậu</b><span>Tang Môn</span></li><li class="g"><b>Tuất</b><span>Thái Âm, sao tốt</span></li><li><b>Hợi</b><span>Quan Phù, tam tai</span></li>
    </ul>
   </details>
   <details class="lc-acc"><summary>Tám hướng và Cửu tinh năm 2027</summary>
    <ul class="lc-rows">
     <li><b>Bắc</b><span>5 Ngũ Hoàng, sao xấu</span></li><li><b>Đông Bắc</b><span>3 Tam Bích, sao xấu</span></li><li><b>Đông</b><span>7 Thất Xích, sao xấu</span></li>
     <li class="g"><b>Đông Nam</b><span>8 Bát Bạch, sao tốt</span></li><li class="g"><b>Nam</b><span>4 Tứ Lục, sao tốt</span></li><li class="g"><b>Tây Nam</b><span>6 Lục Bạch, sao tốt</span></li>
     <li><b>Tây</b><span>2 Nhị Hắc, sao xấu</span></li><li class="g"><b>Tây Bắc</b><span>1 Nhất Bạch, sao tốt</span></li><li class="g"><b>Trung cung</b><span>9 Cửu Tử, sao tốt</span></li>
    </ul>
   </details>
  </div>
 </div>
</section>

<section class="p-sec" id="ngu-hanh" aria-labelledby="h-nh">
 <p class="eye">Ngũ Hành · cà phê đặc sản MeDili</p>
 <h2 class="p-h2" id="h-nh">Năm hành, <em>năm ly cà phê Di Linh.</em></h2>
 <p class="lead">Tương truyền, đàn dê của chàng Kaldi đã tìm ra trái cà phê. Năm Mùi, mời bạn chọn ly hợp mệnh trong bộ Ngũ Hành của MeDili.</p>
 <div class="lc-nhs">{nh}
 </div>
</section>

<section class="p-sec" id="nghi-le" aria-labelledby="h-nl">
 <p class="eye">Lịch nghỉ lễ, Tết 2027</p>
 <h2 class="p-h2" id="h-nl">Mười ba ngày nghỉ lễ, Tết <em>hưởng nguyên lương.</em></h2>
 <p class="lead">Năm 2027 có thêm hai ngày nghỉ hưởng nguyên lương: 27/7, Ngày Thương binh – Liệt sĩ, và 24/11, Ngày Văn hóa Việt Nam.</p>
 <div class="tw"><table class="lc-tb">
  <thead><tr><th scope="col">Ngày lễ</th><th scope="col">Ngày nghỉ</th></tr></thead>
  <tbody>
   <tr><td>Tết Dương lịch</td><td>Thứ Sáu 1/1 – Chủ nhật 3/1</td></tr>
   <tr><td>Tết Nguyên đán (lịch nghỉ của cán bộ, công chức, viên chức)</td><td>Thứ Năm 4/2 – Thứ Tư 10/2</td></tr>
   <tr><td>Giỗ Tổ Hùng Vương</td><td>Thứ Sáu 16/4 – Chủ nhật 18/4</td></tr>
   <tr><td>Ngày Chiến thắng và Quốc tế Lao động</td><td>Thứ Sáu 30/4 – Thứ Hai 3/5</td></tr>
   <tr><td>Ngày Thương binh – Liệt sĩ</td><td>Thứ Ba 27/7</td></tr>
   <tr><td>Quốc khánh</td><td>Thứ Năm 2/9 – Chủ nhật 5/9</td></tr>
   <tr><td>Ngày Văn hóa Việt Nam</td><td>Thứ Tư 24/11</td></tr>
  </tbody>
 </table></div>
 <p class="note">Doanh nghiệp có thể sắp xếp lịch nghỉ Tết khác, theo thông báo của từng nơi.</p>
</section>

<section class="p-sec" id="cach-tinh" aria-labelledby="h-ct">
 <p class="eye">Cách MeDili xếp hạng ngày</p>
 <h2 class="p-h2" id="h-ct">Theo lịch vạn sự <em>truyền thống.</em></h2>
 <ul class="lc-how">
  <li><b>Hoàng đạo, hắc đạo.</b> Mười hai vị thần trực ngày, tính theo tháng tiết khí. Ngày hoàng đạo được cộng điểm, ngày hắc đạo bị trừ điểm.</li>
  <li><b>Nhị thập bát tú.</b> Hai mươi tám sao luân phiên theo ngày, mười bốn sao tốt và mười bốn sao xấu.</li>
  <li><b>Thập nhị trực.</b> Trực Trừ, Mãn, Định, Thành, Khai được cộng điểm; trực Nguy, Bế bị trừ điểm; trực Phá bị trừ nhiều hơn.</li>
  <li><b>Sao tốt, sao xấu theo tháng.</b> Thiên đức, Nguyệt đức được cộng điểm; Thọ tử bị trừ điểm. Dương công kỵ nhật luôn xếp Rất xấu.</li>
  <li><b>Ngày dân gian kiêng.</b> Tam nương (mùng 3, 7, 13, 18, 22, 27) và Nguyệt kỵ (mùng 5, 14, 23 âm lịch) không xếp Rất tốt.</li>
 </ul>
 <p class="note">Âm lịch tính theo giờ Việt Nam (UTC+7) và đã đối chiếu với ngày trăng mới thiên văn. Xếp hạng ngày mang tính tham khảo; mỗi sách lịch có thể chấm khác nhau.</p>
</section>'''
    js = JS.replace('__DATA__', json.dumps(DATA['days'], separators=(',', ':'))).replace('__TK__', json.dumps(DATA['tietkhi'], separators=(',', ':')))
    return doc(FILE, TITLE, DESC, body, css=CSS, js=js, wrap_cls='wrap pg lc')


CSS = r'''
/* Lịch MeDili 2027 */
.lc{--lv0:#D4C8BC;--lv1:#E6DDD4;--lv3:#F3E2B8;--lv4:#E8C57F;--lvb0:transparent;--lvb1:transparent;--lvb3:transparent;--lvb4:transparent;--sun:#9E3B26}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .lc{--lv0:#2A2421;--lv1:#2F2925;--lv3:#3A2D19;--lv4:#4A3714;--lvb0:#7E7167;--lvb1:#5E554E;--lvb3:#B08A4E;--lvb4:#E0AC4A;--sun:#F29A80}}
:root[data-theme="dark"] .lc{--lv0:#2A2421;--lv1:#2F2925;--lv3:#3A2D19;--lv4:#4A3714;--lvb0:#7E7167;--lvb1:#5E554E;--lvb3:#B08A4E;--lvb4:#E0AC4A;--sun:#F29A80}
.lc-hero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:22px 44px;align-items:center;padding-block:10px 6px}
.lc-hero h1{font:800 clamp(2.6rem,6vw,4.8rem)/1 var(--display);margin:8px 0 12px;letter-spacing:.005em;text-wrap:balance}
.lc-hero h1 em,.lc .p-h2 em{font-style:normal;color:var(--accent)}
.lc-hero .lead{font-size:1.04rem;line-height:1.65}
.lc-hero .note{margin-top:12px}
.lc-fig{margin:0;min-width:0}
.lc-poster{display:block;border-radius:14px;overflow:hidden;border:1px solid var(--rule);box-shadow:var(--sh2,0 20px 40px -24px rgba(42,24,14,.5))}
.lc-poster img{display:block;width:100%;height:auto}
.lc-fig figcaption{font-size:.82rem;color:var(--muted);margin-top:8px}
.lc-tool{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:18px 24px;align-items:start;scroll-margin-top:90px}
.lc-cal{background:var(--panel);border:1px solid var(--rule);border-radius:18px;padding:16px;min-width:0}
.lc-nav{display:flex;align-items:center;justify-content:space-between;gap:10px}
.lc-nav h3{margin:0;font:800 clamp(1.5rem,3vw,2rem)/1.1 var(--display);letter-spacing:.01em;text-align:center}
.lc-nav button{width:44px;height:44px;flex:none;border-radius:50%;border:1px solid var(--rule);background:transparent;color:var(--ink);display:grid;place-items:center;cursor:pointer}
.lc-nav button svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.lc-prev svg{transform:rotate(90deg)}.lc-next svg{transform:rotate(-90deg)}
.lc-nav button:hover{border-color:var(--accent);color:var(--accent)}
.lc-ms{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:4px;margin:12px 0 10px}
.lc-ms button{min-height:32px;border:1px solid var(--rule);border-radius:8px;background:transparent;color:var(--ink);font:600 .85rem var(--body);cursor:pointer;padding:0}
.lc-ms button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.lc-wk,.lc-days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px}
.lc-wk span{font:600 .75rem var(--body);letter-spacing:.06em;color:var(--muted);text-align:center;padding:4px 0}
.lc-wk span:last-child{color:var(--sun)}
.lc-d{position:relative;min-height:58px;border:1px solid transparent;border-radius:9px;background:transparent;color:var(--ink);text-align:left;padding:5px 6px;cursor:pointer;font:inherit;display:flex;flex-direction:column;justify-content:space-between;gap:2px;min-width:0;box-shadow:inset 0 3px 0 var(--lb,transparent)}
.lc-d.lv0{background:var(--lv0);--lb:var(--lvb0)}.lc-d.lv1{background:var(--lv1);--lb:var(--lvb1)}.lc-d.lv3{background:var(--lv3);--lb:var(--lvb3)}.lc-d.lv4{background:var(--lv4);--lb:var(--lvb4)}
.lc-d .n{font:600 1.1rem/1.1 var(--body);font-variant-numeric:tabular-nums}
.lc-d .l{font-size:12px;line-height:1.2;color:var(--muted);display:flex;align-items:center;gap:3px}
.lc-d.su .n,.lc-d.off .n{color:var(--sun)}
.lc-d.nw .l{color:var(--sun);font-weight:600}
.lc-d.nw .l::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--sun)}
.lc-d.fm .l::before{content:"";width:6px;height:6px;border-radius:50%;border:1.5px solid currentColor;box-sizing:border-box}
.lc-d .ev{position:absolute;top:6px;right:6px;width:7px;height:7px;border-radius:50%;background:var(--sun)}
.lc-d .ev.tk{background:transparent;border:1.5px solid var(--muted)}
.lc-d .bn{display:inline-block;width:8px;height:11px;margin-left:3px;vertical-align:0}
.lc .bn,.lc-day .rk svg{color:var(--sun)}.lc .bn path,.lc-day .rk svg path{stroke:var(--lv4)}
.lc-d .lb{display:none;font-size:12px;line-height:1.15;color:var(--sun);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.lc-d .lb.tk{color:var(--muted);font-style:italic}
.lc-d:hover{border-color:var(--rule)}
.lc-d[aria-pressed="true"]{border-color:var(--accent);box-shadow:inset 0 0 0 1.5px var(--accent)}
.lc-d.td .n{text-decoration:underline;text-underline-offset:3px}
.lc-d.x{visibility:hidden;pointer-events:none}
.lc-lg{list-style:none;margin:14px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 16px;font-size:.86rem;color:var(--muted)}
.lc-lg li{display:flex;align-items:center;gap:7px}
.lc-lg b{font-weight:600;color:var(--ink);margin-left:2px}
.lc-lg .sw{width:22px;height:16px;border-radius:4px;border:1px solid var(--rule);background:var(--bg);box-shadow:inset 0 3px 0 var(--lb,transparent)}
.lc-lg .sw.lv0{background:var(--lv0);--lb:var(--lvb0)}.lc-lg .sw.lv1{background:var(--lv1);--lb:var(--lvb1)}.lc-lg .sw.lv3{background:var(--lv3);--lb:var(--lvb3)}.lc-lg .sw.lv4{background:var(--lv4);--lb:var(--lvb4)}
.lc-day{background:var(--panel);border:1px solid var(--rule);border-radius:18px;padding:18px 20px;min-width:0;display:grid;gap:12px}
.lc-day .dd{font:800 clamp(1.5rem,3vw,2rem)/1.1 var(--display);margin:0}
.lc-day .ld{margin:0;color:var(--muted)}
.lc-day .rk{display:inline-flex;align-items:center;gap:8px;align-self:start;justify-self:start;border-radius:999px;padding:6px 14px;font:600 .95rem var(--body);background:var(--tint);color:var(--ink);box-shadow:inset 0 0 0 1px var(--rule)}
.lc-day .rk.lv0{background:var(--lv0)}.lc-day .rk.lv1{background:var(--lv1)}.lc-day .rk.lv3{background:var(--lv3)}.lc-day .rk.lv4{background:var(--lv4)}
.lc-day dl{margin:0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:7px 14px;font-size:.93rem;line-height:1.45}
.lc-day dt{color:var(--muted)}
.lc-day dd{margin:0;font-weight:600}
.lc-day dd small{font-weight:400;color:var(--muted);font-size:.86rem}
.lc-day .ok{color:var(--good)}.lc-day .ng{color:var(--sun)}
.lc-day .ev{margin:0;font-weight:600;color:var(--sun)}
.lc-vg{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}
.lc-vg button{display:grid;gap:2px;text-align:left;background:var(--lv4);color:var(--ink);border:1px solid var(--rule);border-radius:12px;padding:10px 12px;cursor:pointer;font:inherit;min-height:44px;box-shadow:inset 0 3px 0 var(--lvb4)}
.lc-vg button b{font:800 1.35rem/1.05 var(--display);letter-spacing:.01em}
.lc-vg button span{font-size:.82rem;color:var(--ink);opacity:.82}
.lc-vg button:hover{border-color:var(--accent)}
.lc-bx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px 36px;align-items:start}
.lc-wh{min-width:0}
.lc-wheel{display:block;width:100%;height:auto;max-width:620px;margin-inline:auto}
.lc-info{display:grid;gap:12px;min-width:0}
.lc-facts{margin:0;display:grid;gap:0;border-top:1px solid var(--rule)}
.lc-facts>div{display:grid;grid-template-columns:minmax(120px,.42fr) minmax(0,1fr);gap:4px 14px;padding:10px 2px;border-bottom:1px solid var(--rule)}
.lc-facts dt{color:var(--muted);font-size:.9rem}
.lc-facts dd{margin:0;font-weight:600}
.lc-acc{background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:0 16px}
.lc-acc summary{cursor:pointer;min-height:48px;display:flex;align-items:center;font:600 .98rem var(--body)}
.lc-rows{list-style:none;margin:0 0 14px;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:6px 14px}
.lc-rows li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px;align-items:baseline;font-size:.9rem;padding:5px 0;border-bottom:1px dashed var(--rule)}
.lc-rows b{font-weight:700;min-width:5.5em}
.lc-rows span{color:var(--muted)}
.lc-rows li.g span{color:var(--good);font-weight:600}
.lc-nhs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.lc-nh{display:flex;flex-direction:column;gap:6px;background:var(--panel);border:1px solid var(--rule);border-top:4px solid var(--c);border-radius:16px;padding:16px;color:var(--ink);text-decoration:none;min-width:0}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .lc-nh{border-top-color:color-mix(in srgb,var(--c) 45%,#F3E6CF)}}
:root[data-theme="dark"] .lc-nh{border-top-color:color-mix(in srgb,var(--c) 45%,#F3E6CF)}
.lc-nh .k{color:var(--accent)}
.lc-nh b{font:800 2rem/1 var(--display);letter-spacing:.01em}
.lc-nh i{font:italic 600 1.05rem var(--sign);color:var(--muted)}
.lc-nh .tag{font-weight:600;font-size:.92rem;line-height:1.45}
.lc-nh .o,.lc-nh .t{font-size:.86rem;line-height:1.5;color:var(--muted)}
.lc-nh .go{margin-top:auto;padding-top:6px;display:flex;align-items:center;gap:6px;color:var(--accent);font-weight:600;font-size:.9rem}
.lc-nh .go svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.lc-nh:hover{border-color:var(--accent)}.lc-nh:hover b{color:var(--accent)}
.lc .tw{overflow-x:auto;-webkit-overflow-scrolling:touch}
.lc-tb{width:100%;border-collapse:collapse;font-size:.95rem}
.lc-tb th,.lc-tb td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--rule);vertical-align:top}
.lc-tb th{font:600 .78rem var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.lc-tb td:last-child{font-weight:600;white-space:nowrap}
.lc-how{margin:0;padding-left:1.2em;display:grid;gap:8px;max-width:78ch}
.lc-how li{line-height:1.6}
@media (min-width:1101px){.lc-d .lb{display:block}.lc-d{min-height:74px}}
@media (max-width:1100px){.lc-nhs{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:900px){
  .lc-hero,.lc-tool,.lc-bx{grid-template-columns:minmax(0,1fr)}
  .lc-hero .lc-fig{max-width:560px}
  .lc-nhs{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:600px){
  .lc-cal{padding:12px 10px}
  .lc-ms{grid-template-columns:repeat(6,minmax(0,1fr))}
  .lc-wk,.lc-days{gap:3px}
  .lc-d{min-height:52px;padding:4px}
  .lc-d .n{font-size:1rem}
  .lc-nhs{grid-template-columns:minmax(0,1fr)}
  .lc-tb td:last-child{white-space:normal}
}
@media (max-width:400px){.lc-cal{margin-inline:-8px;padding:10px 4px;border-radius:14px}}
@media (pointer:coarse){.lc-ms button,.lc-vg button{min-height:44px}.lc-acc summary{min-height:48px}}
'''

# Chữ trong JS viết tiếng Việt: bộ dịch (i18n.py) tự thay ở bản EN/JA/ZH. Danh sách gộp bằng dấu | để dịch một lần, giữ đúng thứ tự.
JS = r'''
(()=>{const R=document.getElementById('lc');if(!R)return;
const DAYS=__DATA__,TKD=__TK__;
const P=s=>s.split('|');
const WD=P('Thứ Hai|Thứ Ba|Thứ Tư|Thứ Năm|Thứ Sáu|Thứ Bảy|Chủ nhật');
const WS=P('T2|T3|T4|T5|T6|T7|CN');
const MN=P('Tháng 1|Tháng 2|Tháng 3|Tháng 4|Tháng 5|Tháng 6|Tháng 7|Tháng 8|Tháng 9|Tháng 10|Tháng 11|Tháng 12');
const LM=P('Giêng|Hai|Ba|Tư|Năm|Sáu|Bảy|Tám|Chín|Mười|Một|Chạp');
const CAN=P('Giáp|Ất|Bính|Đinh|Mậu|Kỷ|Canh|Tân|Nhâm|Quý');
const CHI=P('Tý|Sửu|Dần|Mão|Thìn|Tỵ|Ngọ|Mùi|Thân|Dậu|Tuất|Hợi');
const TH=P('Thanh Long|Minh Đường|Thiên Hình|Chu Tước|Kim Quỹ|Kim Đường|Bạch Hổ|Ngọc Đường|Thiên Lao|Huyền Vũ|Tư Mệnh|Câu Trận');
const TR=P('Kiến|Trừ|Mãn|Bình|Định|Chấp|Phá|Nguy|Thành|Thu|Khai|Bế');
const SA=P('Giác|Cang|Đê|Phòng|Tâm|Vĩ|Cơ|Đẩu|Ngưu|Nữ|Hư|Nguy|Thất|Bích|Khuê|Lâu|Vị|Mão|Tất|Chủy|Sâm|Tỉnh|Quỷ|Liễu|Tinh|Trương|Dực|Chẩn');
const TK=P('Tiểu hàn|Đại hàn|Lập xuân|Vũ thủy|Kinh trập|Xuân phân|Thanh minh|Cốc vũ|Lập hạ|Tiểu mãn|Mang chủng|Hạ chí|Tiểu thử|Đại thử|Lập thu|Xử thử|Bạch lộ|Thu phân|Hàn lộ|Sương giáng|Lập đông|Tiểu tuyết|Đại tuyết|Đông chí');
const LV=P('Rất xấu|Xấu|Bình thường|Tốt|Rất tốt');
const KQ=P('xấu|bình thường|tốt');
const DT=P('Can chi|Thần trực ngày|Trực|Sao|Sao theo tháng|Tiết khí|Giờ hoàng đạo');
const GIO=P('Tý (23–1 giờ)|Sửu (1–3 giờ)|Dần (3–5 giờ)|Mão (5–7 giờ)|Thìn (7–9 giờ)|Tỵ (9–11 giờ)|Ngọ (11–13 giờ)|Mùi (13–15 giờ)|Thân (15–17 giờ)|Dậu (17–19 giờ)|Tuất (19–21 giờ)|Hợi (21–23 giờ)');
const FL=[[1,'Thiên đức, ngày tốt','ok'],[2,'Nguyệt đức, ngày tốt','ok'],[4,'Thọ tử, ngày xấu','ng'],[8,'Dương công kỵ nhật, ngày rất xấu','ng'],[16,'Tam nương, dân gian kiêng','ng'],[32,'Nguyệt kỵ, dân gian kiêng','ng']];
const EV={'1-1':'Tết Dương lịch','1-30':'Ông Công, Ông Táo','2-5':'Giao thừa','2-6':'Mùng 1 Tết','2-7':'Mùng 2 Tết','2-8':'Mùng 3 Tết','2-9':'Nghỉ bù Tết','2-10':'Nghỉ bù Tết',
'2-14':'Valentine','2-20':'Rằm tháng Giêng','3-8':'Quốc tế Phụ nữ','4-9':'Tết Hàn thực','4-16':'Giỗ Tổ Hùng Vương','4-30':'Ngày Chiến thắng','5-1':'Quốc tế Lao động','5-3':'Nghỉ bù',
'5-20':'Lễ Phật đản','6-1':'Quốc tế Thiếu nhi','6-9':'Tết Đoan ngọ','7-27':'Ngày Thương binh – Liệt sĩ','8-16':'Lễ Vu Lan','9-2':'Quốc khánh','9-3':'Nghỉ lễ Quốc khánh','9-15':'Tết Trung thu',
'10-1':'Ngày Cà phê Quốc tế','10-20':'Ngày Phụ nữ Việt Nam','11-20':'Ngày Nhà giáo Việt Nam','11-24':'Ngày Văn hóa Việt Nam','12-25':'Giáng sinh'};
const OFF=new Set(['1-1','2-4','2-5','2-6','2-7','2-8','2-9','2-10','4-16','4-30','5-1','5-3','7-27','9-2','9-3','11-24']);
const HD=new Set([0,1,4,5,7,10]),TRG=new Set([1,2,4,8,10]),TRB=new Set([6,7,11]),SAG=new Set([0,3,5,6,7,12,13,15,16,18,20,21,25,27]);
const LG=(document.documentElement.lang||'vi').slice(0,2),CJK=LG==='ja'||LG==='zh';
const ME=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const BEAN='<svg class="bn" viewBox="0 0 12 16" aria-hidden="true"><ellipse cx="6" cy="8" rx="5.2" ry="7.4" fill="currentColor"/><path d="M6 1.4C3.6 5 8.4 11 6 14.4" fill="none" stroke-width="1.5" stroke-linecap="round"/></svg>';
const cc=(a,b)=>CJK?CAN[a]+CHI[b]:CAN[a]+' '+CHI[b];
const mdays=m=>new Date(2027,m,0).getDate();
const doy=(m,d)=>Math.round((Date.UTC(2027,m-1,d)-Date.UTC(2027,0,1))/864e5);
const wdi=(m,d)=>(new Date(2027,m-1,d).getDay()+6)%7;
const sd=(m,d)=>LG==='en'?ME[m-1]+' '+d:CJK?m+'月'+d+'日':d+'/'+m;
const full=(m,d)=>{const w=WD[wdi(m,d)];return LG==='en'?w+', '+ME[m-1]+' '+d+', 2027':CJK?'2027年'+m+'月'+d+'日 '+w:w+', '+d+'/'+m+'/2027'};
const lunar=x=>{const y=2026+x[2],yc=cc((y+6)%10,(y+8)%12),m=LM[x[1]-1];return x[0]<=10?`Mùng ${x[0]} tháng ${m} năm ${yc} âm lịch`:`Ngày ${x[0]} tháng ${m} năm ${yc} âm lịch`};
const T=new Date(),TY=T.getFullYear()===2027;
let cur=TY?T.getMonth()+1:2,sel=TY?[T.getMonth()+1,T.getDate()]:[2,6];
const $=s=>R.querySelector(s),mt=$('#lc-mt'),ms=$('.lc-ms'),wk=$('.lc-wk'),grid=$('.lc-days'),box=$('.lc-day');
wk.innerHTML=WS.map(w=>'<span>'+w+'</span>').join('');
ms.innerHTML=MN.map((n,i)=>'<button type="button" data-m="'+(i+1)+'" aria-label="'+n+'">'+(i+1)+'</button>').join('');
const cell=(m,d)=>{const x=DAYS[doy(m,d)],k=m+'-'+d,w=wdi(m,d),ev=EV[k],tk=TKD[doy(m,d)];
 const cls=['lc-d','lv'+x[4]];if(w===6)cls.push('su');if(OFF.has(k))cls.push('off');if(x[0]===1)cls.push('nw');if(x[0]===15)cls.push('fm');
 if(TY&&m===T.getMonth()+1&&d===T.getDate())cls.push('td');
 const lt=(x[0]===1||d===1)?x[0]+'/'+x[1]:''+x[0];
 const lab=ev?'<span class="lb">'+ev+'</span>':tk!==undefined?'<span class="lb tk">'+TK[tk]+'</span>':'';
 const dot=ev?'<i class="ev"></i>':tk!==undefined?'<i class="ev tk"></i>':'';
 const al=full(m,d)+' · '+LV[x[4]]+(ev?' · '+ev:'')+(tk!==undefined?' · '+TK[tk]:'');
 return '<button type="button" class="'+cls.join(' ')+'" data-d="'+d+'" aria-label="'+al+'" aria-pressed="'+(sel[0]===m&&sel[1]===d)+'"><span class="n">'+d+(x[4]===4?BEAN:'')+'</span><span class="l">'+lt+'</span>'+lab+dot+'</button>'};
const show=m=>{cur=m;mt.textContent=LG==='en'?MN[m-1]+' 2027':CJK?'2027年'+MN[m-1]:MN[m-1]+' · 2027';
 ms.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.m===m)));
 const o=wdi(m,1);let h='';for(let i=0;i<o;i++)h+='<span class="lc-d x" aria-hidden="true"></span>';
 for(let d=1;d<=mdays(m);d++)h+=cell(m,d);grid.innerHTML=h;
 $('.lc-prev').disabled=m===1;$('.lc-next').disabled=m===12};
const info=(m,d)=>{const i=doy(m,d),x=DAYS[i],k=m+'-'+d,ev=EV[k],tk=TKD[i],dc=x[3]%12;
 const y=2026+x[2],mc=cc((y*12+x[1]+3)%10,(x[1]+1)%12),yc=cc((y+6)%10,(y+8)%12);
 const hd=HD.has(x[5]),st=(((dc%6)*2)+8)%12,hrs=[];for(let h=0;h<12;h++)if(HD.has((h-st+12)%12))hrs.push(GIO[h]);
 const q=(g,b)=>g?'<small class="ok">'+KQ[2]+'</small>':b?'<small class="ng">'+KQ[0]+'</small>':'<small>'+KQ[1]+'</small>';
 const fl=FL.filter(f=>x[8]&f[0]).map(f=>'<span class="'+f[2]+'">'+f[1]+'</span>').join('<br>');
 let h='<p class="dd">'+full(m,d)+'</p><p class="ld">'+lunar(x)+'</p>';
 if(ev)h+='<p class="ev">'+ev+'</p>';
 h+='<span class="rk lv'+x[4]+'">'+(x[4]===4?BEAN.replace('class="bn"','width="10" height="14"'):'')+LV[x[4]]+'</span><dl>';
 h+='<dt>'+DT[0]+'</dt><dd>'+`Ngày ${cc(x[3]%10,dc)}, tháng ${mc}, năm ${yc}`+'</dd>';
 h+='<dt>'+DT[1]+'</dt><dd>'+(hd?`Hoàng đạo · ${TH[x[5]]}`:`Hắc đạo · ${TH[x[5]]}`)+' '+q(hd,!hd)+'</dd>';
 h+='<dt>'+DT[2]+'</dt><dd>'+TR[x[6]]+' '+q(TRG.has(x[6]),TRB.has(x[6]))+'</dd>';
 h+='<dt>'+DT[3]+'</dt><dd>'+SA[x[7]]+' '+q(SAG.has(x[7]),!SAG.has(x[7]))+'</dd>';
 if(fl)h+='<dt>'+DT[4]+'</dt><dd>'+fl+'</dd>';
 if(tk!==undefined)h+='<dt>'+DT[5]+'</dt><dd>'+TK[tk]+'</dd>';
 h+='<dt>'+DT[6]+'</dt><dd>'+hrs.join(', ')+'</dd></dl>';
 box.innerHTML=h};
const pick=(m,d,go)=>{sel=[m,d];if(m!==cur)show(m);
 grid.querySelectorAll('.lc-d[data-d]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.d===d)));info(m,d);
 if(go)R.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})};
grid.addEventListener('click',e=>{const b=e.target.closest('.lc-d[data-d]');if(b)pick(cur,+b.dataset.d)});
ms.addEventListener('click',e=>{const b=e.target.closest('button[data-m]');if(b)show(+b.dataset.m)});
$('.lc-prev').addEventListener('click',()=>{if(cur>1)show(cur-1)});
$('.lc-next').addEventListener('click',()=>{if(cur<12)show(cur+1)});
const vg=document.querySelector('.lc-vg');
if(vg){let h='';for(let m=1;m<=12;m++)for(let d=1;d<=mdays(m);d++){const x=DAYS[doy(m,d)];if(x[4]===4)h+='<button type="button" data-m="'+m+'" data-d="'+d+'"><b>'+sd(m,d)+'</b><span>'+WD[wdi(m,d)]+'</span><span>'+lunar(x)+'</span></button>'}
 vg.innerHTML=h;vg.addEventListener('click',e=>{const b=e.target.closest('button[data-m]');if(b)pick(+b.dataset.m,+b.dataset.d,true)})}
show(cur);pick(sel[0],sel[1])})();
'''
