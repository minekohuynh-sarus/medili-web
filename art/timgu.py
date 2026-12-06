# Tìm gu cà phê: mở rộng câu "Bạn pha cà phê bằng gì?" từ 2 lên 9 cách pha (chị Ngân 06/12/2026:
# "bị thiếu nhiều cách uống… cold brew, moka, pour… gu và công thức để ra được gu phải chuẩn, theo tiêu chuẩn").
# - Dòng hợp với từng cách pha lấy theo nhãn cách pha ở Cửa hàng (phin, espresso, pha thủ công, cold brew)
#   và cặp dòng–món của Quầy pha (moka, ép Pháp: Phin Robusta Classic; AeroPress, cold drip: Máy Robusta Premium;
#   pour-over: Máy Arabica Premium; túi lọc, cold brew: Phin Robusta Premium).
# - Thêm các dòng đang bán chưa có trong bài (Catimor, Fine Robusta Di Linh, Robusta Honey Di Linh, Arabica Cầu Đất);
#   dòng nào ở trang quản trị chuyển sang "Đang bán" (Signature, Arabica Natural, Arabica Washed) thì tự vào bài.
# - Thanh vị trong kết quả lấy đúng số của trang sản phẩm (Đậm, Ngọt hậu, Chua thanh, Thơm).
# - Công thức theo cách pha, độ đậm và cách uống. Số gốc và câu chữ lấy từ Hướng dẫn pha, Quầy pha, Cỡ xay & định lượng;
#   máy pha lọc theo Chuẩn vàng SCA (55 g mỗi lít, nước 92–96 °C); espresso theo mốc 1:2, 25–30 giây, 9 bar.
# Mã cách pha là số (0–8), không dùng chữ: bộ dịch thay chữ trong mã JS (vd. "phin" có trong từ điển).
import json, re, subprocess

# id trong bài Tìm gu -> id ở Cửa hàng
IDMAP = {'p-rc': 'pc', 'p-rp': 'pp', 'm-rc': 'mc', 'm-rp': 'mp', 'm-rs': 'ms', 'p-ap': 'pa', 'm-ap': 'ma',
         'b-91': 'b91', 'b-82': 'b82', 'b-73': 'b73', 'b-55': 'b55'}
# hai bản phin và máy của cùng một dòng: kết quả không gợi ý cả hai cùng lúc
STEM = {'p-rc': 1, 'm-rc': 1, 'p-rp': 2, 'm-rp': 2, 'p-ap': 3, 'm-ap': 3}
# dòng thêm: id ở Cửa hàng -> (tỷ lệ Arabica a, phân khúc level), cùng thang với bài gốc
EXTRA = {'cat': (1, 2.5), 'frd': (0, 2), 'rh': (0, 2), 'acd': (1, 2.5), 'sig': (0, 2), 'an': (1, 2.5), 'aw': (1, 2.5)}
# 0 phin, 1 espresso, 2 moka, 3 pour-over, 4 máy pha lọc, 5 ép Pháp, 6 AeroPress, 7 cold brew, 8 cold drip
QP = {2: ['pc'], 5: ['pc'], 6: ['mp'], 8: ['mp'], 3: ['ma'], 4: ['pp'], 7: ['pp']}

BREW_Q = '''  { key: "brew", title: "Bạn pha cà phê bằng gì?", hint: "Mỗi cách pha cần cỡ xay và công thức riêng.", opts: [
    { t: "Phin", d: "Pha phin truyền thống", v: 0 },
    { t: "Máy espresso", d: "Ở nhà, văn phòng hoặc quầy pha", v: 1 },
    { t: "Bình moka", d: "Pha trên bếp, kiểu Ý", v: 2 },
    { t: "Pour-over", d: "V60, Chemex, Kalita", v: 3 },
    { t: "Máy pha lọc", d: "Pha cả bình cho văn phòng, khách sạn", v: 4 },
    { t: "Ép Pháp", d: "French press, ngâm rồi ấn", v: 5 },
    { t: "AeroPress", d: "Ngâm rồi ấn qua giấy lọc", v: 6 },
    { t: "Cold brew", d: "Ngâm lạnh qua đêm", v: 7 },
    { t: "Cold drip", d: "Nhỏ giọt lạnh nhiều giờ", v: 8 } ] },
'''


def brews_of(tags, sid):
    t = set(tags)
    out = set()
    if 'phin' in t: out |= {0, 2, 5}
    if 'espresso' in t: out |= {1, 2, 6}
    if 'v60' in t: out |= {3, 4, 5, 6}
    if 'coldbrew' in t: out |= {7, 8}
    out |= {k for k, ids in QP.items() if sid in ids}
    return sorted(out)


def _c(s):
    return re.sub(r'\s+', ' ', (s or '').strip()).rstrip('.')


def patch(tg, prods):
    S = {x['id']: x for x in prods}
    # 1) câu hỏi cách pha
    i = tg.index('  { key: "brew"')
    j = tg.index('] },', i) + len('] },') + 1
    assert tg[j - 1] == '\n'
    tg = tg[:i] + BREW_Q + tg[j:]
    # 2) mỗi dòng có sẵn: cách pha hợp, thanh vị, trang sản phẩm
    for n, (qid, sid) in enumerate(IDMAP.items()):
        x = S[sid]
        m = re.search(r'\{ id: "' + re.escape(qid) + r'", group: "[^"]*", name: "[^"]*", brew: "[^"]*",', tg)
        assert m, qid
        add = (f' brews: {json.dumps(brews_of(x["brews"], sid))}, bars: {json.dumps(x["bars"])},'
               f' sk: {STEM.get(qid, 10 + n)}, f: {json.dumps(x["file"])},')
        tg = tg[:m.end()] + add + tg[m.end():]
    # 3) dòng thêm: chỉ dòng đang bán (Đang bán, hoặc Đang bán · Liên hệ để mua)
    rows = []
    for n, (sid, (a, lv)) in enumerate(EXTRA.items()):
        x = S.get(sid)
        if not x or x['st'] not in ('ban', 'lh'):
            continue
        prices = [v * 1000 if v else None for v in x['p']] if x.get('p') else None
        why = _c(x['head']) + '. Dành cho ' + _c(x['fit'])[:1].lower() + _c(x['fit'])[1:] + '.'
        rows.append('  { id: ' + json.dumps(sid) + ', group: "IV. Dòng đặc sản", name: ' + json.dumps(x['n'], ensure_ascii=False)
                    + ', brew: "", brews: ' + json.dumps(brews_of(x['brews'], sid)) + ', bars: ' + json.dumps(x['bars'])
                    + f', sk: {30 + n}, f: ' + json.dumps(x['file'])
                    + f', a: {a}, level: {lv}, prices: ' + json.dumps(prices) + ', notes: ' + json.dumps(_c(x['taste']), ensure_ascii=False)
                    + ', why: ' + json.dumps(why, ensure_ascii=False) + ' }')
    k = tg.index('\n];', tg.index('const PRODUCTS'))
    if rows:
        tg = tg[:k] + ',\n' + ',\n'.join(rows) + tg[k:]
    # 4) bỏ công thức hai cách pha cũ; thay cách chấm điểm và thêm công thức theo cách pha
    i = tg.index('const RECIPES = {')
    j = tg.index('};', i) + 2
    tg = tg[:i].rstrip() + '\n' + tg[j:].lstrip('\n')
    tg = tg[:tg.index('function scoreAnswers')] + SCORE_JS + RECIPE_JS
    return tg


# Chấm điểm như bài gốc (tỷ lệ Arabica và phân khúc). Hai dòng bằng điểm thì dòng có thanh vị gần gu hơn đứng trước;
# bản phin và bản máy của cùng một dòng chỉ giữ một.
SCORE_JS = r'''/* Gu mục tiêu theo thanh vị Đậm, Ngọt hậu, Chua thanh, Thơm: độ đậm quyết định Đậm, vị yêu thích quyết định ba thanh còn lại. */
const GU_DAM = [45, 65, 80, 95], GU_VI = [[35, 10, 25], [70, 25, 50], [70, 45, 60], [65, 70, 80]];
function scoreAnswers(ans) {
  const at = k => QUESTIONS.findIndex(q => q.key === k), get = k => QUESTIONS[at(k)].opts[ans[at(k)]];
  const weighted = [[get("flavor").a, 2], [get("strength").a, 2], [get("milk").a, 1]].filter(x => x[0] !== null);
  const targetA = weighted.reduce((s, x) => s + x[0] * x[1], 0) / weighted.reduce((s, x) => s + x[1], 0);
  const targetL = get("level").level, tb = [GU_DAM[ans[at("strength")]], ...GU_VI[ans[at("flavor")]]], seen = new Set();
  return PRODUCTS.filter(p => p.brews.includes(get("brew").v)).map(p => {
    const pct = Math.max(50, Math.round(100 - 55 * Math.abs(p.a - targetA) - 12 * Math.abs(p.level - targetL)));
    return { p, pct, dist: Math.abs(p.a - targetA), gap: p.bars.reduce((s, v, i) => s + Math.abs(v - tb[i]), 0) };
  }).sort((x, y) => y.pct - x.pct || x.dist - y.dist || x.gap - y.gap).filter(r => !seen.has(r.p.sk) && seen.add(r.p.sk));
}
'''

RECIPE_JS = r'''const BAR_N = ["Đậm", "Ngọt hậu", "Chua thanh", "Thơm"];
const fN = n => (Math.round(n * 10) / 10).toLocaleString('vi-VN');
const [PHIN, ESP, MOKA, POUR, DRIP, FRENCH, AERO, COLD, CDRIP] = [0, 1, 2, 3, 4, 5, 6, 7, 8];
/* Theo mã cách pha. g: cách xay khi đặt hàng; lv, um: cỡ xay (µm) như trang Cỡ xay & định lượng;
   r: tỷ lệ nước theo độ đậm Nhẹ, Vừa, Đậm, Rất đậm; u: trang Cỡ xay của cách pha đó. */
const BREWS = [
  { n: "Phin", g: "Xay cho phin", lv: "Vừa đến vừa thô", um: [600, 1000], tp: "90–96 °C", tm: "6–8 phút", d: 25, r: [4, 3.6, 3.2, 2.8], u: "co-xay.html?cach=phin",
    std: "Mốc của Hướng dẫn pha MeDili: 25 g cà phê, 80 ml nước, tỷ lệ 1:3,2." },
  { n: "Máy espresso", g: "Xay cho máy espresso", lv: "Mịn", um: [200, 350], tp: "90–94 °C", d: 18, u: "co-xay.html?cach=esp",
    std: "Mốc phổ biến của espresso hiện nay: 18 g bột ra 36 g, tỷ lệ 1:2, trong 25–30 giây, áp suất 9 bar." },
  { n: "Bình moka", g: "Nguyên hạt", wb: 1, lv: "Vừa mịn", um: [350, 600], tp: "Nước nóng sẵn, lửa nhỏ", tm: "4–5 phút", d: 18, u: "co-xay.html?cach=moka",
    std: "Mốc của Quầy pha MeDili: 18 g cà phê, 120 ml nước. Bình cỡ khác vẫn giữ nguyên tắc: bột đầy giỏ, nước dưới van an toàn." },
  { n: "Pour-over", g: "Xay pha thủ công", lv: "Vừa mịn đến vừa", um: [500, 850], tp: "90–96 °C", tm: "2 phút 30 giây đến 4 phút", d: 15, r: [17, 16, 15, 14], u: "co-xay.html?cach=v60",
    std: "Mốc của Hướng dẫn pha MeDili: 15 g cà phê, 240 ml nước, tỷ lệ 1:16. Chuẩn vàng SCA cho cà phê lọc là 55 g mỗi lít, khoảng 1:18." },
  { n: "Máy pha lọc", g: "Xay pha thủ công", lv: "Vừa", um: [600, 850], tp: "92–96 °C", tm: "4–8 phút", dl: [50, 55, 60, 65], u: "co-xay.html?cach=may-loc",
    std: "Chuẩn vàng SCA: 55 g cà phê mỗi lít nước, nước 92–96 °C." },
  { n: "Ép Pháp", g: "Nguyên hạt", wb: 1, lv: "Thô", um: [1050, 1300], tp: "90–96 °C", tm: "4–5 phút", d: 20, r: [16, 15, 14, 12], u: "co-xay.html?cach=ep-phap",
    std: "Mốc của Quầy pha MeDili: 20 g cà phê, 300 ml nước, tỷ lệ 1:15." },
  { n: "AeroPress", g: "Xay pha thủ công", lv: "Vừa mịn đến vừa", um: [350, 800], tp: "90–96 °C", tm: "Khoảng 2 phút", d: 15, r: [15, 13.3, 12, 10], u: "co-xay.html?cach=aero",
    std: "Mốc của Quầy pha MeDili: 15 g cà phê, 200 ml nước, khoảng 1:13." },
  { n: "Cold brew", g: "Nguyên hạt", wb: 1, lv: "Thô đến rất thô", um: [1050, 1500], tp: "Ngăn mát", tm: "18–24 giờ", d: 100, dil: [150, 100, 50, 0], u: "co-xay.html?cach=cold-brew",
    std: "Mốc của Hướng dẫn pha MeDili: cốt 1:8, khi uống pha 1 phần cốt với 1 phần nước. Cốt đậy kín trong ngăn mát, dùng trong 3 ngày." },
  { n: "Cold drip", g: "Xay pha thủ công", lv: "Vừa mịn đến vừa", um: [450, 800], tp: "Nước đá lạnh", tm: "4–6 giờ", d: 50, r: [11, 10, 9, 8], u: "co-xay.html?cach=cold-drip",
    std: "Mốc của Quầy pha MeDili: tỷ lệ 1:10, khoảng 1 giọt mỗi giây." }
];
/* k: mã cách pha; s: độ đậm 0–3; m: cách uống 0 đen không đường, 1 đen có đường, 2 sữa đặc, 3 sữa tươi.
   Trả về tên món, bảng số, các bước, phần thêm (sữa, đường), mốc chuẩn, cách xay khi đặt hàng. */
function recipe(k, s, m) {
  const B = BREWS[k], C = { t: B.n, kv: [], st: [], add: [], std: B.std, g: B.g, u: B.u, wb: !!B.wb };
  const gr = n => fN(n) + " g", ml = n => fN(n) + " ml", r5 = n => Math.round(n / 5) * 5;
  const xay = ["Cỡ xay", `${B.lv} · ${fN(B.um[0])}\u2060–\u2060${fN(B.um[1])}\u00a0µm`];   /* không ngắt dòng giữa khoảng số */
  const kv = (d, w, wl, tm) => [["Cà phê", gr(d)], [wl || "Nước", ml(w)], ["Tỷ lệ", "1:" + fN(w / d)], xay, ["Nhiệt độ", B.tp], ["Thời gian", tm || B.tm]];
  const sugar = () => { if (m === 1) C.add.push("Thêm đường tùy gu, khuấy tan khi cà phê còn nóng."); };
  if (k === ESP) {
    /* 0–3 đen theo độ đậm, 4 sữa đặc, 5–7 sữa tươi */
    const di = m < 2 ? s : m === 2 ? 4 : [5, 5, 6, 7][s], y = [36, 54, 36, 27, 36, 36, 36, 36][di];
    const tm = ["25–30 giây", "35–45 giây", "25–30 giây", "20–25 giây"][m < 2 ? s : 0];
    C.t = ["Americano", "Lungo", "Espresso", "Ristretto", "Cà phê sữa máy", "Latte", "Cappuccino", "Flat White"][di];
    C.kv = kv(B.d, y, "Ra ly", tm + ", 9 bar");
    C.kv[1][1] = gr(y);
    C.st = ["Xay 18 g cà phê mịn ngay trước khi pha.", "Dàn đều bột trong tay cầm, nén phẳng, lắp vào máy.",
      y === 36 ? "Chiết khoảng 36 g espresso trong 25–30 giây." : `Chiết khoảng ${y} g espresso trong ${tm}.`];
    if (di === 0) C.st.push(`Rót ${120} ml nước nóng vào ly, thêm espresso lên trên.`);
    if (di === 4) C.st.push("Khuấy espresso với 25–30 ml sữa đặc. Uống đá thì rót vào ly có khoảng 120 g đá.");
    if (di === 5) C.st.push(`Đánh ${240} ml sữa tươi tới 60–65 °C, bọt mịn mỏng.`, "Rót sữa đều vào giữa ly.");
    if (di === 6) C.st.push(`Đánh ${120} ml sữa tươi tới 60–65 °C, tạo nhiều bọt.`, "Rót sữa và phủ lớp bọt lên espresso.");
    if (di === 7) C.st.push(`Đánh ${120} ml sữa tươi tới 60–65 °C, bọt thật mịn.`, "Rót sữa vào espresso, giữ lớp bọt mỏng.");
    C.st.push("Dùng ngay.");
    sugar();
    return C;
  }
  if (k === PHIN) {
    const bx = m === 3, d = bx ? 20 : B.d, w = bx ? 60 : r5(d * B.r[s]);
    C.t = bx ? "Bạc xỉu" : m === 2 ? "Cà phê sữa đá" : "Đen phin";
    if (bx) C.std = "Mốc của Quầy pha MeDili cho bạc xỉu: 20 g cà phê, 60 ml nước, 40 ml sữa đặc, 80 ml sữa tươi, khoảng 120 g đá.";
    C.kv = kv(d, w);
    C.st = ["Tráng phin và ly bằng nước sôi.", "Cho cà phê vào phin, lắc phẳng, đặt nắp gài nhẹ.",
      "Rót khoảng 20 ml nước 90–96 °C, ủ 2–3 phút cho bột nở.", `Rót thêm ${w - 20} ml, chờ nhỏ giọt 3–5 phút.`];
    if (m === 2) {
      C.st.splice(1, 0, "Cho khoảng 30 ml sữa đặc vào ly trước khi đặt phin.");
      C.st.push("Khuấy đều, rót vào ly có khoảng 120 g đá.");
      C.add.push("Uống nóng thì dùng khoảng 25 ml sữa đặc, không cần đá.");
    }
    if (bx) C.st.push(`Cho ${40} ml sữa đặc, ${80} ml sữa tươi vào ly, khuấy đều.`, `Thêm ${120} g đá.`, "Rót cà phê lên trên, khuấy khi uống.");
    sugar();
    return C;
  }
  if (k === COLD) {
    const v = B.dil[s];
    C.t = m === 3 ? "Cold brew sữa" : B.n;
    C.kv = kv(100, 800);
    C.st = ["Cho 100 g cà phê xay thô vào bình hoặc túi lọc.", "Đổ 800 ml nước lọc nguội, khuấy nhẹ cho bột ngấm đều.",
      "Đậy kín, ngâm trong ngăn mát tủ lạnh 18–24 giờ.", "Lọc bỏ bã, giữ lạnh."];
    if (m === 3) C.st.push("Khi uống: 100 ml cốt, 100 ml sữa tươi, khoảng 100 g đá.");
    else C.st.push(v ? `Khi uống: 100 ml cốt, ${v} ml nước, khoảng 100 g đá.` : "Khi uống: rót 100 ml cốt lên khoảng 100 g đá, không pha thêm nước.");
    if (m === 2) C.add.push("Khuấy cốt với 20–30 ml sữa đặc trước khi thêm đá.");
    sugar();
    return C;
  }
  if (k === MOKA) {
    C.kv = kv(B.d, 120);
    C.st = [`Cân ${B.d} g, xay vừa mịn, không mịn bằng espresso.`, "Đổ nước dưới van an toàn, cho cà phê đầy giỏ, không nén.",
      "Vặn chặt, đặt lửa nhỏ.", "Tắt lửa khi cà phê bắt đầu xì bọt.", "Rót ra ly ngay."];
    if (s === 0) C.add.push("Thích nhẹ hơn thì thêm khoảng 60 ml nước nóng.");
    if (s === 3) C.add.push("Muốn đậm hơn, tắt lửa sớm khi được khoảng 90 ml.");
    if (m === 3) C.add.push("Rót cà phê vào 120 ml sữa tươi đánh nóng 60–65 °C.");
  } else if (k === DRIP) {
    const d = B.dl[s];
    C.kv = kv(d, 1000);
    C.st = ["Đặt giấy lọc vào giỏ, tráng bằng nước nóng.", `Cho ${d} g cà phê, lắc nhẹ cho mặt bột phẳng.`,
      "Đổ 1 lít nước vào bình chứa, bấm pha.", "Pha xong, lắc nhẹ bình cho đều rồi rót ra ly."];
    if (s === 3) C.add.push("Tỷ lệ này đậm hơn Chuẩn vàng SCA, hợp với khách quen ly đậm.");
    C.add.push("Chưa uống ngay thì rót sang bình giữ nhiệt, không để lâu trên đế hâm.");
  } else {
    const d = B.d, w = r5(d * B.r[s]);
    C.kv = kv(d, w);
    if (k === POUR) C.st = ["Đặt giấy lọc vào phễu, tráng bằng nước nóng rồi đổ bỏ nước tráng.",
      "Cho 15 g cà phê xay vừa mịn vào giấy lọc, lắc nhẹ cho mặt bột phẳng.",
      "Rót khoảng 30 ml nước từ tâm ra ngoài cho ướt đều, ủ 30–45 giây.", `Rót chậm theo vòng xoắn ốc, chia 2–3 lần cho đủ ${w} ml.`,
      "Để nước chảy hết. Tổng thời gian khoảng 2 phút 30 giây đến 4 phút."];
    if (k === FRENCH) C.st = [`Cân ${d} g, xay thô.`, `Rót ${w} ml nước nóng, khuấy nhẹ.`, "Đậy nắp, ngâm 4 phút.", "Ấn chậm pít-tông xuống đáy.", "Rót hết ra ly ngay."];
    if (k === AERO) C.st = [`Cân ${d} g, xay vừa mịn.`, `Rót ${w} ml nước nóng, khuấy 10 giây.`, "Ngâm 1 phút.", "Ấn nhẹ 30 giây."];
    if (k === CDRIP) C.st = [`Cân ${d} g, xay vừa mịn.`, `Làm ướt bã với ${d} ml nước, nghỉ 10–15 phút.`, `Cho ${w - d} ml nước đá vào ngăn trên.`,
      "Chỉnh van 1 giọt mỗi giây, nhỏ 4–6 giờ.", "Rót lên đá, dùng lạnh."];
  }
  if (m === 2) C.add.push("Mỗi ly thêm 20–30 ml sữa đặc, khuấy tan.");
  if (m === 3 && k !== MOKA) C.add.push(k === CDRIP ? "Pha 1 phần cold drip với 1 phần sữa tươi lạnh." : "Thêm sữa tươi nóng bằng lượng cà phê.");
  sugar();
  return C;
}
'''


def check(tg):
    """Chạy thử mọi tổ hợp câu trả lời: luôn có hai dòng gợi ý khác nhau và đủ công thức."""
    js = tg + r'''
const nb = QUESTIONS.map(q => q.opts.length), bad = [], seen = {};
const go = (a, i) => { if (i === nb.length) { const R = scoreAnswers(a);
    if (R.length < 2 || R[0].p.sk === R[1].p.sk) bad.push('it ' + a.join(''));
    const C = recipe(QUESTIONS[0].opts[a[0]].v, a[1], a[3]);
    if (!C.t || C.kv.length !== 6 || C.st.length < 3 || C.kv.some(r => !r[1] || /NaN|undefined/.test(r[1])) || C.st.some(x => /NaN|undefined/.test(x))) bad.push('ct ' + a.join(''));
    const k = QUESTIONS[0].opts[a[0]].t; seen[k] = seen[k] || new Set(); seen[k].add(R[0].p.id); return; }
  for (let j = 0; j < nb[i]; j++) go([...a, j], i + 1); };
go([], 0);
process.stdout.write(JSON.stringify({ bad: bad.slice(0, 20), n: bad.length, top: Object.fromEntries(Object.entries(seen).map(([k, v]) => [k, [...v]])) }));
'''
    out = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
    assert out['n'] == 0, out['bad']
    return out['top']
