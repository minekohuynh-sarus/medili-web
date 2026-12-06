# Cỡ xay và định lượng (chị Ngân yêu cầu 06/12/2026): trang trong mục Rang & pha.
# Thang 7 cỡ xay theo micromet, 23 cách pha trên thế giới (cỡ xay, liều, nhiệt độ, thời gian), Cỗ máy cỡ xay
# (cối đĩa cắt lớp, kính soi hạt bột cùng tỷ lệ, thanh chỉnh µm, tính liều), các tiêu chuẩn đo độ mịn.
# Ngưỡng 350/600/850/1.050 µm khớp Cỗ máy Công thức pha (congthuc.grindTxt). Tên cỡ của từng cách pha
# khớp Hướng dẫn pha và Quầy pha (phin vừa thô, pour-over vừa mịn, ép Pháp và cold brew thô).
# Trang chỉ ghi "Nguồn tổng hợp", không trích dẫn nguồn cụ thể. Màu mệnh Thổ: nâu, vàng đất, đỏ đất; không xanh, không đen.
import math
from kit import *
from pages_a import head

FILE = 'co-xay.html'
TITLE = 'Cỡ xay và định lượng cà phê · MeDili'
DESC = ('Bảy cỡ xay từ siêu mịn đến rất thô, đo bằng micromet. Cỡ xay, lượng cà phê, nước, nhiệt độ và thời gian cho 23 cách pha '
        'trên thế giới, từ phin, espresso, pour-over đến cà phê Thổ Nhĩ Kỳ và cold brew. Kèm các tiêu chuẩn đo độ mịn: TCVN, SCA.')


def vn(x, d=1):
    """Số kiểu Việt: 1.300; 3,2."""
    x = round(x, d)
    if abs(x - round(x)) < 1e-9:
        return f'{int(round(x)):,}'.replace(',', '.')
    return f'{x:.{d}f}'.rstrip('0').replace('.', ',')


# ---------- 7 cỡ xay: tên, µm, giống vật gì, cảm giác tay ----------
LEVELS = [
    ('Siêu mịn', 50, 200, 'dưới 200 µm', 'như bột mì', 'Mịn như bụi, bóp lại thành nắm.'),
    ('Mịn', 200, 350, '200–350 µm', 'mịn hơn muối ăn', 'Sờ thấy nhám nhẹ, bột hơi vón.'),
    ('Vừa mịn', 350, 600, '350–600 µm', 'như muối ăn', 'Thấy từng hạt nhỏ, bột tơi.'),
    ('Vừa', 600, 850, '600–850 µm', 'như cát, đường cát', 'Hạt rõ, rời, chảy như cát.'),
    ('Vừa thô', 850, 1050, '850–1.050 µm', 'như muối biển', 'Hạt to, sờ thấy cạnh.'),
    ('Thô', 1050, 1300, '1.050–1.300 µm', 'như muối hột', 'Mảnh to, rời, nhìn rõ từng mảnh.'),
    ('Rất thô', 1300, 1600, 'trên 1.300 µm', 'như tiêu đập dập', 'Mảnh vỡ to, thấy rõ cạnh sắc.'),
]
BAR_MAX = 1600
LV_USE = [['cezve', 'tubruk'], ['esp', 'nam-an', 'tubruk'], ['moka', 'aero', 'siphon', 'cold-drip', 'jebena'],
          ['v60', 'kalita', 'may-loc', 'phin', 'cupping'], ['chemex', 'clever', 'phin', 'qahwa'],
          ['ep-phap', 'perco', 'nau', 'cold-brew'], ['cold-brew', 'nau']]

FAMS = [('dun', 'Đun, nấu'), ('ap', 'Áp suất'), ('giot', 'Nhỏ giọt và rót'), ('ngam', 'Ngâm'), ('lanh', 'Nước lạnh')]

# ---------- 23 cách pha ----------
# s: tên ngắn (nút chọn); n: tên đầy đủ; o: nơi bắt đầu; lo, hi: µm; l: tên cỡ; like: giống vật gì;
# d: gam cà phê mỗi phần; w: ml nước mỗi phần (y=True: gam ra ly); u: đơn vị một phần; tp, tm: nhiệt độ, thời gian;
# how: cách pha; ok: đúng cỡ khi; fine: xay mịn quá; coarse: xay thô quá; tip: mẹo.
M = [
    dict(id='cezve', fam='dun', s='Thổ Nhĩ Kỳ', n='Cà phê Thổ Nhĩ Kỳ (cezve, ibrik)', o='Thổ Nhĩ Kỳ, Hy Lạp, vùng Balkan, Trung Đông',
         lo=50, hi=200, l='Siêu mịn', like='mịn như bột mì', d=7, w=70, u='tách nhỏ',
         tp='Nước lạnh, đun lửa nhỏ, không để sôi', tm='3–4 phút, đến khi bọt dâng',
         how='Bột, nước lạnh và đường nếu thích được đun chung trong bình nhỏ cán dài. Không lọc: bột lắng ở đáy tách. Văn hóa cà phê Thổ Nhĩ Kỳ được UNESCO ghi danh năm 2013.',
         ok='Bọt mịn dâng đều trên mặt. Để tách nghỉ khoảng 1 phút, bột lắng gọn xuống đáy.',
         fine='Cách pha này cần bột mịn nhất mà cối xay được. Chỉ cần bột đều, không lẫn hạt to.',
         coarse='Ít bọt, ly nhạt, bột không lắng hết nên uống thấy sạn.',
         tip='Rót chậm để giữ lớp bọt, không khuấy sau khi rót.'),
    dict(id='jebena', fam='dun', s='Jebena', n='Jebena', o='Ethiopia, Eritrea',
         lo=200, hi=600, l='Mịn đến vừa mịn', like='như muối ăn hoặc mịn hơn', d=10, w=120, u='tách nhỏ',
         tp='Đun sôi trong bình gốm', tm='Sôi 2–3 lần, lắng vài phút',
         how='Hạt rang ngay tại chỗ, giã trong cối rồi đun với nước trong bình gốm cổ dài. Cà phê được rót ba lượt: abol, tona, baraka, lượt sau nhạt hơn lượt trước.',
         ok='Ly đậm, bột lắng gọn dưới đáy bình, rót ra ít cặn.',
         fine='Cặn lơ lửng lâu, rót ra ly đục.', coarse='Ly nhạt, phải đun lâu mới đủ đậm.',
         tip='Liều ở đây là mốc tham khảo. Mỗi nhà một gu, thường pha rất đậm.'),
    dict(id='qahwa', fam='dun', s='Qahwa', n='Qahwa Ả Rập (bình dallah)', o='Bán đảo Ả Rập',
         lo=600, hi=1050, l='Vừa đến vừa thô', like='như cát đến muối biển', d=30, w=1000, u='bình 1 lít',
         tp='Nước sôi, đun liu riu', tm='10–20 phút, bạch đậu khấu cho vào 2–3 phút cuối',
         how='Hạt rang rất sáng, đun lâu trong nồi rồi rót sang bình dallah, uống từng chén nhỏ kèm chà là. Cà phê Ả Rập được UNESCO ghi danh năm 2015.',
         ok='Nước vàng nâu, thơm bạch đậu khấu, không gắt.',
         fine='Ly đục, đắng chát vì đun lâu.', coarse='Ly loãng, mùi cà phê mờ, chỉ còn mùi gia vị.',
         tip='Cho gia vị sau cùng để giữ mùi. Để lắng vài phút rồi mới rót.'),
    dict(id='nau', fam='dun', s='Cà phê nấu', n='Cà phê nấu Bắc Âu, cowboy coffee', o='Thụy Điển, Na Uy, Phần Lan; miền Tây nước Mỹ',
         lo=1000, hi=1400, l='Thô', like='như muối hột', d=65, w=1000, u='bình 1 lít',
         tp='Đun nước gần sôi, nhấc khỏi bếp', tm='Ngâm 4 phút, chờ 2–5 phút cho bột lắng',
         how='Bột thô cho thẳng vào nồi nước nóng, không lọc. Chờ bột chìm hẳn rồi rót nhẹ tay.',
         ok='Bột chìm gọn, phần nước phía trên trong.',
         fine='Bột lâu lắng, ly đục và đắng.', coarse='Ly mỏng, nhạt.',
         tip='Rưới một ít nước lạnh lên mặt giúp bột chìm nhanh hơn.'),
    dict(id='perco', fam='dun', s='Percolator', n='Bình percolator (đun tuần hoàn)', o='Pháp, phổ biến ở Mỹ',
         lo=1000, hi=1300, l='Thô', like='như muối hột', d=55, w=1000, u='bình 1 lít',
         tp='Nước sôi tuần hoàn', tm='7–10 phút',
         how='Nước sôi trào lên ống giữa, tưới lên giỏ bột rồi chảy về đáy, lặp liên tục. Cỡ xay “Regular” trong chuẩn năm 1948 của Mỹ là dành cho bình này.',
         ok='Ly đậm vừa, không đắng khét.',
         fine='Bột lọt qua giỏ, ly đục và đắng.', coarse='Ly loãng dù đun lâu.',
         tip='Đun lửa vừa và tắt đúng giờ. Đun quá lâu là ly đắng.'),
    dict(id='esp', fam='ap', s='Espresso', n='Espresso', o='Ý',
         lo=200, hi=350, l='Mịn', like='mịn hơn muối ăn một chút', d=18, w=36, y=True, u='shot đôi',
         tp='90–94 °C', tm='25–30 giây, áp suất 9 bar',
         how='Máy ép nước nóng qua lớp bột nén chặt. Ristretto dừng sớm ở tỷ lệ 1:1–1:1,5, lungo kéo dài tới 1:3.',
         ok='18 g bột ra khoảng 36 g trong 25–30 giây, dòng chảy mảnh như đuôi chuột.',
         fine='Chảy quá 35 giây hoặc chỉ nhỏ giọt, ly đắng gắt.', coarse='Chảy dưới 22 giây, ly chua, mỏng, crema nhạt.',
         tip='Cân ly ra bằng gram. Giữ nguyên liều bột, chỉ chỉnh độ xay.'),
    dict(id='moka', fam='ap', s='Moka', n='Bình moka', o='Ý',
         lo=350, hi=600, l='Vừa mịn', like='như muối ăn', d=18, w=120, u='bình nhỏ',
         tp='Nước nóng sẵn, lửa nhỏ', tm='4–5 phút',
         how='Hơi nước ở ngăn dưới đẩy nước nóng qua giỏ bột lên ngăn trên. Đổ bột đầy giỏ, gạt phẳng, không nén.',
         ok='Cà phê chảy đều thành dòng mảnh. Tắt bếp khi bắt đầu xì bọt.',
         fine='Nước khó đi qua, van xả xì hơi, ly đắng khét.', coarse='Cà phê trào nhanh, ly nhạt và chua.',
         tip='Dùng nước nóng sẵn để bột không bị nấu lâu trên bếp.'),
    dict(id='aero', fam='ap', s='AeroPress', n='AeroPress', o='Mỹ',
         lo=350, hi=800, l='Vừa mịn đến vừa', like='như muối ăn đến cát', d=15, w=200, u='ly',
         tp='90–96 °C', tm='Khoảng 2 phút: ngâm 1 phút, ấn 30 giây',
         how='Ngâm như ép Pháp, rồi dùng tay ấn nước qua giấy lọc. Xay mịn thì ngâm ngắn, xay vừa thì ngâm lâu hơn.',
         ok='Ấn nhẹ tay, nước xuống hết trong 20–30 giây.',
         fine='Ấn rất nặng tay, ly đắng.', coarse='Nước tụt nhanh trước khi ấn, ly loãng.'),
    dict(id='phin', fam='giot', s='Phin', n='Phin', o='Việt Nam',
         lo=600, hi=1000, l='Vừa đến vừa thô', like='như cát đến muối biển', d=25, w=80, u='ly',
         tp='90–96 °C', tm='5–8 phút, tính cả 2–3 phút ủ',
         how='Nước ngấm qua lớp bột dưới nắp gài rồi nhỏ giọt xuống ly. Phin nắp gài đặt nhẹ dùng bột vừa. Phin nắp vặn ép chặt cần bột vừa thô để nước không nghẹt.',
         ok='Giọt đều, không chảy thành dòng, nhỏ hết trong 3–5 phút sau lần rót thứ hai.',
         fine='Phin nghẹt, bột lọt lỗ làm ly đục, đắng gắt.', coarse='Nước chảy thành dòng, ly nhạt và chua.',
         tip='Rót khoảng 20 ml nước đầu, ủ 2–3 phút cho bột nở rồi mới rót tiếp.'),
    dict(id='nam-an', fam='giot', s='Phin Nam Ấn', n='Phin Nam Ấn (filter kaapi)', o='Miền Nam Ấn Độ',
         lo=250, hi=500, l='Mịn đến vừa mịn', like='mịn hơn muối ăn', d=18, w=100, u='phần cốt',
         tp='93–96 °C', tm='Nhỏ giọt 10–15 phút',
         how='Hai ngăn inox chồng lên nhau như chiếc phin lớn. Bột thường trộn khoảng 20% rễ chicory rang. Cốt đậm pha với sữa nóng và đường.',
         ok='Cốt đặc, nhỏ giọt chậm và đều.',
         fine='Nghẹt, nước đọng trên bột quá lâu.', coarse='Nước rút nhanh, cốt loãng.'),
    dict(id='v60', fam='giot', s='V60', n='Pour-over V60', o='Nhật Bản',
         lo=500, hi=850, l='Vừa mịn đến vừa', like='như muối ăn đến cát', d=15, w=240, u='ly',
         tp='90–96 °C', tm='2 phút 30 giây đến 4 phút',
         how='Phễu nón, giấy lọc, rót tay thành vòng. Giấy giữ dầu và cặn nên ly sạch, rõ hương.',
         ok='Nước rút hết trong 2:30–4:00, mặt bã phẳng.',
         fine='Nước rút quá chậm, ly đắng, khô miệng.', coarse='Nước rút quá nhanh, ly chua, nhạt.',
         tip='Kiểu rót 4:6 dùng bột thô hơn, tới khoảng 950 µm.'),
    dict(id='kalita', fam='giot', s='Kalita, Melitta', n='Kalita Wave, Melitta', o='Nhật Bản, Đức',
         lo=600, hi=850, l='Vừa', like='như cát, đường cát', d=20, w=320, u='ly lớn',
         tp='92–96 °C', tm='3–4 phút',
         how='Phễu đáy phẳng hoặc đáy hẹp có ít lỗ, nước chảy chậm và đều hơn phễu nón. Giấy lọc cà phê ra đời ở Đức năm 1908.',
         ok='Mặt bã phẳng, nước rút hết trong 3–4 phút.',
         fine='Nước đọng lâu, ly đắng.', coarse='Nước rút nhanh, ly mỏng.'),
    dict(id='chemex', fam='giot', s='Chemex', n='Chemex', o='Mỹ',
         lo=850, hi=1050, l='Vừa thô', like='như muối biển', d=30, w=500, u='bình',
         tp='92–96 °C', tm='4–5 phút',
         how='Bình thủy tinh dáng đồng hồ cát. Giấy lọc dày hơn giấy thường nên cần bột thô hơn để nước qua kịp.',
         ok='Nước rút hết trong 4–5 phút.',
         fine='Giấy nghẹt, nước đọng trên bã, ly đắng.', coarse='Ly loãng, hương mỏng.',
         tip='Pha mẻ lớn thì xay thô hơn một chút.'),
    dict(id='tui-loc', fam='giot', s='Túi lọc treo', n='Túi lọc treo (drip bag)', o='Nhật Bản',
         lo=500, hi=800, l='Vừa mịn đến vừa', like='như muối ăn đến cát', d=12, w=180, u='ly',
         tp='90–96 °C', tm='2–3 phút, rót 3–4 lần',
         how='Túi giấy lọc đựng sẵn bột, móc lên miệng ly rồi rót nước nóng.',
         ok='Mỗi lần rót, nước rút xuống trong khoảng 30 giây.',
         fine='Nước dâng tràn miệng túi.', coarse='Nước chảy tuột, ly nhạt.',
         tip='Rót chậm từng ít một để nước không tràn qua mép túi.'),
    dict(id='may-loc', fam='giot', s='Máy pha lọc', n='Máy pha lọc (drip, batch brew)', o='Đức, Mỹ',
         lo=600, hi=850, l='Vừa', like='như cát, đường cát', d=55, w=1000, u='bình 1 lít',
         tp='92–96 °C', tm='4–8 phút',
         how='Máy đun nước rồi tưới đều lên giỏ bột có giấy lọc. Tỷ lệ chuẩn của SCA là 55 g mỗi lít.',
         ok='Nước không tràn giỏ, rút hết trong 4–8 phút.',
         fine='Giỏ đọng nước, có khi tràn, ly đắng.', coarse='Ly loãng, chua.'),
    dict(id='vai', fam='giot', s='Lọc vải', n='Lọc vải, vợt', o='Mỹ Latinh, Malaysia, Sài Gòn xưa',
         lo=500, hi=850, l='Vừa mịn đến vừa', like='như muối ăn đến cát', d=20, w=250, u='ly',
         tp='90–96 °C', tm='3–5 phút',
         how='Túi vải giữ bột; người pha rót nước qua túi hoặc nhúng túi vào ấm. Vải giữ lại ít dầu hơn giấy nên ly dày vị.',
         ok='Nước chảy qua vải thành dòng nhỏ, đều.',
         fine='Bột lọt qua vải, ly có cặn.', coarse='Nước tuột nhanh, ly nhạt.',
         tip='Tráng túi bằng nước sôi sau mỗi lần pha, không dùng xà phòng, phơi khô.'),
    dict(id='tubruk', fam='ngam', s='Kopi tubruk', n='Kopi tubruk', o='Indonesia',
         lo=100, hi=300, l='Siêu mịn đến mịn', like='mịn như bột', d=15, w=150, u='ly',
         tp='93–96 °C', tm='Khuấy, chờ 3–4 phút cho bột lắng',
         how='Bột rất mịn cho thẳng vào ly, rót nước sôi, thường thêm đường. Không lọc, uống phần nước phía trên.',
         ok='Bột chìm gọn xuống đáy ly.',
         fine='Bột mịn như bụi lơ lửng lâu, ly đục.', coarse='Bột nổi, ly nhạt, uống bị lợn cợn.'),
    dict(id='siphon', fam='ngam', s='Siphon', n='Siphon (bình hút chân không)', o='Châu Âu, thế kỷ 19',
         lo=400, hi=800, l='Vừa mịn đến vừa', like='như muối ăn đến cát', d=20, w=300, u='bình',
         tp='90–94 °C', tm='Ngâm 60–90 giây, tổng 2–3 phút',
         how='Hơi nóng đẩy nước lên bầu trên để ngâm bột. Tắt lửa, bầu dưới nguội đi và hút cà phê qua lưới lọc xuống.',
         ok='Cà phê rút xuống hết trong 30–60 giây, mặt bã hình vòm.',
         fine='Rút chậm, lưới bị nghẹt, ly đắng.', coarse='Ly nhạt dù ngâm đủ thời gian.'),
    dict(id='cupping', fam='ngam', s='Thử nếm SCA', n='Thử nếm chuẩn SCA (cupping)', o='Chuẩn của Hiệp hội Cà phê Đặc sản (SCA)',
         lo=600, hi=850, l='Vừa', like='như cát, đường cát', d=8.25, w=150, u='chén',
         tp='93 °C (92,2–94,4 °C)', tm='Ngâm 3–5 phút rồi phá lớp bột',
         how='Cách người chấm điểm nếm cà phê: bột ngâm thẳng trong chén, hớt bọt rồi húp bằng thìa. Bột xay hơi thô hơn pha lọc: 70–75% lọt qua rây lỗ 850 µm.',
         ok='Lớp bột nổi thành vòm. Phá vòm, bột chìm gọn.',
         fine='Chén đục, vị đắng che mất hương.', coarse='Chén nhạt, khó chấm điểm.'),
    dict(id='ep-phap', fam='ngam', s='Ép Pháp', n='Ép Pháp (French press)', o='Pháp, Ý',
         lo=1050, hi=1300, l='Thô', like='như muối hột', d=20, w=300, u='ly lớn',
         tp='90–96 °C', tm='4–5 phút',
         how='Ngâm bột trong nước nóng rồi ấn lưới kim loại xuống. Lưới để dầu đi qua nên ly đầy đặn, hơi có cặn.',
         ok='Ấn pít-tông nhẹ, đều, không phải dùng sức.',
         fine='Ấn rất nặng, bột lọt lưới, ly đục và đắng.', coarse='Ly loãng, chua.',
         tip='Ấn xong rót hết ra ly để cà phê không chiết tiếp.'),
    dict(id='clever', fam='ngam', s='Clever', n='Clever Dripper', o='Đài Loan',
         lo=600, hi=950, l='Vừa đến vừa thô', like='như cát đến muối biển', d=18, w=280, u='ly',
         tp='92–96 °C', tm='Ngâm 2–3 phút, xả khoảng 1 phút',
         how='Phễu có van ở đáy: ngâm như ép Pháp, đặt lên ly thì van mở, cà phê chảy qua giấy lọc.',
         ok='Cà phê xả hết trong khoảng 1 phút.',
         fine='Xả rất lâu, ly đắng.', coarse='Xả quá nhanh, ly nhạt.'),
    dict(id='cold-drip', fam='lanh', s='Cold drip', n='Cold drip (nhỏ giọt lạnh)', o='Nhật Bản',
         lo=450, hi=800, l='Vừa mịn đến vừa', like='như muối ăn đến cát', d=50, w=500, u='mẻ',
         tp='Nước đá lạnh', tm='4–6 giờ, khoảng 1 giọt mỗi giây',
         how='Tháp nhỏ giọt: nước đá nhỏ từng giọt lên lớp bột rồi chảy rất chậm xuống bình.',
         ok='Giọt dưới chảy đều theo nhịp giọt trên.',
         fine='Nước đọng thành vũng trên mặt bột.', coarse='Nước chảy quá nhanh, cốt loãng.',
         tip='Làm ướt đều mặt bột trước khi mở van.'),
    dict(id='cold-brew', fam='lanh', s='Cold brew', n='Cold brew (ngâm lạnh)', o='Nhật Bản, Mỹ',
         lo=1050, hi=1500, l='Thô đến rất thô', like='như muối hột, tiêu đập dập', d=100, w=800, u='mẻ',
         tp='Nước lọc nguội, ngâm trong ngăn mát', tm='18–24 giờ trong ngăn mát, hoặc 12–16 giờ ở nhiệt độ phòng',
         how='Bột ngâm trong nước lạnh rồi lọc bỏ bã, được cốt đậm. Khi uống, pha 1 phần cốt với 1 phần nước, sữa hoặc đá.',
         ok='Lọc dễ, cốt trong, không có bụi bột.',
         fine='Khó lọc, cốt đục và gắt dần.', coarse='Cốt nhạt, phải ngâm lâu hơn.',
         tip='Cốt đậy kín trong ngăn mát, dùng trong 3 ngày.'),
]
assert len(M) == 23 and len({x['id'] for x in M}) == 23
FAM_N = dict(FAMS)

# ---------- biểu tượng dụng cụ (nét, 36×36) ----------
ICONS = {
    'cezve': '<path d="M10 14h12l-1 4c2 2 2.6 5 2 8a4 4 0 0 1-4 3h-6a4 4 0 0 1-4-3c-.6-3 0-6 2-8z"/><path d="M22 15l10-4"/><path d="M13 9c0-2 2-2 2-4M18 9c0-2 2-2 2-4"/>',
    'jebena': '<path d="M16 4h4v9"/><path d="M16 4v9"/><path d="M15 13c-5 2-8 6-7 10s5 8 10 8 9-4 10-8-2-8-7-10"/><path d="M11 18 6 13"/><path d="M27 17c3 0 3 7 0 8"/>',
    'qahwa': '<path d="M14 13h8l3 16H11z"/><path d="M15 13V8h6v5"/><path d="M17 5h2v3h-2z"/><path d="M12 19c-3-1-6-5-6-11"/><path d="M25 15c3 1 3 9 0 11"/><path d="M10 29h16"/>',
    'nau': '<path d="M9 13h18v11a4 4 0 0 1-4 4H13a4 4 0 0 1-4-4z"/><path d="M9 13c0-6 18-6 18 0"/><path d="M14 34c0-2 2-3 2-5 1 2 2 3 2 5M20 34c0-2 2-3 2-5 1 2 2 3 2 5"/>',
    'perco': '<path d="M11 9h14v21H11z"/><path d="M15 4h6v5h-6z"/><path d="M25 12h3v12h-3"/><path d="M18 13v10"/><path d="M14 23h8"/><path d="M9 30h18"/>',
    'esp': '<path d="M8 8h16v5H8z"/><path d="M24 10h6"/><path d="M11 18h12v6a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5z"/><path d="M23 20h2a2.5 2.5 0 0 1 0 5h-2"/>',
    'moka': '<path d="M12 5h12l-1.5 11h-9z"/><path d="M10 17h16"/><path d="M13 18h10l2 13H11z"/><path d="M24 7l4 1"/><path d="M24 9h4v6h-3"/>',
    'aero': '<path d="M13 3h10v3H13z"/><path d="M15 6h6v8h-6z"/><path d="M11 11h14v18H11z"/><path d="M9 29h18v3H9z"/>',
    'phin': '<path d="M11 7h14v10H11z"/><path d="M8 17h20"/><path d="M12 20h12l-1.5 11h-9z"/>',
    'nam-an': '<path d="M11 5h14v12H11z"/><path d="M9 17h18"/><path d="M11 19h14v12H11z"/><path d="M15 14h.01M18 14h.01M21 14h.01"/><path d="M16 3h4"/>',
    'v60': '<path d="M7 9h22l-8 13h-6z"/><path d="M12 26h12v5H12z"/><path d="M15 22v4M21 22v4"/>',
    'kalita': '<path d="M7 9h22l-5 11H12z"/><path d="M15 20v3M18 20v3M21 20v3"/><path d="M11 24h14v7H11z"/>',
    'chemex': '<path d="M10 4h16l-6 13 6 14H10l6-14z"/><path d="M14 14h8v5h-8z"/>',
    'tui-loc': '<path d="M12 6h12v11l-6 3-6-3z"/><path d="M12 9 8 12M24 9l4 3"/><path d="M8 21h20l-2 10H10z"/>',
    'may-loc': '<path d="M8 5h20v6H8z"/><path d="M8 11h4v20H8z"/><path d="M16 15h10l-1 13h-8z"/><path d="M7 31h22"/>',
    'vai': '<ellipse cx="17" cy="8" rx="6" ry="2.5"/><path d="M23 8h9"/><path d="M11 8c0 10 2 18 6 21 4-3 6-11 6-21"/>',
    'tubruk': '<path d="M11 7h14l-2 23H13z"/><path d="M13.5 25h9"/><path d="M15 28h.01M18 28h.01M21 28h.01"/>',
    'siphon': '<path d="M13 3h10v8a5 5 0 0 1-10 0z"/><path d="M18 16v4"/><circle cx="18" cy="26" r="6"/><path d="M9 33h18"/>',
    'cupping': '<path d="M7 17h22c0 7-5 12-11 12S7 24 7 17z"/><path d="M13 12c0-2 2-2 2-4M18 12c0-2 2-2 2-4M23 12c0-2 2-2 2-4"/><path d="M12 31h12"/>',
    'ep-phap': '<path d="M11 10h14v21H11z"/><path d="M18 3v14"/><path d="M15 3h6"/><path d="M12 17h12"/><path d="M25 13h3v12h-3"/>',
    'clever': '<path d="M7 7h22l-4 12H11z"/><path d="M14 19h8v2h-8z"/><path d="M10 22h16l-2 9H12z"/>',
    'cold-drip': '<path d="M12 3h12v6H12z"/><path d="M18 9v3"/><path d="M13 12h10v6H13z"/><path d="M18 18v4"/><path d="M12 23h12l-1 8H13z"/><path d="M7 3v29"/>',
    'cold-brew': '<path d="M11 6h14v3H11z"/><path d="M10 9h16v20a2 2 0 0 1-2 2H12a2 2 0 0 1-2-2z"/><path d="M10 17h16"/><circle cx="27" cy="27" r="5"/><path d="M27 24.5V27l1.8 1.2"/>',
}
assert set(ICONS) == {x['id'] for x in M}


def gi(k, cls='gi'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#gi-{k}"/></svg>'


def sprite():
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true">'
            + ''.join(f'<symbol id="gi-{k}" viewBox="0 0 36 36">{v}</symbol>' for k, v in ICONS.items()) + '</svg>')


def dose(x):
    w = '1 lít' if x['w'] == 1000 else f"{vn(x['w'])} {'g' if x.get('y') else 'ml'}"
    a = f"{vn(x['d'], 2)} g {'→' if x.get('y') else ':'} {w}"
    return a, f"1:{vn(x['w'] / x['d'])}"


def um_rng(lo, hi):
    return f'{vn(lo)}–{vn(hi)} µm'


# ---------- thước cỡ xay (HTML, co giãn theo màn hình) ----------
def bar(model=False):
    bands = ''.join(f'<span class="gx-b b{i}" style="flex:{hi - (0 if i == 0 else lo)}"><i>{n}</i></span>'
                    for i, (n, lo, hi, *_r) in enumerate(LEVELS))
    ticks = ''.join(f'<span style="left:{v / BAR_MAX * 100:.3f}%" data-v="{v}">{vn(v)}{" µm" if v == BAR_MAX else ""}</span>' for v in (0, 200, 350, 600, 850, 1050, 1300, 1600))
    extra = ('<div class="gx-rng" id="gx-rng" aria-hidden="true"><span id="gx-rngl"></span></div>'
             '<div class="gx-cur" id="gx-cur" aria-hidden="true"></div>') if model else ''
    return (f'<div class="gx-ruler{" m" if model else ""}"><div class="gx-bar">{bands}{extra}</div>'
            f'<div class="gx-tk" aria-hidden="true">{ticks}</div></div>')


# ---------- cối xay cắt lớp (SVG, JS chỉnh khe xay, núm, bột rơi) ----------
def grinder_svg():
    beans = ''.join(f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="9" ry="6.2" class="bean"/><path d="M-6 0c3-1.6 9-1.6 12 0" class="seam"/></g>'
                    for x, y, a in ((112, 52, -20), (134, 46, 15), (157, 54, -8), (180, 47, 24), (203, 53, -28),
                                    (127, 70, 12), (150, 74, -16), (174, 70, 20), (150, 92, 4), (139, 89, -30)))
    ticks = []
    cx, cy = 272, 168
    for i in range(7):
        a = math.radians(-135 + i * 45 - 90)
        x1, y1, x2, y2 = cx + math.cos(a) * 29, cy + math.sin(a) * 29, cx + math.cos(a) * 34, cy + math.sin(a) * 34
        tx, ty = cx + math.cos(a) * 42, cy + math.sin(a) * 42 + 3.5
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="tk"/><text x="{tx:.1f}" y="{ty:.1f}" class="dn">{i + 1}</text>')
    fall = ''.join(f'<circle cx="{150 + dx}" cy="0" r="2" class="fg" style="animation-delay:{d}s"/>'
                   for dx, d in ((-6, 0), (3, .35), (-2, .7), (6, 1.05), (0, 1.4), (-4, 1.75)))
    return f'''<svg class="gx-grinder" viewBox="-36 0 356 400" role="img" aria-label="Mô hình cối xay đĩa cắt lớp: hạt rơi từ phễu xuống, bị nghiền giữa đĩa côn và đĩa ngoài, khe giữa hai đĩa quyết định cỡ bột.">
 <path d="M70 30h170l-50 80h-70z" class="ho"/>
 {beans}
 <rect x="95" y="110" width="120" height="172" rx="12" class="bd"/>
 <path d="M150 128 186 252H114z" class="cone"/>
 <path d="M150 140l-28 98M150 140l28 98M150 160l-17 80M150 160l17 80" class="teeth"/>
 <path id="gx-bl" d="M103 128h25l-14 124h-11z" class="burr"/>
 <path id="gx-br" d="M197 128h-25l14 124h11z" class="burr"/>
 <path d="M140 252h20v12h-20z" class="ax"/>
 <path d="M124 282h52l-13 20h-26z" class="ch"/>
 <g id="gx-fall">{fall}</g>
 <path d="M112 334h86l-9 56h-68z" class="cup"/>
 <g id="gx-pile"></g>
 <path d="M114 337h82" class="rim"/>
 <circle cx="{cx}" cy="{cy}" r="25" class="dial"/>
 {''.join(ticks)}
 <g id="gx-dial"><path d="M{cx} {cy}V{cy - 20}" class="ptr"/><circle cx="{cx}" cy="{cy}" r="6.5" class="knob"/></g>
 <text x="{cx}" y="{cy + 50}" class="lb" text-anchor="middle">Núm chỉnh</text>
 <circle id="gx-zoom" cx="114" cy="252" r="9" class="zm"/>
 <path d="M104 252H70" class="ld"/>
 <text x="64" y="249" class="lb" text-anchor="end">Khe xay</text>
 <text x="64" y="265" class="lv" text-anchor="end" id="gx-gapt"></text>
 <path d="M68 42h12" class="ld"/><text x="64" y="46" class="lb" text-anchor="end">Phễu hạt</text>
 <path d="M70 170h36" class="ld"/><text x="64" y="174" class="lb" text-anchor="end">Đĩa ngoài</text>
 <path d="M179 236 228 252" class="ld"/><text x="232" y="256" class="lb">Đĩa côn</text>
 <path d="M196 362h28" class="ld"/><text x="228" y="366" class="lb">Bột xay</text>
</svg>'''


def loupe_svg():
    return '''<svg class="gx-loupe" viewBox="-180 -180 360 360" role="img" aria-label="Kính soi bột cà phê phóng to" id="gx-lps">
 <defs><clipPath id="gx-lpc"><circle r="160"/></clipPath></defs>
 <circle r="160" class="lpb"/>
 <g clip-path="url(#gx-lpc)"><g id="gx-lp"></g>
  <path d="M-170 96C-90 70-20 118 60 92S150 40 190 58" class="hair"/></g>
 <circle r="160" class="lpr"/>
 <g transform="translate(-35 128)"><rect x="-14" y="-15" width="98" height="28" rx="14" class="pill"/><path d="M0 0h70M0-5v10M70-5v10" class="sc"/><text x="35" y="-2" class="sct">1 mm</text></g>
 <g transform="translate(74 86)"><rect x="-6" y="-13" width="104" height="20" rx="10" class="pill"/><text x="46" y="1" class="sct">Sợi tóc ≈ 70 µm</text></g>
</svg>'''


# ---------- tiêu chuẩn: chồng rây TCVN ----------
def sieve_svg():
    def layer(y, h, cls, mesh=0, lab=''):
        out = (f'<path d="M30 {y}v{h}a80 13 0 0 0 160 0v-{h}" class="{cls}"/>'
               f'<ellipse cx="110" cy="{y}" rx="80" ry="13" class="{cls} top"/>')
        if mesh:
            lines = ''.join(f'<path d="M{x} {y - 13}v26"/>' for x in range(38, 186, mesh)) + \
                    ''.join(f'<path d="M30 {yy}h160"/>' for yy in range(y - 12, y + 13, max(3, mesh // 2)))
            out += f'<g clip-path="url(#gx-el{y})" class="mesh">{lines}</g><clipPath id="gx-el{y}"><ellipse cx="110" cy="{y}" rx="78" ry="11.5"/></clipPath>'
        return out
    return f'''<svg class="gx-std-svg" viewBox="0 0 330 258" role="img" aria-label="Chồng rây đo độ mịn theo TCVN 10821:2015: nắp, rây lỗ 0,56 mm, rây lỗ 0,25 mm, đáy hứng.">
 {layer(186, 30, 'pan')}
 {layer(140, 30, 'sv', 6)}
 {layer(94, 30, 'sv', 12)}
 {layer(52, 18, 'lid')}
 <path d="M18 70c-14 30-14 80 0 110" class="arr"/><path d="M13 172l5 9 6-8" class="arr"/>
 <text x="110" y="250" class="t c b">Lắc tròn 2 phút</text>
 <text x="202" y="56" class="t b">Nắp</text>
 <text x="202" y="98" class="t b">Rây lỗ 0,56 mm</text><text x="202" y="113" class="t">lọt qua: ≥ 30%</text>
 <text x="202" y="144" class="t b">Rây lỗ 0,25 mm</text><text x="202" y="159" class="t">nằm lại: ≤ 15%</text>
 <text x="202" y="200" class="t b">Đáy hứng</text>
</svg>'''


# ---------- phân bố cỡ hạt (đo nhiễu xạ laser) ----------
def _lx(u, x0=36, x1=342):
    return x0 + (x1 - x0) * (math.log10(u) - 1) / (math.log10(2400) - 1)


def _dist(peaks, y0=170, ytop=30):
    us = [10 * (2400 / 10) ** (i / 110) for i in range(111)]
    f = lambda u: sum(a * math.exp(-(math.log(u / c) ** 2) / (2 * s * s)) for a, c, s in peaks)
    vs = [f(u) for u in us]
    mx = max(vs)
    pts = [(_lx(u), y0 - (y0 - ytop) * v / mx) for u, v in zip(us, vs)]
    path = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    area = path + f' L{pts[-1][0]:.1f} {y0} L{pts[0][0]:.1f} {y0}Z'
    # phân vị theo khối lượng (tích phân trên thang log)
    cum, tot, out = [], 0, {}
    for v in vs:
        tot += v
        cum.append(tot)
    for q in (10, 50, 90):
        i = next(i for i, c in enumerate(cum) if c >= tot * q / 100)
        out[q] = us[i]
    return path, area, out, (lambda u: y0 - (y0 - ytop) * f(u) / mx)


def laser_svg():
    path, area, d, fy = _dist([(0.16, 45, 0.5), (1.0, 720, 0.33)])
    marks = ''
    for q, lab, dx, anc in ((10, 'D10', 0, 'middle'), (50, 'D50', -3, 'end'), (90, 'D90', 3, 'start')):
        x = _lx(d[q])
        marks += f'<path d="M{x:.1f} 170V24" class="dq"/><text x="{x + dx:.1f}" y="18" class="t b" text-anchor="{anc}">{lab}</text>'
    ticks = ''.join(f'<path d="M{_lx(u):.1f} 170v5" class="ax"/><text x="{_lx(u):.1f}" y="188" class="t c">{lab}</text>'
                    for u, lab in ((10, '10'), (100, '100'), (1000, '1.000')))
    return f'''<svg class="gx-std-svg" viewBox="0 0 360 214" role="img" aria-label="Đường phân bố cỡ hạt của một mẻ bột xay vừa, có đỉnh nhỏ bụi mịn và đỉnh chính, đánh dấu D10, D50, D90.">
 <path d="{area}" class="ar"/><path d="{path}" class="ln"/>
 {marks}
 <path d="M36 170H342" class="ax"/>{ticks}
 <text x="{_lx(30):.1f}" y="{fy(45) - 14:.1f}" class="t c">Bụi mịn</text>
 <path d="M{_lx(330):.1f} 92 {_lx(560):.1f} 104" class="ax"/><text x="{_lx(330) - 4:.1f}" y="95" class="t" text-anchor="end">Hạt chính</text>
 <text x="189" y="207" class="t c">Cỡ hạt, µm (thang log)</text>
</svg>'''


def burr_svg():
    p1, a1, _d, _f = _dist([(1.0, 700, 0.22), (0.07, 50, 0.5)], 160, 26)
    p2, a2, _d2, _f2 = _dist([(0.36, 520, 0.85), (0.16, 60, 0.6), (0.1, 1500, 0.3)], 160, 26)
    # đường lưỡi dao thấp hơn: cùng khối lượng nhưng trải rộng
    def squash(p, k):
        import re as _re
        return _re.sub(r'(\d+\.\d) (\d+\.\d)', lambda m: f'{m.group(1)} {160 - (160 - float(m.group(2))) * k:.1f}', p)
    p2, a2 = squash(p2, .5), squash(a2, .5)
    ticks = ''.join(f'<path d="M{_lx(u):.1f} 160v5" class="ax"/><text x="{_lx(u):.1f}" y="178" class="t c">{lab}</text>'
                    for u, lab in ((10, '10'), (100, '100'), (1000, '1.000')))
    return f'''<svg class="gx-std-svg" viewBox="0 0 360 200" role="img" aria-label="So sánh phân bố cỡ hạt: cối đĩa cho đường hẹp và cao, cối lưỡi dao cho đường thấp, trải rộng từ bụi mịn đến mảnh to.">
 <path d="{a1}" class="ar"/><path d="{p1}" class="ln"/>
 <path d="{p2}" class="ln2"/>
 <path d="M36 160H342" class="ax"/>{ticks}
 <text x="{_lx(700):.1f}" y="20" class="t c b">Cối đĩa</text>
 <text x="{_lx(160):.1f}" y="118" class="t c b2">Lưỡi dao</text>
 <text x="189" y="196" class="t c">Cỡ hạt, µm (thang log)</text>
</svg>'''


# ---------- trang ----------
def page():
    sp = sprite()
    # nút chọn cách pha theo nhóm
    fams = ''
    for k, nm in FAMS:
        chips = ''.join(f'<button type="button" data-m="{x["id"]}" aria-pressed="false">{gi(x["id"])}<span>{x["s"]}</span></button>'
                        for x in M if x['fam'] == k)
        fams += f'<div class="gx-fam"><p class="k">{nm}</p><div class="gx-chips">{chips}</div></div>'
    # dữ liệu chi tiết từng cách pha (đọc bằng JS, dịch như chữ thường)
    tpl = ''
    for x in M:
        fl = ''.join(f'<p data-f="{f}">{x[f]}</p>' for f in ('s', 'n', 'o', 'l', 'like', 'u', 'tp', 'tm', 'how', 'ok', 'fine', 'coarse', 'tip') if x.get(f))
        ya = ' data-y="1"' if x.get('y') else ''
        tpl += (f'<template data-m="{x["id"]}" data-lo="{x["lo"]}" data-hi="{x["hi"]}" data-d="{x["d"]}" data-w="{x["w"]}"{ya}>{fl}</template>')
    # bảng 23 cách pha
    rows = ''
    for k, nm in FAMS:
        rows += f'<tr class="fam"><th colspan="7" scope="colgroup">{nm}</th></tr>'
        for x in M:
            if x['fam'] != k:
                continue
            a, r = dose(x)
            rows += (f'<tr data-m="{x["id"]}" tabindex="0"><th scope="row"><span class="nm">{gi(x["id"])}<span><b>{x["n"]}</b><small>{x["o"]}</small></span></span></th>'
                     f'<td><b>{x["l"]}</b><small>{x["like"]}</small></td><td class="n">{um_rng(x["lo"], x["hi"])}</td>'
                     f'<td class="n">{a}<small>{r}</small></td><td>{x["tp"]}</td><td>{x["tm"]}</td>'
                     f'<td><button class="btn small" type="button" data-m="{x["id"]}" data-go="1">Soi</button></td></tr>')
    # bảy cỡ xay
    lv = ''
    for i, (n, lo, hi, rng, like, feel) in enumerate(LEVELS):
        byid = {x['id']: x for x in M}
        uses = ''.join(f'<button type="button" data-m="{k}" data-go="1">{byid[k]["s"]}</button>' for k in LV_USE[i])
        mid = (lo + hi) / 2 if i < 6 else 1420
        lv += (f'<div class="gx-lv l{i}"><svg class="gx-sw" viewBox="-60 -60 120 120" data-u="{mid:.0f}" role="img" aria-label="Bột {n.lower()} phóng to, vạch 1 mm"></svg>'
               f'<p class="gx-lvn"><span>{i + 1}</span>{n}</p><p class="gx-lvr">{rng}</p><p class="gx-lvl">{like}</p><p class="gx-lvf">{feel}</p>'
               f'<div class="gx-lvm">{uses}</div></div>')

    body = sp + '<div class="gx-top">' + head(
        'Rang & pha', 'Mỗi cách pha, <em>một cỡ xay.</em>',
        'Cùng một mẻ hạt, xay mịn như bột mì là cà phê Thổ Nhĩ Kỳ, xay thô như muối hột là ép Pháp. Trang này gom 23 cách pha trên thế giới: '
        'cỡ xay tính bằng micromet, lượng cà phê, nước, nhiệt độ, thời gian, cách nhận biết xay đúng hay sai, và các tiêu chuẩn đang dùng để đo độ mịn.',
        '<a class="btn main" href="#may">Chọn cách pha</a><a class="btn" href="#bang">Bảng 23 cách pha</a><a class="btn" href="#tieu-chuan">Tiêu chuẩn đo độ mịn</a>') + \
        '<img class="gx-hero" src="assets/hd-grinder.webp" alt="Cối xay cà phê bằng đồng, bột cà phê rơi xuống" width="720" height="720" loading="eager" decoding="async"></div>'
    body += f'''
<section class="facts gx-facts" aria-label="Trang này qua các con số">
 <div><b>7</b><span>cỡ xay, từ siêu mịn đến rất thô</span></div>
 <div><b>23</b><span>cách pha trên thế giới</span></div>
 <div><b>1 mm</b><span>bằng 1.000 µm (micromet)</span></div>
 <div><b>≈ 70 µm</b><span>độ dày một sợi tóc người</span></div>
</section>

<section class="p-sec" id="may" aria-labelledby="may-h">
 <p class="eye">01 · Cỗ máy cỡ xay</p>
 <h2 class="p-h2" id="may-h">Chọn cách pha, <em>soi cỡ bột và tính liều.</em></h2>
 <p class="lead">Bấm một cách pha để xem cỡ xay nên dùng, lượng cà phê và nước. Kéo thanh cỡ xay để thấy bột đổi trong kính soi và ly sẽ ra sao khi xay lệch.</p>
 <div class="box gx-pick" role="group" aria-label="Chọn cách pha">{fams}</div>
 <div class="gx-out">
  <div class="box gx-stage">
   <div class="gx-figs">
    <figure>{grinder_svg()}<figcaption>Cối đĩa cắt lớp. Vặn núm là đổi khe giữa hai đĩa.</figcaption></figure>
    <figure>{loupe_svg()}<figcaption>Kính soi, cùng một tỷ lệ cho mọi cỡ xay.</figcaption></figure>
   </div>
   <div class="gx-sl">
    <label for="gx-u">Cỡ xay đang soi <output id="gx-uo"></output></label>
    <input id="gx-u" type="range" min="50" max="1600" step="10">
    <p class="gx-vs" id="gx-v" aria-live="polite"></p>
   </div>
   {bar(True)}
   <p class="gx-fit"><span class="k">Cỡ này hợp với</span> <span id="gx-fl"></span></p>
  </div>
  <div class="gx-card" aria-live="polite">
   <div class="gx-hd"><svg class="gi big" aria-hidden="true"><use id="gx-ic" href="#gi-phin"/></svg><div><h3 id="gx-nm"></h3><p id="gx-or"></p></div></div>
   <div class="gx-grind"><span class="k">Cỡ xay</span><b id="gx-lv"></b><span class="gx-um" id="gx-um"></span><span id="gx-like"></span></div>
   <div class="gx-dose">
    <b>Pha</b>
    <span class="rx-st"><button type="button" id="gx-minus" aria-label="Bớt một phần">−</button><input id="gx-n" type="text" inputmode="numeric" value="1" aria-label="Số phần"><button type="button" id="gx-plus" aria-label="Thêm một phần">+</button></span>
    <span id="gx-un"></span>
   </div>
   <div class="gx-par">
    <div><span>Cà phê</span><b id="gx-d"></b></div>
    <div><span id="gx-wl">Nước</span><b id="gx-w"></b></div>
    <div><span>Tỷ lệ</span><b id="gx-r"></b></div>
    <div class="w2"><span>Nhiệt độ</span><b id="gx-tp"></b></div>
    <div class="w2"><span>Thời gian</span><b id="gx-tm"></b></div>
   </div>
   <dl class="gx-dl">
    <div><dt>Cách pha</dt><dd id="gx-how"></dd></div>
    <div class="st" data-k="ok"><dt>Xay đúng khi</dt><dd id="gx-ok"></dd></div>
    <div class="st" data-k="fine"><dt>Xay mịn quá</dt><dd id="gx-fi"></dd></div>
    <div class="st" data-k="coarse"><dt>Xay thô quá</dt><dd id="gx-co"></dd></div>
    <div id="gx-tipr"><dt>Mẹo</dt><dd id="gx-tip"></dd></div>
   </dl>
  </div>
 </div>
 <div hidden>{tpl}</div>
</section>

<section class="p-sec" id="bay-co" aria-labelledby="bay-co-h">
 <p class="eye">02 · Thang cỡ xay</p>
 <h2 class="p-h2" id="bay-co-h">Bảy cỡ xay, <em>nhìn tận mắt.</em></h2>
 <p class="lead">Mỗi hình phóng to cùng một tỷ lệ, vạch dưới là 1 mm. Tên gọi chỉ là cách nói. Con số micromet mới là thứ để so giữa hai cối, hai quán.</p>
 {bar()}
 <div class="gx-lvs">{lv}</div>
 <p class="mnote">Ngưỡng giữa các cỡ là mốc tổng hợp từ nhiều bảng của nghề pha. Mỗi tài liệu chia hơi khác nhau, nên một cách pha có thể nằm vắt qua hai cỡ.</p>
</section>

<section class="p-sec" id="bang" aria-labelledby="bang-h">
 <p class="eye">03 · Cách pha trên thế giới</p>
 <h2 class="p-h2" id="bang-h">23 cách pha, <em>một bảng.</em></h2>
 <p class="lead">Liều là mốc khởi đầu cho một phần pha. Bấm một hàng để soi cỡ bột và tính liều cho nhiều phần.</p>
 <div class="tw gx-tw"><table class="gx-t">
  <thead><tr><th scope="col">Cách pha · Nơi bắt đầu</th><th scope="col">Cỡ xay</th><th scope="col">Micromet</th><th scope="col">Cà phê : nước · Tỷ lệ</th><th scope="col">Nhiệt độ nước</th><th scope="col">Thời gian</th><th scope="col"><span class="sr">Soi</span></th></tr></thead>
  <tbody>{rows}</tbody>
 </table></div>
</section>

<section class="p-sec" id="tieu-chuan" aria-labelledby="tc-h">
 <p class="eye">04 · Tiêu chuẩn</p>
 <h2 class="p-h2" id="tc-h">Độ mịn được <em>đo thế nào?</em></h2>
 <p class="lead">Chưa có một tiêu chuẩn quốc tế chung quy định cỡ xay cho từng cách pha. Mỗi tiêu chuẩn dưới đây đo một việc: bột bán ra, buổi thử nếm, tách espresso, hay phân bố cỡ hạt trong phòng thí nghiệm.</p>
 <div class="gx-std">
  <div class="box"><p class="k">Việt Nam</p><h3>TCVN 5251:2015 · Cà phê bột</h3>
   {sieve_svg()}
   <p>Độ mịn đo theo TCVN 10821:2015: rây lỗ 0,56 mm đặt trên, rây lỗ 0,25 mm đặt dưới. Cân 100 g bột, lắc tròn 2 phút, vỗ nhẹ thành rây rồi cân từng phần.</p>
   <ul class="gx-spec">
    <li><span>Phần lọt qua rây 0,56 mm</span><b>không nhỏ hơn 30%</b></li>
    <li><span>Phần còn lại trên rây 0,25 mm</span><b>không lớn hơn 15%</b></li>
    <li><span>Độ ẩm</span><b>không lớn hơn 5%</b></li>
    <li><span>Hàm lượng caffeine</span><b>không nhỏ hơn 1%</b></li>
    <li><span>Chất tan trong nước</span><b>không nhỏ hơn 25%</b></li>
   </ul>
   <p class="mnote">Đây là mức chung cho cà phê bột bán ra, không chia theo cách pha.</p></div>

  <div class="box"><p class="k">Hiệp hội Cà phê Đặc sản</p><h3>SCA · Thử nếm và Chuẩn vàng</h3>
   <p>Bột cho buổi thử nếm xay hơi thô hơn bột pha lọc giấy: 70–75% lọt qua rây cỡ 20, lỗ 850 µm.</p>
   <div class="gx-pct" role="img" aria-label="70 đến 75 phần trăm bột lọt qua rây 850 micromet"><span class="a" style="flex:72.5">70–75% lọt qua</span><span class="b" style="flex:27.5">nằm lại</span></div>
   <ul class="gx-spec">
    <li><span>Mỗi chén thử nếm</span><b>8,25 g bột, 150 ml nước</b></li>
    <li><span>Nước thử nếm</span><b>93 °C (92,2–94,4 °C)</b></li>
    <li><span>Chuẩn vàng cho ly pha lọc</span><b>55 g bột mỗi lít</b></li>
    <li><span>Độ đậm TDS</span><b>1,15–1,35%</b></li>
    <li><span>Tỷ lệ chiết xuất</span><b>18–22%</b></li>
   </ul></div>

  <div class="box"><p class="k">Mỹ, 1948</p><h3>Ba cỡ Regular, Drip, Fine</h3>
   <p>Bộ Thương mại Mỹ chuẩn hóa ba cỡ xay bằng hai rây: lỗ 1,18 mm và lỗ khoảng 0,6 mm.</p>
   <div class="gx-48">
    <div class="r"><p><b>Regular</b> cho bình percolator</p><div class="s"><span class="c1" style="flex:33">33%</span><span class="c2" style="flex:55">55%</span><span class="c3" style="flex:12">12%</span></div></div>
    <div class="r"><p><b>Drip</b> cho bình nhỏ giọt</p><div class="s"><span class="c1" style="flex:7"></span><span class="c2" style="flex:73">73%</span><span class="c3" style="flex:20">20%</span></div></div>
    <div class="r"><p><b>Fine</b> cho bình hút chân không</p><div class="s"><span class="c2" style="flex:70">70%</span><span class="c3" style="flex:30">30%</span></div></div>
    <ul class="gx-lg"><li><i class="c1"></i>Nằm trên rây 1,18 mm</li><li><i class="c2"></i>Nằm trên rây 0,6 mm</li><li><i class="c3"></i>Lọt rây 0,6 mm</li></ul>
   </div>
   <p class="mnote">Cỡ Drip có 7% nằm trên rây 1,18 mm. Cỡ “Fine” năm ấy to trung bình khoảng 720 µm, nay chỉ là cỡ vừa. Chữ mịn hay thô trên bao bì mỗi thời, mỗi nơi một khác.</p></div>

  <div class="box"><p class="k">Viện Espresso Quốc gia Ý (INEI)</p><h3>Espresso Ý được chứng nhận</h3>
   <p>Quy định cho một tách espresso đơn:</p>
   <ul class="gx-spec">
    <li><span>Bột cà phê</span><b>7 ± 0,5 g</b></li>
    <li><span>Nước ở đầu pha</span><b>88 ± 2 °C</b></li>
    <li><span>Áp suất</span><b>9 ± 1 bar</b></li>
    <li><span>Thời gian chiết</span><b>25 ± 5 giây</b></li>
    <li><span>Ra tách, tính cả crema</span><b>25 ± 2,5 ml</b></li>
    <li><span>Nhiệt độ trong tách</span><b>67 ± 3 °C</b></li>
   </ul>
   <p class="mnote">Quán ngày nay thường pha shot đôi: 18 g bột ra khoảng 36 g.</p></div>

  <div class="box"><p class="k">Phòng thí nghiệm</p><h3>Cỡ xay là một phân bố</h3>
   {laser_svg()}
   <p>Một mẻ bột luôn có hạt to, hạt nhỏ. Máy nhiễu xạ laser đo hàng nghìn hạt và vẽ thành đường phân bố. D50 là cỡ mà một nửa khối lượng bột nhỏ hơn nó. Đỉnh nhỏ bên trái là bụi mịn, dưới khoảng 100 µm.</p></div>

  <div class="box"><p class="k">Tại quán, tại nhà</p><h3>Số nấc trên cối không phải chuẩn</h3>
   <p>Nấc 15 của cối này khác nấc 15 của cối khác, và đĩa xay mòn dần theo thời gian. Muốn khớp cỡ xay giữa hai cối, dùng bộ rây hai lớp hoặc so bột với vật quen trong bếp. Sau cùng, chốt bằng thời gian chảy và vị trong ly.</p>
   <ul class="gx-spec">
    <li><span>Rây hai lớp tại nhà</span><b>giữ phần nằm giữa hai lưới</b></li>
    <li><span>So bằng mắt</span><b>bột mì, muối ăn, cát, muối hột</b></li>
    <li><span>Chốt bằng</span><b>thời gian chảy và vị</b></li>
   </ul></div>
 </div>
</section>

<section class="p-sec" aria-labelledby="coi-h">
 <p class="eye">05 · Cối xay</p>
 <h2 class="p-h2" id="coi-h">Cối đĩa hay <em>lưỡi dao?</em></h2>
 <div class="split gx-split">
  <div class="box">{burr_svg()}</div>
  <div class="gx-two">
   <div class="box"><h3>Cối đĩa</h3><p>Hạt bị nghiền giữa hai đĩa và chỉ lọt ra khi nhỏ hơn khe. Bột đều, chỉnh được từng nấc. Có hai kiểu: đĩa côn như mô hình phía trên, và hai đĩa phẳng úp vào nhau.</p></div>
   <div class="box"><h3>Lưỡi dao</h3><p>Lưỡi quay chặt hạt ngẫu nhiên, vừa có bụi mịn vừa có mảnh to trong cùng một mẻ. Xay càng lâu bột càng mịn và nóng lên. Ly dễ vừa chua vừa đắng.</p></div>
   <div class="box"><h3>Xay ngay trước khi pha</h3><p>Bột có diện tích tiếp xúc với không khí lớn hơn hạt nguyên rất nhiều nên mất hương nhanh hơn. Chỉ xay đủ dùng cho lần pha.</p></div>
   <div class="box"><h3>Cân bằng gram</h3><p>Cùng một muỗng, bột mịn nặng hơn bột thô, cà phê rang đậm nhẹ hơn rang sáng. Cân giúp mỗi lần pha giống nhau.</p></div>
  </div>
 </div>
</section>

<section class="p-sec" aria-labelledby="chinh-h">
 <p class="eye">06 · Chỉnh theo vị</p>
 <h2 class="p-h2" id="chinh-h">Nếm rồi <em>chỉnh một nấc.</em></h2>
 <div class="tw gx-tw"><table class="gx-t gx-fix">
  <thead><tr><th scope="col">Ly của bạn</th><th scope="col">Thường do</th><th scope="col">Chỉnh</th></tr></thead>
  <tbody>
   <tr><td><b>Chua gắt, nhạt, hậu ngắn</b></td><td>Chiết thiếu: bột quá thô, nước đi qua quá nhanh.</td><td>Xay mịn hơn một nấc.</td></tr>
   <tr><td><b>Đắng, khô miệng, gắt</b></td><td>Chiết quá: bột quá mịn, nước đọng lâu.</td><td>Xay thô hơn một nấc.</td></tr>
   <tr><td><b>Vừa chua vừa đắng</b></td><td>Bột không đều: có cả bụi mịn lẫn mảnh to.</td><td>Kiểm tra đĩa xay, hoặc đổi sang cối đĩa.</td></tr>
   <tr><td><b>Ly đục, nhiều cặn</b></td><td>Bụi mịn lọt qua lưới, giấy hoặc lỗ phin.</td><td>Xay thô hơn, rây bớt bụi mịn.</td></tr>
   <tr><td><b>Espresso chảy lệch một bên</b></td><td>Bột dàn không đều, nén lệch.</td><td>Dàn bột, nén phẳng trước khi chỉnh cỡ xay.</td></tr>
   <tr><td><b>Phin nghẹt, không nhỏ giọt</b></td><td>Bột quá mịn hoặc nắp gài ép quá chặt.</td><td>Xay thô hơn, đặt nắp gài nhẹ tay.</td></tr>
  </tbody></table></div>
 <p class="mnote">Mỗi lần chỉ chỉnh một nấc, giữ nguyên liều bột, lượng nước và nhiệt độ. Xem thêm chất nào vào ly khi đổi cỡ xay ở <a class="lnk" href="chiet-xuat.html">Cỗ máy Chiết xuất</a>.</p>
</section>

<section class="p-sec" aria-labelledby="mua-h">
 <p class="eye">07 · Khi mua cà phê MeDili</p>
 <h2 class="p-h2" id="mua-h">Chọn cách xay <em>khi đặt hàng.</em></h2>
 <div class="g4 gx-buy">
  <div class="box"><h3>Nguyên hạt</h3><p>Giữ hương lâu nhất. Hợp với nhà có cối, và với các cách pha cần cỡ riêng: ép Pháp, cold brew, cà phê Thổ Nhĩ Kỳ.</p></div>
  <div class="box"><h3>Xay cho phin</h3><p>Cho phin nhôm, phin inox, pha đen hay pha sữa.</p></div>
  <div class="box"><h3>Xay cho máy espresso</h3><p>Cho máy espresso có tay cầm. Mỗi máy một khác, nên nếm và chỉnh theo thời gian chảy.</p></div>
  <div class="box"><h3>Xay pha thủ công</h3><p>Cho pour-over, máy pha lọc, túi lọc và AeroPress.</p></div>
 </div>
 <div class="cta"><a class="btn main" href="cua-hang.html">Chọn cà phê ở Cửa hàng</a><a class="btn" href="huong-dan-pha.html">Hướng dẫn pha</a><a class="btn" href="cong-thuc-pha.html">Cỗ máy Công thức pha</a></div>
</section>

<section class="p-sec gx-end">
 <div class="lnks"><a class="lnk" href="quay-pha.html">Quầy pha: công thức từng món</a><a class="lnk" href="chiet-xuat.html">Cỗ máy Chiết xuất</a><a class="lnk" href="cold-brew.html">Cỗ máy Cold Brew</a><a class="lnk" href="rang.html">Phòng rang</a><a class="lnk" href="journal.html">Tất cả kiến thức cà phê</a></div>
 <p class="note">Nguồn tổng hợp.</p>
</section>
'''
    return doc(FILE, TITLE, DESC, body, css=CSS, js=JS)


CSS = r'''
/* Cỡ xay và định lượng */
.gx-top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,300px);gap:10px 28px;align-items:center}
.gx-hero{width:100%;max-width:300px;height:auto;justify-self:center}
@media (max-width:820px){.gx-top{grid-template-columns:minmax(0,1fr)}.gx-hero{max-width:200px;order:-1;margin-bottom:-10px}}
.gx-facts b{font-variant-numeric:normal}
.gi{width:26px;height:26px;flex:none;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.gi.big{width:46px;height:46px;color:var(--accent)}
.mnote{font-size:.86rem;color:var(--muted);margin:6px 0 0;line-height:1.5;max-width:80ch}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.p-sec>*{min-width:0}

/* chọn cách pha */
.gx-pick{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:14px 20px}
.gx-fam .k{margin-bottom:6px}
.gx-chips{display:flex;flex-wrap:wrap;gap:6px}
.gx-chips button,.gx-fit button,.gx-lvm button{display:inline-flex;align-items:center;gap:6px;font:600 .86rem/1.2 var(--body);border:1px solid var(--rule);background:var(--bg);color:var(--ink);border-radius:999px;padding:6px 12px 6px 8px;cursor:pointer}
.gx-chips button:hover,.gx-fit button:hover,.gx-lvm button:hover{border-color:var(--accent)}
.gx-chips button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.gx-chips .gi{width:22px;height:22px}

/* sân khấu + thẻ kết quả */
.gx-out{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:16px;align-items:start}
.gx-stage{display:grid;gap:12px;background:var(--tint);border-color:transparent}
.gx-figs{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:8px;align-items:center}
.gx-figs figure{margin:0;display:grid;gap:4px;justify-items:center}
.gx-figs figcaption{font-size:.8rem;color:var(--muted);text-align:center;max-width:36ch}
.gx-grinder{width:100%;max-width:330px;height:auto;display:block}
.gx-loupe{width:100%;max-width:360px;height:auto;display:block}
.gx-grinder .ho{fill:var(--panel);stroke:var(--ink);stroke-width:2;stroke-linejoin:round}
.gx-grinder .bean{fill:#6B4226}.gx-grinder .seam{fill:none;stroke:#D9B77E;stroke-width:1.2;stroke-linecap:round}
.gx-grinder .bd{fill:var(--panel);stroke:var(--ink);stroke-width:2}
.gx-grinder .cone{fill:#B8894A;stroke:var(--ink);stroke-width:1.6;stroke-linejoin:round}
.gx-grinder .teeth{fill:none;stroke:#8D5A32;stroke-width:1.2;stroke-linecap:round}
.gx-grinder .burr{fill:#8D5A32;stroke:var(--ink);stroke-width:1.6;stroke-linejoin:round}
.gx-grinder .ax,.gx-grinder .ch{fill:#8D5A32;stroke:var(--ink);stroke-width:1.4;stroke-linejoin:round}
.gx-grinder .ax2{stroke:var(--ink);stroke-width:5;stroke-linecap:round}
.gx-grinder .cup{fill:var(--panel);stroke:var(--ink);stroke-width:2;stroke-linejoin:round}
.gx-grinder .rim{stroke:var(--ink);stroke-width:2;stroke-linecap:round}
.gx-grinder .fg{fill:#6B4226;animation:gxfall 2.1s linear infinite;opacity:0}
@keyframes gxfall{0%{transform:translateY(304px);opacity:0}12%{opacity:1}100%{transform:translateY(372px);opacity:0}}
.gx-grinder .pl{fill:#6B4226}.gx-grinder .pl2{fill:#8D5A32}
.gx-grinder .dial{fill:var(--panel);stroke:var(--ink);stroke-width:2}
.gx-grinder .tk{stroke:var(--ink);stroke-width:1.6;stroke-linecap:round}
.gx-grinder .dn{font:600 10px var(--mono);fill:var(--muted);text-anchor:middle}
.gx-grinder #gx-dial{transition:transform .35s;transform-origin:272px 168px}
.gx-grinder .ptr{stroke:var(--accent);stroke-width:4;stroke-linecap:round}
.gx-grinder .knob{fill:var(--accent)}
.gx-grinder .zm{fill:none;stroke:var(--accent);stroke-width:2;transition:cx .35s}
.gx-grinder .ld{fill:none;stroke:var(--muted);stroke-width:1;stroke-dasharray:3 3}
.gx-grinder .lb{font:600 11.5px var(--body);fill:var(--muted)}
.gx-grinder .lv{font:700 12.5px var(--mono);fill:var(--accent)}
@media (prefers-reduced-motion:reduce){.gx-grinder .fg{animation:none;opacity:0}.gx-grinder #gx-dial,.gx-grinder .zm{transition:none}}
.gx-loupe .lpb{fill:#F6ECDA}
.gx-loupe .lpr{fill:none;stroke:#B8894A;stroke-width:10}
.gx-loupe .g0{fill:#6B4226}.gx-loupe .g1{fill:#7A4D2A}.gx-loupe .g2{fill:#5A3520}.gx-loupe .g3{fill:#8D5A32}.gx-loupe .g4{fill:#A97B4E}
.gx-loupe .hair{fill:none;stroke:#3A2417;stroke-width:4.9;stroke-linecap:round;opacity:.85}
.gx-loupe .pill{fill:#FDFAF2;opacity:.94}
.gx-loupe .sc{stroke:#4A2C1A;stroke-width:2.2;fill:none}
.gx-loupe .sct{font:700 12px var(--body);fill:#4A2C1A;text-anchor:middle}
.gx-loupe #gx-lp{transition:opacity .2s}
.gx-sl label{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 10px;font:600 .92rem var(--body)}
.gx-sl output{font:700 1rem var(--mono);color:var(--accent)}
.gx-sl input{width:100%;accent-color:var(--accent);margin:8px 0 0;display:block}
.gx-fit{margin:0;display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:.9rem}
.gx-fit .k{margin-right:4px}
.gx-fit button{padding:4px 10px;font-size:.8rem}
.gx-fit em{font-style:normal;color:var(--muted)}

/* thước cỡ xay */
.gx-ruler{position:relative;padding-top:4px}
.gx-ruler.m{padding-top:30px}
.gx-bar{position:relative;display:flex;height:34px;border-radius:10px;overflow:visible}
.gx-b{display:flex;align-items:center;justify-content:center;min-width:0;font:600 .74rem/1.1 var(--body);text-align:center;padding:0 2px}
.gx-b i{font-style:normal;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.gx-b:first-child{border-radius:10px 0 0 10px}.gx-b:last-child{border-radius:0 10px 10px 0}
.gx-b.b0{background:#EADBBF;color:#4A2C1A}.gx-b.b1{background:#DDBF8C;color:#4A2C1A}.gx-b.b2{background:#C9A46A;color:#4A2C1A}
.gx-b.b3{background:#B07E45;color:#FFF6EC}.gx-b.b4{background:#8D5A32;color:#FFF6EC}.gx-b.b5{background:#6B4226;color:#FFF6EC}.gx-b.b6{background:#4A2C1A;color:#FFF6EC}
.gx-tk{position:relative;height:20px;margin-top:3px;font:600 .7rem var(--mono);color:var(--muted)}
.gx-tk span{position:absolute;transform:translateX(-50%);white-space:nowrap}
.gx-tk span:first-child{transform:none}.gx-tk span:last-child{transform:translateX(-100%)}
.gx-rng{position:absolute;top:-6px;bottom:-6px;border:3px solid var(--accent);border-radius:9px;transition:left .3s,width .3s;pointer-events:none}
.gx-rng span{position:absolute;bottom:100%;left:50%;transform:translate(-50%,-3px);background:var(--accent);color:var(--on-accent);font:700 .72rem/1 var(--body);padding:4px 8px;border-radius:999px;white-space:nowrap}
.gx-rng[data-al="l"] span{left:-3px;transform:translateY(-3px)}.gx-rng[data-al="r"] span{left:auto;right:-3px;transform:translateY(-3px)}
.gx-cur{position:absolute;top:-6px;bottom:-6px;width:4px;margin-left:-2px;background:var(--ink);border-radius:2px;box-shadow:0 0 0 2px var(--panel);transition:left .15s}
@media (max-width:620px){.gx-b i{display:none}.gx-tk{font-size:.62rem}.gx-tk span:nth-child(2),.gx-tk span:nth-child(7){display:none}}

/* thẻ kết quả */
.gx-card{background:var(--panel);border:2px solid var(--accent);border-radius:18px;padding:18px 20px;display:grid;gap:14px;min-width:0}
.gx-hd{display:flex;gap:12px;align-items:center}
.gx-hd h3{font:800 1.7rem/1.1 var(--display);margin:0}
.gx-hd p{margin:2px 0 0;color:var(--muted);font-size:.9rem}
.gx-grind{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px;background:var(--tint);border-radius:12px;padding:10px 12px}
.gx-grind .k{flex-basis:100%}
.gx-grind b{font:800 1.45rem/1.15 var(--display);color:var(--accent)}
.gx-um{font:700 .95rem var(--mono)}
.gx-grind #gx-like{flex-basis:100%;font-size:.9rem;color:var(--muted)}
.gx-dose{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px}
.gx-dose b{font:600 .95rem var(--body)}
.gx-dose #gx-un{font:600 .95rem var(--body)}
.rx-st{display:inline-flex;align-items:center;border:1px solid var(--rule);border-radius:999px;overflow:hidden;background:var(--bg)}
.rx-st button{width:40px;height:40px;border:0;background:transparent;color:var(--ink);font:600 1.2rem/1 var(--body);cursor:pointer}
.rx-st button:hover{background:var(--tint)}
.rx-st input{width:52px;border:0;background:transparent;color:var(--ink);text-align:center;font:700 1.1rem var(--mono);padding:6px 0}
.gx-par{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.gx-par div{background:var(--bg);border-radius:12px;padding:8px 11px;min-width:0}
.gx-par .w2{grid-column:span 3}
.gx-par span{display:block;font:600 .68rem/1.3 var(--body);letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
.gx-par b{display:block;font:700 1.08rem/1.35 var(--mono);overflow-wrap:anywhere}
.gx-par .w2 b{font:600 .95rem/1.4 var(--body)}
.gx-vs{margin:8px 0 0;font:600 .9rem/1.4 var(--body);color:var(--good)}
.gx-vs.fine,.gx-vs.coarse{color:var(--accent)}
.gx-vs::before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:currentColor;margin-right:7px;vertical-align:1px}
.gx-dl{margin:0;display:grid;gap:4px;font-size:.92rem;line-height:1.45}
.gx-dl>div{display:grid;grid-template-columns:minmax(0,9.5em) minmax(0,1fr);gap:4px 12px;padding:7px 10px;border-radius:10px;transition:background .2s}
.gx-dl>div.on{background:var(--tint);box-shadow:inset 3px 0 0 var(--accent)}
.gx-dl dt{font:600 .74rem/1.4 var(--body);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);padding-top:2px}
.gx-dl>div.on dt{color:var(--accent)}
.gx-dl dd{margin:0}
@media (max-width:1060px){.gx-out{grid-template-columns:minmax(0,1fr)}}
@media (max-width:560px){.gx-figs{grid-template-columns:minmax(0,1fr)}.gx-par{grid-template-columns:repeat(2,minmax(0,1fr))}.gx-par .w2{grid-column:span 2}.gx-dl>div{grid-template-columns:minmax(0,1fr)}}

/* bảy cỡ xay */
.gx-lvs{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}
.gx-lv{background:var(--panel);border:1px solid var(--rule);border-top:6px solid var(--c);border-radius:14px;padding:12px;display:grid;gap:4px;align-content:start;min-width:0}
.gx-lv.l0{--c:#EADBBF}.gx-lv.l1{--c:#DDBF8C}.gx-lv.l2{--c:#C9A46A}.gx-lv.l3{--c:#B07E45}.gx-lv.l4{--c:#8D5A32}.gx-lv.l5{--c:#6B4226}.gx-lv.l6{--c:#4A2C1A}
.gx-sw{width:100%;max-width:130px;height:auto;justify-self:center;margin-bottom:4px}
.gx-sw .lpb{fill:#F6ECDA}.gx-sw .lpr{fill:none;stroke:#B8894A;stroke-width:4}
.gx-sw .g0{fill:#6B4226}.gx-sw .g1{fill:#7A4D2A}.gx-sw .g2{fill:#5A3520}.gx-sw .g3{fill:#8D5A32}.gx-sw .g4{fill:#A97B4E}
.gx-sw .pill{fill:#FDFAF2;opacity:.94}.gx-sw .sc{stroke:#4A2C1A;stroke-width:1.6;fill:none}.gx-sw .sct{font:700 8px var(--body);fill:#4A2C1A;text-anchor:middle}
.gx-lvn{margin:0;font:800 1.25rem/1.15 var(--display);display:flex;gap:8px;align-items:baseline}
.gx-lvn span{font:700 .8rem var(--mono);color:var(--muted)}
.gx-lvr{margin:0;font:700 .84rem var(--mono);color:var(--accent)}
.gx-lvl{margin:0;font-weight:600;font-size:.88rem}
.gx-lvf{margin:0;font-size:.82rem;color:var(--muted);line-height:1.4}
.gx-lvm{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}
.gx-lvm button{padding:3px 9px;font-size:.74rem;font-weight:600}
@media (max-width:1180px){.gx-lvs{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:700px){.gx-lvs{grid-template-columns:repeat(2,minmax(0,1fr))}}

/* bảng 23 cách pha */
.gx-tw{position:relative;border:1px solid var(--rule);border-radius:14px;background:var(--panel)}
.gx-t{min-width:900px;font-size:.88rem;font-variant-numeric:normal}
.gx-t th,.gx-t td{white-space:normal;vertical-align:top;padding:9px 10px;border-bottom:1px solid var(--rule)}
.gx-t thead th{font:600 .7rem/1.3 var(--body);letter-spacing:.07em;text-transform:uppercase;color:var(--muted);background:var(--panel)}
.gx-t tr.fam th{background:var(--tint);font:700 .78rem var(--body);letter-spacing:.07em;text-transform:uppercase;color:var(--accent);padding:7px 10px}
.gx-t tbody th[scope=row]{position:sticky;left:0;background:var(--panel);z-index:1;min-width:230px;font-weight:400;text-align:left}
.gx-t .nm{display:flex;gap:8px;align-items:flex-start}
.gx-t .nm .gi{color:var(--accent);margin-top:1px}
.gx-t b{display:block;font-weight:700}
.gx-t small{display:block;color:var(--muted);font-size:.8rem;line-height:1.35;margin-top:2px}
.gx-t td.n{font:600 .86rem/1.4 var(--mono);white-space:nowrap}
.gx-t td:nth-child(2){min-width:150px}.gx-t td:nth-child(5){min-width:150px}.gx-t td:nth-child(6){min-width:180px}
@media (max-width:700px){.gx-t tbody th[scope=row]{min-width:150px;max-width:170px}.gx-t .nm .gi{display:none}.gx-t{font-size:.84rem}}
.gx-t td.n small{font-family:var(--body)}
.gx-t tr[data-m]{cursor:pointer}
.gx-t tr[data-m]:hover td,.gx-t tr[data-m]:hover th{background:var(--tint)}
.gx-t tr[data-m].on td,.gx-t tr[data-m].on th{background:var(--tint)}
.gx-t tr[data-m].on th{box-shadow:inset 4px 0 0 var(--accent)}

/* tiêu chuẩn */
.gx-std{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.gx-std .box{display:grid;gap:10px;align-content:start}
.gx-std h3{margin:0}
.gx-std p{margin:0}
.gx-std-svg{width:100%;height:auto;display:block}
.gx-std-svg .t{font:600 11px var(--body);fill:var(--muted)}
.gx-std-svg .t.b{fill:var(--ink);font-weight:700}
.gx-std-svg .t.c{text-anchor:middle}
.gx-std-svg .pan{fill:#8D5A32;stroke:var(--ink);stroke-width:1.4}
.gx-std-svg .sv{fill:#C9A46A;stroke:var(--ink);stroke-width:1.4}
.gx-std-svg .sv.top{fill:#EADBBF}
.gx-std-svg .lid{fill:#B07E45;stroke:var(--ink);stroke-width:1.4}
.gx-std-svg .pan.top{fill:#6B4226}
.gx-std-svg .mesh path{stroke:#8D5A32;stroke-width:.8;fill:none}
.gx-std-svg .arr{fill:none;stroke:var(--accent);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.gx-std-svg .ar{fill:var(--accent);opacity:.16}
.gx-std-svg .ln{fill:none;stroke:var(--accent);stroke-width:2.4}
.gx-std-svg .ln2{fill:none;stroke:#B8894A;stroke-width:2.4;stroke-dasharray:6 4}
.gx-std-svg .ax{stroke:var(--muted);stroke-width:1;fill:none}
.gx-std-svg .dq{stroke:var(--ink);stroke-width:1.2;stroke-dasharray:3 3}
.gx-std-svg .b{fill:var(--accent)!important;font-weight:700}
.gx-std-svg .b2{fill:#9A6B2F!important;font-weight:700}
.gx-spec{list-style:none;margin:0;padding:0;display:grid;gap:0;font-size:.88rem}
.gx-spec li{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 12px;padding:6px 0;border-top:1px solid var(--rule)}
.gx-spec span{color:var(--muted)}
.gx-spec b{font-weight:700;text-align:right}
.gx-pct{display:flex;height:30px;border-radius:8px;overflow:hidden;font:700 .76rem/30px var(--body);text-align:center;white-space:nowrap}
.gx-pct .a{background:#8D5A32;color:#FFF6EC}.gx-pct .b{background:#EADBBF;color:#4A2C1A}
.gx-48{display:grid;gap:8px}
.gx-48 .r p{margin:0 0 3px;font-size:.86rem}
.gx-48 .s{display:flex;height:24px;border-radius:6px;overflow:hidden;font:700 .72rem/24px var(--mono);text-align:center}
.gx-48 .c1{background:#4A2C1A;color:#FFF6EC}.gx-48 .c2{background:#B07E45;color:#FFF6EC}.gx-48 .c3{background:#EADBBF;color:#4A2C1A}
.gx-lg{list-style:none;margin:2px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:.78rem;color:var(--muted)}
.gx-lg i{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.gx-lg i.c1{background:#4A2C1A}.gx-lg i.c2{background:#B07E45}.gx-lg i.c3{background:#EADBBF;box-shadow:inset 0 0 0 1px var(--rule)}
@media (max-width:1100px){.gx-std{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:700px){.gx-std{grid-template-columns:minmax(0,1fr)}}

/* cối xay, chỉnh vị, mua */
.gx-split{align-items:start}
.gx-split>.box{display:grid;place-items:center}.gx-split .gx-std-svg{max-width:520px}
.gx-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.gx-two .box h3,.gx-buy .box h3{font:800 1.3rem/1.15 var(--display);margin:0 0 4px}
.gx-two .box p,.gx-buy .box p{margin:0;font-size:.92rem}
@media (max-width:620px){.gx-two{grid-template-columns:minmax(0,1fr)}}
.gx-t.gx-fix{min-width:640px;font-size:.9rem}
.gx-t.gx-fix td b{font-weight:700}
@media (max-width:620px){.gx-t.gx-fix{min-width:0}.gx-fix thead{display:none}.gx-fix,.gx-fix tbody,.gx-fix tr,.gx-fix td{display:block}
 .gx-fix tr{padding:10px 12px;border-bottom:1px solid var(--rule)}.gx-fix tr:last-child{border-bottom:0}.gx-fix td{border:0;padding:2px 0}
 .gx-fix td:nth-child(2){color:var(--muted)}.gx-fix td:nth-child(3){color:var(--accent);font-weight:600}.gx-fix td:nth-child(3)::before{content:"→ "}}
.gx-end .note{margin:10px 0 0;color:var(--muted);font-size:.85rem}
@media print{.gx-pick,.gx-stage,.gx-dose,.contact,.cta{display:none!important}.gx-out{display:block}}
'''

JS = r'''
(()=>{
const $=id=>document.getElementById(id),NB=' ';
const LV=[50,200,350,600,850,1050,1300,1600],LVN=['Siêu mịn','Mịn','Vừa mịn','Vừa','Vừa thô','Thô','Rất thô'];
const lvOf=u=>{for(let i=0;i<7;i++)if(u<LV[i+1])return i;return 6};
const fx=(n,d)=>(Math.round(n*Math.pow(10,d))/Math.pow(10,d)).toLocaleString('vi-VN');
const um=n=>Math.round(n).toLocaleString('vi-VN');
const MS={},ORD=[];
document.querySelectorAll('template[data-m]').forEach(t=>{const d=t.dataset,F={};t.content.querySelectorAll('[data-f]').forEach(e=>{F[e.dataset.f]=e.innerHTML});
 MS[d.m]={id:d.m,lo:+d.lo,hi:+d.hi,d:+d.d,w:+d.w,y:d.y==='1',F};ORD.push(d.m)});
if(!ORD.length)return;
document.querySelectorAll('.gx-tk span[data-v]').forEach(s=>{const v=+s.dataset.v;s.textContent=v.toLocaleString('vi-VN')+(v===1600?NB+'µm':'')});
/* hạt bột: phân bố log chuẩn quanh cỡ xay, thêm bụi mịn; xếp không chồng nhau trong vòng tròn */
const rng=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const shape=(x,y,rd,r)=>{const n=5+Math.floor(r()*4),a0=r()*6.2832,el=.68+r()*.32,ca=Math.cos(a0),sa=Math.sin(a0);let s='';
 for(let i=0;i<n;i++){const a=(i+(r()-.5)*.55)/n*6.2832,q=rd*(.8+r()*.34),px=Math.cos(a)*q,py=Math.sin(a)*q*el;s+=(i?'L':'M')+(x+px*ca-py*sa).toFixed(1)+' '+(y+px*sa+py*ca).toFixed(1)}return s+'Z'};
function grains(u,R,k,seed){
 const r=rng(seed),nr=()=>{let a=0;for(let i=0;i<6;i++)a+=r();return(a-3)*1.414};
 const D=u*k,N=Math.min(1100,Math.max(7,Math.round(.7*Math.pow(2*R/D,2)))),sz=[];
 for(let i=0;i<N;i++)sz.push(D*Math.exp(.27*nr()));
 const nf=Math.min(520,Math.round(N*.4)+26);for(let i=0;i<nf;i++)sz.push(Math.max(1.1,(18+r()*60)*k));
 sz.sort((a,b)=>b-a);
 const cell=Math.max(3,D*1.1),grid=new Map(),P=['','','','',''];
 const fits=(x,y,rd)=>{const kx=Math.floor(x/cell),ky=Math.floor(y/cell),sp=Math.ceil((rd+D*1.15)/cell);
  for(let i=-sp;i<=sp;i++)for(let j=-sp;j<=sp;j++){const L=grid.get((kx+i)+','+(ky+j));if(L)for(const p of L){const dx=p[0]-x,dy=p[1]-y,m=(p[2]+rd)*.84;if(dx*dx+dy*dy<m*m)return false}}return true};
 for(const s of sz){const rd=s/2;for(let t=0;t<(s>D*.42?60:24);t++){const a=r()*6.2832,q=Math.sqrt(r())*(R+rd*.5),x=Math.cos(a)*q,y=Math.sin(a)*q;
  if(fits(x,y,rd)){const kk=Math.floor(x/cell)+','+Math.floor(y/cell);(grid.get(kk)||grid.set(kk,[]).get(kk)).push([x,y,rd]);
   P[s<D*.42?4:Math.floor(r()*4)]+=shape(x,y,rd,r);break}}}
 return P.map((d,i)=>d?`<path class="g${i}" d="${d}"/>`:'').join('');
}
/* bảy mẫu bột ở mục Thang cỡ xay */
document.querySelectorAll('svg.gx-sw').forEach((s,i)=>{const u=+s.dataset.u,k=.032;
 s.innerHTML=`<defs><clipPath id="gx-sc${i}"><circle r="56"/></clipPath></defs><circle r="56" class="lpb"/><g clip-path="url(#gx-sc${i})">${grains(u,56,k,1000+i)}</g><circle r="56" class="lpr"/>`+
  `<g transform="translate(-16 44)"><rect x="-6" y="-8" width="44" height="15" rx="7.5" class="pill"/><path d="M0 0h32M0-3v6M32-3v6" class="sc"/><text x="16" y="-1.5" class="sct">1 mm</text></g>`});
/* cỗ máy */
const st={m:'phin',u:800,n:1},inp=$('gx-u');
let raf=0;
function drawU(){
 const u=st.u,M=MS[st.m],i=lvOf(u);
 $('gx-uo').textContent=um(u)+NB+'µm · '+LVN[i];inp.value=u;inp.setAttribute('aria-valuetext',um(u)+' µm, '+LVN[i]);
 cancelAnimationFrame(raf);raf=requestAnimationFrame(()=>{$('gx-lp').innerHTML=grains(u,160,.07,Math.round(u))});
 $('gx-lps').setAttribute('aria-label',`Kính soi: bột ${LVN[i].toLowerCase()} khoảng ${um(u)} µm, phóng to`);
 const g=3+15*(u-50)/1550;
 $('gx-bl').setAttribute('d',`M103 128h25l${(-14-g).toFixed(1)} 124h${(-11+g).toFixed(1)}z`);
 $('gx-br').setAttribute('d',`M197 128h-25l${(14+g).toFixed(1)} 124h${(11-g).toFixed(1)}z`);
 $('gx-zoom').setAttribute('cx',(114-g/2).toFixed(1));
 $('gx-gapt').textContent=um(u)+NB+'µm';
 const p=i+(Math.min(u,LV[i+1])-LV[i])/(LV[i+1]-LV[i])-.5;
 $('gx-dial').style.transform=`rotate(${Math.max(-150,Math.min(150,-135+45*p)).toFixed(1)}deg)`;
 const fr=.8+3.4*u/1600;document.querySelectorAll('#gx-fall circle').forEach(c=>c.setAttribute('r',fr.toFixed(2)));
 const pr=rng(77),pile=[],pr2=Math.max(1,fr*.9),cnt=Math.round(1000/(3.1*pr2*pr2));
 for(let t=0;t<cnt*2&&pile.length<cnt;t++){const x=124+pr()*62,y=364+pr()*24;if(y>=364+Math.pow((x-155)/31,2)*14)pile.push(`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(pr2*(.7+pr()*.6)).toFixed(2)}" class="${pr()<.5?'pl':'pl2'}"/>`)}
 $('gx-pile').innerHTML=pile.join('');
 $('gx-cur').style.left=(Math.min(u,1600)/16).toFixed(2)+'%';
 const v=$('gx-v'),F=M.F,k=u<M.lo?'fine':u>M.hi?'coarse':'ok';
 v.className='gx-vs '+k;
 v.innerHTML=k==='fine'?`Mịn hơn khoảng nên dùng cho ${F.s}. Xem dòng “Xay mịn quá”.`:k==='coarse'?`Thô hơn khoảng nên dùng cho ${F.s}. Xem dòng “Xay thô quá”.`:`Đúng khoảng nên dùng cho ${F.s}.`;
 document.querySelectorAll('.gx-dl .st').forEach(r=>r.classList.toggle('on',r.dataset.k===k));
 const fit=ORD.filter(k=>u>=MS[k].lo&&u<=MS[k].hi);
 $('gx-fl').innerHTML=fit.length?fit.map(k=>`<button type="button" data-m="${k}">${MS[k].F.s}</button>`).join(''):'<em>Chưa có cách pha phổ biến nào dùng cỡ này.</em>';
}
function drawDose(){
 const M=MS[st.m],n=st.n;$('gx-n').value=n;
 $('gx-d').textContent=fx(M.d*n,2)+NB+'g';
 $('gx-w').textContent=fx(M.w*n,0)+NB+(M.y?'g':'ml');
 $('gx-wl').textContent=M.y?'Ra ly':'Nước';
 $('gx-r').textContent='1:'+fx(M.w/M.d,1);
}
function setM(id,go){
 const M=MS[id];if(!M)return;st.m=id;const F=M.F;
 st.u=Math.round((M.lo+M.hi)/20)*10;st.n=1;
 document.querySelectorAll('.gx-chips button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===id?'true':'false'));
 document.querySelectorAll('.gx-t tr[data-m]').forEach(r=>r.classList.toggle('on',r.dataset.m===id));
 $('gx-ic').setAttribute('href','#gi-'+id);
 $('gx-nm').innerHTML=F.n;$('gx-or').innerHTML=F.o;$('gx-lv').innerHTML=F.l;$('gx-um').textContent=um(M.lo)+'–'+um(M.hi)+NB+'µm';$('gx-like').innerHTML=F.like;
 $('gx-un').innerHTML=F.u;$('gx-tp').innerHTML=F.tp;$('gx-tm').innerHTML=F.tm;
 $('gx-how').innerHTML=F.how;$('gx-ok').innerHTML=F.ok;$('gx-fi').innerHTML=F.fine;$('gx-co').innerHTML=F.coarse;
 $('gx-tip').innerHTML=F.tip||'';$('gx-tipr').hidden=!F.tip;
 const rg=$('gx-rng');rg.style.left=(M.lo/16).toFixed(2)+'%';rg.style.width=((Math.min(M.hi,1600)-M.lo)/16).toFixed(2)+'%';$('gx-rngl').innerHTML=F.s;
 const cen=(M.lo+Math.min(M.hi,1600))/32;rg.dataset.al=cen<22?'l':cen>78?'r':'c';
 drawDose();drawU();
 if(go){const t=$('may');if(t)t.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})}
 try{if(go!==null)history.replaceState(null,'','?cach='+id+location.hash)}catch(e){}
}
inp.addEventListener('input',()=>{st.u=+inp.value;drawU()});
$('gx-minus').addEventListener('click',()=>{st.n=Math.max(1,st.n-1);drawDose()});
$('gx-plus').addEventListener('click',()=>{st.n=Math.min(12,st.n+1);drawDose()});
$('gx-n').addEventListener('change',()=>{const v=parseInt($('gx-n').value,10);st.n=isNaN(v)?1:Math.max(1,Math.min(12,v));drawDose()});
document.addEventListener('click',e=>{const b=e.target.closest('button[data-m],tr[data-m]');if(!b||b.tagName==='TEMPLATE')return;
 const go=!!b.dataset.go||b.tagName==='TR';setM(b.dataset.m,go)});
document.addEventListener('keydown',e=>{const r=e.target.closest&&e.target.closest('tr[data-m]');if(r&&(e.key==='Enter'||e.key===' ')){e.preventDefault();setM(r.dataset.m,true)}});
let q=null;try{q=new URLSearchParams(location.search).get('cach')}catch(e){}
setM(MS[q]?q:'phin',null);
})();
'''
