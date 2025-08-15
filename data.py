import re,json

raw_text = """
□ 引
ひ
く Kéo □ 注
つ
ぐ Đổ (nước,…) □ 注
そそ
ぐ Đổ ra, rót, dồn hết
□ まく
- Gieo (hạt), tưới
(nước)
- Phân phát
□ 酔
よ
う
- Say rượu
- Say (tàu, xe)
- Say sưa, chìm trong
□ 凹
へこ
む - Lõm
- Buồn, suy sụp
□ 齧
かじ
る
- Cắn, gặm
- (Làm, biết,...) Sơ sơ,
không chuyên sâu
□ 躓
つまず
く - Ngã, vấp ngã
- Thất bại □ 頷
うなず
く Gật đầu
□ しゃがむ Ngồi xổm □ 溢
あふ
れる Tràn, đầy □ 溺
おぼ
れる
- Chết đuối
- Ngập vào, chìm vào
(tệ nạn)
□ 可
か
愛
わい
がる Yêu mến □ がっかりする Thất vọng □ どく Dẹp, tránh qua một
bên (V 自 )
□ どける Dẹp qua một bên
(V 他 )
□ 儲
もう
かる Có lợi nhuận □ 儲
もう
ける Kiếm lời
□ 解
ほど
ける - Tuột, được cởi bỏ
- Được giải phóng □ 解
ほど
く Cởi bỏ, tháo (chỉ các vật
có mối thắt nút) □ 被
かぶ
る
- Đội (mũ)
- Tràn, đổ
- Chịu, nhận (trách nhiệm)
□ 被
かぶ
せる
- Che
- Đổ (nước,…)
- Quy, đổ, vu
(trách nhiệm, tội)
□ 潰
つぶ
れる
- Bẹp, nát/ Hỏng, đổ vỡ
- Phá sản (công ty)
- Lãng phí (thời gian)
□ 潰
つぶ
す
- Nghiền nát, phá hỏng
- Làm phá sản
- Làm lãng phí
□ 掘
ほ
る Đào, khai quật □ 打
う
つ・撃
う
つ Đập, tung/ Bắn □ 漕
こ
ぐ Chèo, lái, đạp
(thuyền, xe)
□ 敷
し
く Trải ra □ 発
た
つ Khởi hành, rời khỏi □ 突
つ
く - Chọc, đâm
- Đóng dấu
□ 吐
は
く Thở ra, nôn ra □ 診
み
る Chẩn đoán □ 痛
いた
む Đau
□ 傷
いた
む Hư, hỏng (đồ ăn) □ 見
み
舞
ま
う - Đi thăm bệnh
- Gặp phải □ 転
ころ
ぶ Ngã
□ 測
はか
る・計
はか
る
 量
はか
る
Đo, đo đạc, tính □ 配
くば
る Phân phát □ 放
ほう
る Ném, bỏ mặc
□ 好
この
む Yêu thích □ 嫌
きら
う Ghét, không thích □ 威
い
張
ば
る Kiêu ngạo,
hợm hĩnh
□ 怒
ど
鳴
な
る Hét lên, quát □ 願
ねが
う Ước, yêu cầu,
mong muốn □ 気
き
づく Nhận ra
□ 稼
かせ
ぐ Kiếm tiền
Câu giờ
□ 刻
きざ
む - Thái, xắt
- Khắc □ 甘
あま
える - Nũng nịu, dựa dẫm
- Nghe lời
□ 疑
うたが
う Nghi ngờ □ 苦
くる
しむ Khổ, chịu đựng □ 悲
かな
しむ Buồn
□ 励
はげ
ます Động viên, cổ vũ □ 張
は
り切
き
る Hăm hở,
làm việc chăm chỉ □ 暴
あば
れる Quậy phá
うらな
う Dự đoán, bói □ 引
ひ
っ張
ぱ
る Kéo, lôi kéo □ 近
ちか
寄
よ
る Tiếp cận, tới gần
□ 横
よこ
切
ぎ
る Băng qua □ 突
つ
き当
あ
たる
- Đâm vào
- Đi hết (con đường)
- Vấp phải
(vấn đề, khó khăn)
□ 立
た
ち止
ど
まる Dừng lại
□ 扱
あつか
う
- Đối xử/ Xử lý
- Sử dụng/ Bán
- Nêu lên
□ 目
め
指
ざ
す Nhắm tới, đặt mục tiêu □ 取
と
り消
け
す Hủy bỏ
□ 余
あま
る Còn sót lại, dư ra □ 目
め
立
だ
つ Nổi bật □ 見
み
下
お
ろす Nhìn xuống
□ 戦
たたか
う・闘
たたか
う Chiến đấu,
tranh đấu □ 輝
かがや
く Tỏa sáng, rạng rỡ □ 支
し
払
はら
う Trả tiền
□ 受
う
け取
と
る Nhận
Tiếp nhận □ 払
はら
い込
こ
む Đóng (tiền) □ 払い戻
もど
す Trả lại tiền
□ 引
ひ
き出す Rút ra, tìm ra □ 落
お
ち込
こ
む
- Buồn chán, chán nản,
suy sụp
- Giảm/ Rơi
□ 売
う
り切
き
れる Bán sạch, hết hàng
□ 挟
はさ
む Kẹp vào,
chen vào (giữa) □ 挟
はさ
まる
- Bị kẹp
- Kẹt vào
(tình huống khó xử)
□ 縮
ちぢ
む Bị co lại
□ 縮
ちぢ
まる Bị ngắn lại □ 縮
ちぢ
める - Làm cho ngắn lại
- Rút ngắn khoảng cách □ 沈
しず
む Chìm, lặn/
Bị nhấn xuống
□ 沈
しず
める Làm chìm □ くっ付
つ
く Đi kèm, dính liền, bám
dính theo (V 自 ) □ くっ付ける
Để gần, cạnh nhau,
dính vào, gắn liền vào
(V 他 )
□ 固
かた
まる
- Cứng lại
- Tập trung, tụ lại
- Chắc chắn, vững chắc
□ 固める
- Làm cứng
- Gom lại, tập trung lại
- Củng cố
□ 持
も
てる
- Có thể cầm, mang
- Thu hút, được yêu thích,
có duyên
□ 例
たと
える Ví như, so với □ 努
つと
める Nỗ lực, cố gắng □ 務
つと
める Phục vụ, làm
□ 務
つと
まる Phù hợp/
Đảm đương được □ 呼
よ
びかける Kêu gọi □ 呼び出す Gọi, triệu tập
□ 枯
か
れる Bị héo, bị tàn □ 枯らす Làm héo, phơi khô □ 湿
しめ
る Bị ẩm
□ 凍
こお
る Đông cứng □ 震
ふる
える Run rẩy □ はまる
- Khớp
- Mắc vào
- Nghiện
□ はめる
- Thắt, đặt lên
- Lọt vào/ Đặt vào
- Lừa, đặt bẫy
□ 敗
やぶ
れる Bị đánh bại □ 逃
に
げる Chạy trốn
□ 逃がす
- Thả ra /
Để chạy thoát
- Lỡ mất, tuột mất
□ 転
ころ
がる (tự) Lăn □ 転がす Lăn (vật gì đó)
□ 傾
かたむ
く
- Nghiêng/ Lặn
(mặt trời)
- Ngả về phía/
Đi xuống, xấu đi
(tình hình,...)
□ 傾
かたむ
ける
- Làm nghiêng, ngả
- Cống hiến, hết mình vì
điều gì đó
□ 裏
うら
返
がえ
す Lật úp, ngược
□ 散
ち
らかる Bừa bộn,
trong mớ hỗn độn □ 散
ち
らかす Làm lung tung,
vương vãi
□ 散
ち
らばる Vương vãi, phân tán,
tản mát
□ 薄
うす
まる Nhạt đi □ 薄
うす
める Làm cho nhạt đi □ 薄
うす
れる Mờ đi, nhạt dần
□ 透
す
き通
とお
る Trong suốt □ 膨
ふく
れる Nở ra, phình ra □ 膨
ふく
らむ - Sưng, phình, to ra
- Lớn hơn, tăng lên
□ 膨
ふく
らます
- Phồng (má)
- Làm nở, phình,
to ra
□ 加
くわ
わる Thêm vào, tăng lên □ 加
くわ
える Cho thêm, cộng vào
□ 仕
し
上
あ
がる Được kết thúc,
được hoàn thành □ 仕
し
上
あ
げる Hoàn thành, kết thúc □ 浸
つ
かる
- Ngập, ngâm
- Hoàn toàn chìm đắm,
cuốn vào
□ 浸
つ
ける Ngâm □ 浮
う
かぶ - Nổi
- Nảy ra, hiện ra □ 浮
う
かべる - Thả nổi
- Bộc lộ
□ 浮く
- Trôi nổi, lềnh bềnh
- Tách biệt
- Tiết kiệm, giảm đi
□ 引
ひ
っ掛
か
かる
- Mắc vào, vướng vào
- Làm bận tâm, vướng mắc
- Bị lừa
□ 引
ひ
っ掛
か
ける
- Treo, mắc, vướng vào
- Bắn, hắt vào
- Lừa
□ ひっくり返
かえ
る Bị xoay lại, lật ngược □ ひっくり返
かえ
す Lật lại, lật ngược lại □ 取
と
り上
あ
げる Nhặt lên, lấy, chọn
□ 取り入
い
れる - Lấy vào, đưa vào
- Thu nhận, tiếp nhận □ 備
そな
わる Có đầy đủ, được trang bị,
được ban cho, sở hữu
□ 備
そな
える Chuẩn bị, trang bị,
cung cấp
□ 認
みと
める Thừa nhận, đồng ý □ 見
み
直
なお
す Xem lại, suy xét □ 見
み
慣
な
れる Quen, nhẵn mặt
□ 静
しず
まる
 鎮
しず
まる
Trở nên yên lặng/
Bình tĩnh lại
□ 静
しず
める
 鎮
しず
める
Yên tĩnh, hạ hỏa,
giải tỏa □ 整
ととの
う Đã sẵn sàng,
được chuẩn bị
□ 整
ととの
える
 調
ととの
える
Chuẩn bị/ Sửa,
điều chỉnh, tóm tắt □ 追
お
いかける Chạy theo, đuổi theo □ 追
お
いつく Đuổi kịp
□ 追
お
い越
こ
す Vượt qua □ 組
く
む
- Lên (lịch,...)
- Khoanh tay/ Khoác tay
- Hợp tác
□ 組
く
み立
た
てる Lắp ráp
□ ずれる Trượt, đi chệch □ ずらす Dịch chuyển, làm lệch □ 崩
くず
れる bị sụp đổ, bị hỏng
□ 崩
くず
す
- Đổi (tiền)
- Sụp, vỡ, phá hủy
(sức khỏe, sự cân bằng)
□ 荒
あ
れる
- Bão táp, sóng gió;
thời tiết xấu
- Hoang tàn, bị tàn phá
□ 荒
あ
らす Tàn phá
□ 漏
も
れる Bị rò rỉ, lộ ra
Bị bỏ sót □ 漏
も
らす
- Tràn
- Bỏ lỡ
- Làm lộ
□ 照
て
る Chiếu sáng
□ 照
て
らす Chiếu sáng vào □ 染
そ
まる - Được nhuộm
- Bị ảnh hưởng bởi □ 染
そ
める - Nhuộm
- Đỏ mặt
□ 潜
もぐ
る
- Lặn xuống/ Chui vào/
Rúc xuống
- Giấu mình, trốn
□ 跳
は
ねる - Bắn
- Nhảy □ 背
せ
負
お
う - Mang vác
- Chịu
□ 追
お
う Đuổi, theo đuổi □ 振
ふ
り向
む
く
- ( V 他 ) nhìn lại,
nhìn quanh
- ( V 自 ) chú ý, để ý
□ 捕
と
る・採
と
る
 執
と
る
- Bắt/ Hái
- Tuyển dụng
- Xử lí, thi hành
□ 削
けず
る - Gọt, cắt nhọn
- Cắt giảm, bỏ đi □ 縛
しば
る Trói buộc/ Cột, buộc □ 絞
しぼ
る・搾
しぼ
る Vắt, bóp
□ 区
く
切
ぎ
る Chia, ngắt □ にらむ Lườm □ 責
せ
める Đổ lỗi
□ 裏
うら
切
ぎ
る Phản bội, phụ □ 頼
たよ
る Dựa dẫm, dựa vào □ 遭
あ
う Gặp (điều xấu)
□ 憧
あこが
れる - Mong ước
- Ngưỡng mộ
□ うらやむ Đố kỵ, ghen tị □ あきらめる Từ bỏ
□ あきれる Bị shock,
không còn gì để nói □ 恐
おそ
れる Sợ □ 恨
うら
む Hận, căm thù
□ 慰
なぐさ
める An ủi, động viên □ ダブる Trùng lặp □ 求
もと
める - Tìm kiếm
- Yêu cầu, đòi
□ つぶやく Thì thầm, thì thào □ 述
の
べる Đưa ra □ 目
め
覚
ざ
める - Thức giấc, mở mắt
- Quan tâm, có hứng thú
□ 限
かぎ
る Giới hạn
□ 片
かた
寄
よ
る
 偏
かたよ
る
Thiên lệch về một phía,
nghiêng hẳn về một bên □ なる Ra (quả, cành,...)
□ 焦
こ
げる Bị cháy □ 反
はん
する Trái lại □ とがる Nhọn, sắc
□ 巡
めぐ
る
- Xoay quanh,
di chuyển quanh
- Lặp lại
□ 補
おぎな
う Thêm, bổ sung □ 防
ふせ
ぐ Phòng, chống
□ 救
すく
う Cứu, giúp □ 除
のぞ
く - Lấy đi
- Ngoại trừ
□ 省
はぶ
く Loại bỏ, tiết kiệm
□ 誤
あやま
る Mắc lỗi □ 奪
うば
う Cướp đoạt,
trấn lột □ しまう Cất đi
□ 怠
なま
ける Lười biếng □ 失
うしな
う Mất □ 攻
せ
める Tấn công
□ 招
まね
く
- Mời
- Gây ra
- Dẫn đến
□ 当
あ
てはまる Áp dụng, phù hợp □ 就
つ
く
- Nắm giữ, tiếp nhận
(chức vụ)
- Chìm vào
□ 受
う
け持
も
つ Đảm nhận □ 従
したが
う Do đó, theo □ 優
すぐ
れる Giỏi, ưu tú, hoàn hảo
□ 落
お
ち着
つ
く Bình tĩnh/ Ổn định/
Thoải mái □ 長
なが
引
び
く Được kéo dài □ 衰
おとろ
える Trở nên yếu
□ 蓄
たくわ
える
- Tiết kiệm
- Có trữ lượng lớn
- Nuôi, để (râu)
□ 覆
おお
う Phủ, bao bọc □ 通
とお
りかかる Đi ngang qua
□ 飛
と
び回
まわ
る
- Bay quanh, lòng vòng
- Hối hả đi hết chỗ này
chỗ kia
□ 暮
く
れる
- (Mặt trời) lặn
- Hết (ngày, năm)
- Rơi vào trạng thái ~
□ 劣
おと
る Kém hơn
□ 異
こと
なる Khác □ さびる Bị rỉ sét □ 接
せっ
する - Gắn với
- Tiếp xúc, gặp
□ 属
ぞく
する Thuộc về □ ほほえむ Mỉm cười □ ふざける Đùa cợt, nghịch
□ 占
し
める Chiếm □ くたびれる Bị mệt, bị chán □ 恵
めぐ
まれる Được ban phước,
may mắn, tốt
□ 湧
わ
く - Vươn ra/ Trào ra
- Trỗi dậy, □ 悔
く
やむ Hối tiếc □ 触
さわ
る Sờ, chạm
□ 触
ふ
れる
- Chạm, chạm vào
- Vi phạm
(pháp luật, quy tắc)
□ 改
あらた
まる
- Được sửa đổi, cải tiến
- Câu nệ, hình thức,
khách sáo
□ 改
あらた
める Cải tiến, thay đổi
□ 収
おさ
まる・納
おさ
まる・治
おさ
まる
- Lắng xuống,
được giải quyết,
- (Để) Vừa
□ 収
おさ
める・納
おさ
める・治
おさ
める 　　　　
- Cất, giữ
- Chi trả
- Điều hành
□ 避
さ
ける Né, tránh □ よける Né tránh (va chạm) □ それる Chệch hướng, lạc lối
□ そらす Lảng tránh, rời □ 去
さ
る Đi qua, rời đi □ すする - Húp
- Khịt mũi
□ 味
あじ
わう - Nếm, thưởng thức
- Trải nghiệm □ 支
ささ
える Hỗ trợ, giúp đỡ,
~ là chỗ dựa □ 乱
みだ
れる Hỗn loạn, rối loạn/
Mất bình tĩnh
□ 乱
みだ
す Làm lộn xộn,
đảo lộn □ 緩
ゆる
む Nới lỏng,
được thư giãn □ 緩
ゆる
める - Lỏng, thư giãn
- Hạ xuống
□ 見
み
合
あ
わせる - Nhìn nhau
- Bị hoãn, bị hủy □ 見
み
送
おく
る - Đi tiễn (khách)
- Lỡ chuyến □ 見つめる Nhìn chằm chằm
□ 眺
なが
める Ngắm nhìn □ 問
と
う Hỏi về, yêu cầu □ 語
かた
る Kể về
□ 誓
ちか
う Thề, hứa □ 費
つい
やす Tiêu hao, tiêu tốn
(thời gian, tiền,...) □ 用
もち
いる Sử dụng, tận dụng
□ 沿
そ
う・添
そ
う - Theo, men theo
- Ở bên cạnh □ 添
そ
える - Đính, kèm gửi
- Trang trí
□ 相
そう
当
とう
する Tương đương
□ 伴
ともな
う Kèm theo, cùng với □ 匂
にお
う Có mùi,
có gì đó đằng sau □ 飢
う
える Đói lả, thèm, khao khát
□ 訪
おとず
れる Đến thăm, đến □ 引
ひ
き返
かえ
す Quay lại □ 編
あ
む Đan
□ 縫
ぬ
う May, khâu lại □ 抱
いだ
く - Ôm
- Mang, giữ
□ 砕
くだ
ける
- Bị vỡ
- (Cách nói) thân mật,
suồng sã
□ 砕
くだ
く Đập tan, đập nát □ ふさがる
- Kín (phòng, ghế, lịch...)
- Bị chặn, bị chiếm,
- Se lại, lành lại (vết thương)
□ ふさぐ - Chiếm, chặn
- U buồn
□ 指
さ
す Chỉ □ 示
しめ
す Chỉ ra, biểu thị □ すすぐ Rửa, súc
□ 担
かつ
ぐ - Mang, vác
- Tin vào
□ 剥
は
がす Tháo, bóc, gỡ □ 描
えが
く Vẽ, miêu tả
□ 脅
おど
す Bắt nạt, đe dọa □ 脅
おど
かす Hù dọa □ 犯
おか
す Phạm phải ~, vi phạm
(hành vi phạm tội)
□ 侵
おか
す Xâm chiếm □ 冒
おか
す
- Đương đầu
- Ảnh hưởng, mạo phạm
- Đe dọa
□ 濁
にご
る Dính bùn, đục
□ 濁
にご
す Nhập nhằng (nói) □ 欠
か
ける Sứt/ Thiếu □ 欠
か
かす Thiếu/ Lỡ
□ 及
およ
ぶ
- Đạt đến
- Lan ra
- Tương đương
□ 及
およ
ぼす - Ảnh hưởng
- Gây nên
□ 兼
か
ねる - Cả hai, bao gồm cả
- Sẵn tiện làm ~
□ 適
てき
する Hợp, xứng đáng □ 略
りゃく
す Lượt bớt, tóm gọn/
Viết tắt, □ 迫
せま
る - Đến sát, tiến gần
- Thúc giục
□ 狙
ねら
う Nhắm đến □ 練
ね
る - Nhào, trộn
- Hoạch định □ 負
お
う - Bị (bỏng, thương,...)
- Mang, vác
□ 澄
す
む Trong trẻo, trong
lành, trong sạch □ 増
ま
す Tăng lên □ 響
ひび
く - Vang, vọng
- Rung động
□ 次
つ
ぐ Tiếp theo, sau □ 承
うけたまわ
る Hiểu, rõ rồi □ 頂
ちょう
戴
だい
する Nhận
□ 学
まな
ぶ Học □ 果
は
たす Hoàn thành □ 引
ひ
き受
う
ける Đảm nhận, đảm trách
□ 逆
さか
らう
- Phản đối,
không tuân theo
- Ngược
□ 妨
さまた
げる Gây cản trở □ 打
う
ち消
け
す Phủ nhận, xóa bỏ
□ 応
おう
じる Ứng với □ 生
しょう
じる Phát sinh □ 至
いた
る Đến, khắp
□ 達
たっ
する Đến/ Đạt tới □ ためらう Chần chừ, ngại □ 敬
うやま
う Tôn trọng
□ 実
みの
る - Chín
- Mang lại kết quả tốt
□ 割
わり
引
びき
Giảm giá □ 支
し
出
しゅつ
Chi phí, chi tiêu □ 募
ぼ
金
きん
Quyên tiền, gây quỹ
□ 合
ごう
計
けい
Tổng cộng □ おまけ Quà tặng kèm □ 勘
かん
定
じょう
Thanh toán, kiểm toán
□ 弁
べん
償
しょう
Bồi thường, đền bù □ 出
しゅっ
勤
きん
Đi làm □ 出
しゅっ
世
せ
Thành đạt
□ 苦
く
労
ろう
Khó khăn, vất vả □ 募
ぼ
集
しゅう
Tuyển dụng □ 専
せん
攻
こう
Chuyên ngành
□ 出
しゅっ
産
さん
Sinh đẻ □ 遺
い
伝
でん
Di truyền □ 尊
そん
敬
けい Tôn trọng, tôn kính,
kính trọng
□ 謙
けん
遜
そん Khiên tốn,
khiêm nhường □ 支
し
度
たく
Chuẩn bị □ 味
み
方
かた Bạn bè, đồng minh,
người ủng hộ
□ 動
どう
作
さ
Động tác, hoạt động □ 真
ま
似
ね
Bắt chước, copy □ 介
かい
護
ご
Chăm sóc, điều dưỡng
□ 駐
ちゅう
車
しゃ
Đỗ xe □ 違
い
反
はん
Vi phạm □ 同
どう
情
じょう
Cảm thông, đồng cảm
□ 同
どう
感
かん Đồng cảm,
cùng ý kiến □ 同
どう
意
い
Đồng ý □ 感
かん
激
げき
 Cảm kích, xúc động
□ 意
い
識
しき
Ý thức, nhận thức □ 記
き
憶
おく
Ký ức, trí nhớ □ 回
かい
復
ふく
Hồi phục
□ 集
しゅう
中
ちゅう
Tập trung □ 乾
かん
燥
そう
Sự khô khan, khô hạn □ 爆
ばく
発
はつ
Nổ, bộc phát
□ 対
たい
立
りつ
Đối lập □ 追
つい
加
か
Thêm vào □ 延
えん
期
き
Trì hoãn
□ 延
えん
長
ちょう
Kéo dài □ 短
たん
縮
しゅく
Rút ngắn □ 要
よう
求
きゅう
Yêu cầu
□ 観
かん
測
そく
Quan sát, dự đoán □ 援
えん
助
じょ
Viện trợ, giúp đỡ □ 応
おう
用
よう
Ứng dụng
□ 解
かい
答
とう
Trả lời, đáp án □ 主
しゅ
張
ちょう Quan điểm,
khẳng định □ 区
く
別
べつ
Phân biệt
□ 差
さ
別
べつ
Phân biệt đối xử □ 行
こう
動
どう
Hành động □ 使
し
用
よう
Sử dụng
□ 提
てい
出
しゅつ
 Nộp, trình bày □ 撮
さつ
影
えい
Quay phim, chụp ảnh □ 当
とう
選
せん
Trúng cử, trúng giải
□ 抽
ちゅう
選
せん
Rút thăm □ 支
し
持
じ
Ủng hộ □ 投
とう
票
ひょう
Bỏ phiếu
□ 配
はい
布
ふ
Phân phát □ 失
しっ
格
かく Bị loại, bị tước quyền,
mất tư cách □ 体
たい
験
けん
Trải nghiệm
□ 空
くう
想
そう
Mơ mộng, ảo tưởng □ 許可 Sự cho phép □ 移
い
動
どう
Di chuyển
□ 停
てい
止
し
Dừng lại, tạm dừng □ 低
てい
下
か
Giảm xuống □ 超
ちょう
過
か
Vượt quá
□ 拡
かく
大
だい
Phóng đại, mở rộng □ 縮
しゅく
小
しょう
Co nhỏ, nén lại □ 集
しゅう
合
ごう
Tập hợp
□ 独
どく
立
りつ
Độc lập □ 実
じつ
現
げん
Hiện thực □ 実
じっ
施
し
Thực thi
□ 統
とう
一
いつ
Thống nhất □ 通
つう
過
か
Sự đi qua, vượt qua □ 遭
そう
難
なん
Thảm họa, tai nạn
□ 勝
しょう
負
ぶ Thắng thua,
cuộc đấu □ 登
とう
場
じょう
Xuất hiện □ 作
さ
業
ぎょう
 Sự làm việc, tác vụ
□ 工
く
夫
ふう Chú trọng, làm một
cách công phu □ 製
せい
造
ぞう
Chế tạo, sản xuất □ 設
せっ
計
けい
Thiết kế
□ 制作・
 製
せい
作
さく Chế tác, sản xuất □ 設
せっ
置
ち
Cài đặt, lắp □ 設
せっ
定
てい
Thiết lập
□ 上
じょう
昇
しょう
Tiến lên, tăng lên □ 承
しょう
知
ち
Thừa nhận, hiểu □ 調
ちょう
節
せつ
Điều chỉnh, điều tiết
□ 調
ちょう
整
せい
Điều chỉnh □ 分
ぶん
担
たん
Phân chia, phân bổ □ 担
たん
当
とう Chịu trách nhiệm,
đảm đương
□ 推
すい
測
そく
Phỏng đoán □ 肯
こう
定
てい
Khẳng định, đồng tình □ 交
こう
代
たい
・交替 Thay phiên, thay đổi
□ 信
しん
用
よう
Tin tưởng, tín nhiệm □ 信
しん
頼
らい
Tin tưởng (để nhờ vả) □ 無
む
視
し
Bỏ qua, ngó lơ
□ 納
なっ
得
とく Bị thuyết phục,
tiếp thu □ 評
ひょう
価
か
Đánh giá, bình phẩm □ 指
し
示
じ
Chỉ dẫn, chỉ thị
□ 監
かん
督
とく
Huấn luyện viên □ 予
よ
測
そく
Dự đoán □ 予
よ
期
き
Mong đợi, lường trước
□ 判
はん
断
だん
Phán xét □ 批
ひ
評
ひょう
Đánh giá, bình phẩm □ 推
すい
薦
せん
Tiến cử, giới thiệu
□ 尊
そん
重
ちょう
Tôn trọng □ 解
かい
放
ほう Mở cửa, tự do hóa,
giải phóng □ 連
れん
続
ぞく
Liên tục
□ 持
じ
続
ぞく
Kéo dài □ 安
あん
定
てい
Ổn định □ 混
こん
乱
らん
Hỗn độn, hỗn loạn
□ 中
ちゅう
断
だん
Gián đoạn □ 達
たっ
成
せい
Thành tựu, đạt được □ 刺
し
激
げき Kích thích, khích lệ,
khiêu khích
□ 摩
ま
擦
さつ
Ma sát □ 消
しょう
化
か
Tiêu hóa, xử lý □ 吸
きゅう
収
しゅう
Tiếp thu, hấp thụ
□ 栽
さい
培
ばい
Trồng trọt, canh tác □ 収
しゅう
穫
かく Thu hoạch,
Thu được, có được □ 収
しゅう
集
しゅう
Thu thập, sưu tầm
□ 所
しょ
有
ゆう
Sở hữu □ 滞
たい
在
ざい
Ở lại, lưu lại □ 歓
かん
迎
げい
Hoan nghênh, tiếp đón
□ 発
はっ
展
てん
Phát triển □ 検
けん
討
とう Kiểm tra, điều tra, xem
xét
□ 選
せん
択
たく
Lựa chọn
□ 考
こう
慮
りょ
Xem xét, suy tính □ 訂
てい
正
せい Đính chính, hiệu đính,
sửa lại □ 修
しゅう
正
せい
Chỉnh sửa, sửa đổi
□ 処
しょ
置
ち Biện pháp, xử lý,
điều trị □ 処
しょ
分
ぶん
Xử lý, biện pháp □ 処
しょ
理
り
 Xử lý, giải quyết
□ 普
ふ
及
きゅう
Lan tràn, phổ biến □ 制
せい
限
げん
Hạn chế □ 重
じゅう
視
し
Coi trọng
□ 操作 Thao tác, vận hành □ 発
はっ
揮
き
Phát huy, thể hiện □ 反
はん
抗
こう
Phản đối, phản kháng
□ 抵
てい
抗
こう
Đề kháng, kháng □ 分
ぶん
析
せき
Phân tích □ 維
い
持
じ
Duy trì
□ 管
かん
理
り Quản lý, điều hành,
điều khiển □ 徹
てっ
底
てい
Triệt để, kỹ lưỡng □ 組
そ
織
しき Tổ chức,
Thành lập
□ 構
こう
成
せい
Cấu trúc □ 消
しょう
耗
もう Tiêu thụ, tiêu hao
Kiệt quệ
□ 付
ふ
属
ぞく
Đi, đính kèm theo
□ 供
きょう
給
きゅう
Cung cấp □ 関
かん
連
れん Liên quan,
Sự kết nối □ 手
て
当
あて Phụ cấp, chuẩn bị,
chữa trị
□ 汚
お
染
せん
Ô nhiễm □ 伝
でん
染
せん
Truyền nhiễm □ でこぼこ Lồi lõm, ổ gà
□ 分
ぶん
布
ぷ Phân phối,
Phân bố □ 面
めん Mặt, mặt phẳng,
diện mạo
□ 価
か
値
ち
Giá trị □ 定
てい
価
か
Giá niêm yết □ 一
ひと
口
くち (Uống) một ngụm;
(ăn) một miếng
□ 主
しゅ
役
やく Nhân vật chính,
vai chính □ 予
よ
算
さん
Ngân sách, dự toán □ 経
けい
費
ひ
Kinh phí, chi phí
□ 乗
の
り Sự hoà nhập,
hoà đồng □ 互
たが
い Cả hai bên;
song phương □ 利
り
益
えき
Lợi nhuận
□ 赤
あか
字
じ
Lỗ, thâm hụt □ 景
けい
気
き
Kinh tế □ 人
じん
事
じ
Nhân sự
□ 人
ひと
手
で
Nhân lực □ 人
じん
材
ざい
Người có năng lực □ 余
よ
裕
ゆう
Dư thừa
□ 共
とも
働
ばたら
き Vợ chồng cùng làm
việc
□ 地
ち
位
い
Địa vị, vị trí □ 作
さ
法
ほう Lễ nghi, quy tắc
ứng xử
□ 世
せ
辞
じ
Nịnh, ca tụng □ 作
さく
物
もつ
Hoa màu, nông sản □ 意
い
志
し
Ý chí
□ 日
にっ
程
てい
Lịch trình, kế hoạch □ 日
ひ
帰
がえ
り Đi về trong ngày □ 傷
きず
跡
あと
Vết sẹo
□ 免
めん
許
きょ Sự cho phép,
giấy phép □ 臨
りん
時
じ
Tạm thời □ 名
めい
簿
ぼ
 Danh sách
□ 順
じゅん
序
じょ
Tuần tự, trình tự □ 祖
そ
先
せん
Tổ tiên □ 親
しん
戚
せき
Người thân, họ hàng
□ 人
じん
生
せい
Cuộc sống, cuộc đời □ 人
にん
間
げん
Con người, nhân loại □ 寿
じゅ
命
みょう
Tuổi thọ
□ 劇
げき
場
じょう
Nhà hát; rạp hát □ 睡
すい
眠
みん
Ngủ, giấc ngủ □ 将
しょう
来
らい
Tương lai
□ 才
さい
能
のう
Tài năng □ 食
しょく
欲
よく Sự thèm ăn,
ngon miệng
□ 家
か
事
じ
Việc nhà
□ 占
うらな
い Sự bói toán □ 長
ちょう
所
しょ
Sở trường, điểm mạnh □ 個
こ
性
せい
Cá tính
□ 履
り
歴
れき
Lý lịch □ 司
し
会
かい Chủ trì, điều hành, dẫn
(chương trình, hội nghị) □ 危
き
機
き
Nguy cơ
□ 台
だい
地
ち
Bồn địa, cao nguyên □ 話
わ
題
だい Chủ đề, đề tài được
nhiều người nhắc đến □ 合
あい
間
ま Thời gian rảnh (tranh
thủ) giữa 2 hay nhiều sự
vật sự việc
□ 品
ひん
質
しつ
Chất lượng □ 唯
ゆい
一
いつ
Duy nhất □ 地
じ
元
もと Quê quán,
nguyên quán
□ 夕
ゆう
焼
や
け Ánh hoàng hôn,
ráng chiều □ 秘
ひ
密
みつ
Bí mật □ 徒
と
歩
ほ
Đi bộ
□ 夜
よ
明
あ
け Rạng sáng □ 夜
や
間
かん
Ban đêm □ 筆
ひっ
者
しゃ
Tác giả
□ 双
ふた
子
ご
Cặp song sinh □ 迷
まい
子
ご
Trẻ bị lạc □ 全
ぜん
身
しん Toàn bộ cơ thể,
toàn thân
□ 関
かん
心
しん
Quan tâm □ 大
おお
手
て Doanh nghiệp lớn ,
công ty đầu ngành □ 大
たい
気
き
Không khí
□ 委
い
員
いん
Uỷ viên, cán sự □ 実
じっ
際
さい
Thực tế □ 感
かん
覚
かく
Cảm giác
□ 意
い
欲
よく Ý chí,
sự khát khao □ 本
ほん
気
き
Nghiêm túc, thật sự □ 機
き
嫌
げん
Tâm trạng
□ 容
よう
器
き Đồ đựng, vật chứa
nói chung □ 役
やく
目
め
Vai trò, trách nhiệm □ 役
やく
者
しゃ
Diễn viên
□ 後
ご
日
じつ
Ngày hôm sau □ 神
しん
経
けい
Thần kinh □ 魅
み
力
りょく
 Sức lôi cuốn, thu hút
□ 全
ぜん
力
りょく
Toàn lực □ 様
よう
子
す Trạng thái, tình trạng,
tình hình □ 勢
いきお
い Sức mạnh, quyền lực
□ 従
じゅう
来
らい
Từ trước đến giờ □ 年
ねん
中
じゅう
Suốt cả năm □ 思
し
想
そう
Tư tưởng
□ 急
きゅう
用
よう
Việc gấp □ 恰
かっ
好
こう
Vẻ bề ngoài □ 悲
ひ
劇
げき
Bi kịch
□ 情
じょう
緒
ちょ - Cảm xúc, tâm trạng,
tinh thần
- Bầu không khí
□ 意
い
思
し
Ý nghĩ, mong muốn □ 成
せい
果
か
Thành quả
□ 手
て
品
じな
Ảo thuật □ 手
しゅ
話
わ Thủ ngữ (ngôn ngữ bằng
tay dành cho người khiếm
thính)
□ 政
せい
策
さく
Chính sách
□ 結
けつ
論
ろん
Kết luận □ 教
きょう
養
よう
Giáo dục, giáo dưỡng □ 敬
けい
意
い
Kính trọng
□ 敷
しき
金
きん
Tiền cọc □ 日
ひ
陰
かげ
Bóng râm, chỗ râm □ 暴
ぼう
力
りょく
Bạo lực
□ 有
う
無
む
Có hay không có □ 業
ぎょう
績
せき
Thành tựu, thành tích □ 段
だん
落
らく
Đoạn văn
□ 水
すい
準
じゅん
Tiêu chuẩn, mức □ 滝
たき
Thác nước □ 漁
ぎょ
業
ぎょう
Nghề cá, chài lưới
□ 法
ほう
則
そく
Quy luật □ 活
かっ
気
き
Sôi động, sức sống □ 海
うみ
辺
べ
Bờ biển
□ 演
えん
劇
げき
Vở kịch □ 熱
ねつ
意
い Say sưa, đam mê,
nhiệt tình □ 特
とく
技
ぎ
Năng khiếu, sở trường
□ 特
とく
製
せい
Đặc biệt □ 犯
はん
罪
ざい
Tội phạm □ 献
こん
立
だて
Thực đơn
□ 生
き
地
じ
Vải, bột làm bánh □ 目
め
安
やす Mục tiêu, mục đích,
ước tính □ 直
ちょく
後
ご
Ngay sau
□ 直
ちょく
線
せん
Đường thẳng □ 瞬
しゅん
間
かん Khoảnh khắc,
phút chốc □ 知
ち
恵
え Trí tuệ, khôn ngoan,
thông thái
□ 実
じつ
物
ぶつ - Thực chất,
nguyên bản
- Đồ ngoài đời
□ 現
げん
実
じつ
Hiện thực, thực tế □ 権
けん
利
り
Quyền lợi
□ 義
ぎ
務
む
Nghĩa vụ □ 中
ちゅう
間
かん
Ở giữa □ 逆
ぎゃく
Ngược lại
□ よそ Nơi khác □ きっかけ - Cơ hội
- Khởi đầu □ 普
ふ
段
だん
Thường, bình thường
□ 日
にち
常
じょう
Thường nhật □ 一
いっ
般
ぱん Cái chung,
thông thường □ 半
なか
ば - Một nửa
- Ở giữa
□ ことわざ Thành ngữ □ 余
よ
暇
か
Thời gian rỗi □ 行
ぎょう
事
じ
Sự kiện
□ 候
こう
補
ほ Ứng cử,
ứng cử viên □ 全
ぜん
体
たい
Toàn thể □ 部
ぶ
分
ぶん
Bộ phận
□ 統
とう
一
いつ
Thống nhất □ 期
き
限
げん
Giới hạn, kỳ hạn □ 禁
きん
物
もつ Cấm kỵ, không nên,
kiêng kỵ
□ 方
ほう
向
こう
Phương hướng □ 空
くう
席
せき Ghế trống,
chỗ còn trống □ 災
さい
害
がい
Thảm họa
□ 天
てん
候
こう
Thời tiết □ 保
ほ
険
けん
Bảo hiểm □ 雰
ふん
囲
い
気
き Bầu không khí,
phong thái
□ 箇
か
所
しょ Chỗ; nơi; địa điểm;
điểm □ 映
えい
像
ぞう
Hình ảnh □ 背
はい
景
けい Bối cảnh, phông nền,
lý do
□ 間
かん
隔
かく Khoảng cách,
khoảng giữa □ 素
しろう
人
と
Nghiệp dư □ 事
じ
情
じょう - Tình huống, trường hợp
- Sự tình, nguyên do
□ 事
じ
態
たい
Tình hình sự việc □ 素
そ
材
ざい
Nguyên liệu, vật chất □ 細
さい
菌
きん
Vi khuẩn
□ 建
けん
築
ちく
Kiến thiết, xây dựng □ 署
しょ
名
めい
Kí tên, chữ ký □ 設
せつ
備
び
Trang thiết bị
□ 至
し
急
きゅう Hỏa tốc,
ngay lập tức □ 色
しき
彩
さい
Màu sắc □ 苦
く
痛
つう
Đau đớn, nỗi khổ
□ 著
ちょ
者
しゃ
Tác giả □ 障
しょう
害
がい - Cản trở, khó khăn
- Khuyết tật □ 血
けつ
圧
あつ
Huyết áp
□血
けっ
管
かん
Mạch máu □ 行
こう
為
い
Hành vi, hành động □ 要
よう
旨
し
Phần/ Điểm quan trọng
□ 要
よう
素
そ
Yếu tố □ 見
けん
当
とう
Ước tính, dự tính □ 立
たち
場
ば
Lập trường
□ 役
やく
割
わり
Vai trò □ 見
けん
解
かい
Nhìn nhận, suy nghĩ □ 視
し
野
や
Tầm ngắm, tầm nhìn
□ 観
かん
客
きゃく
Khán giả □ 代
だい
理
り
Đại diện □ 誤
ご
解
かい
Hiểu lầm
□ 講
こう
師
し
Giảng viên □ 議
ぎ
員
いん
Nghị sĩ □ 無
む
断
だん
Không cho phép
□ 賃
ちん
貸
たい
Cho thuê □ 疑
ぎ
問
もん
Nghi vấn, thắc mắc □ 資
し
本
ほん
Tiền vốn; vốn
□ 近
きん
郊
こう Ngoại ô,
Vùng lân cận □ 審
しん
判
ぱん - Thẩm phám, trọng tài
- Đánh giá □ 通
つう
常
じょう
 Thường lệ, thông thường
□ 運
うん
賃
ちん
Cước phí vận chuyển □ 過
か
失
しつ
Sơ suất, lơ đễnh □ 過
か
程
てい
Quá trình
□ 参
さん
考
こう Tham khảo □ 重
じゅう
役
やく Giữ chức vụ quan trọng,
quan chức □ 防
ぼう
犯
はん
Chống tội phạm
□ 騒
そう
音
おん
Tiếng ồn □ 程
てい
度
ど
Trình độ mức độ □ 評
ひょう
判
ばん
Danh tiếng
□ 見
み
出
だ
し Tựa đề, đầu đề □ 間
ま
取
ど
り Sơ đồ (nhà) □ 消
しょう
費
ひ
税
ぜい
Thuế tiêu dùng
□ 熱
ねっ
中
ちゅう
症
しょう
Say nắng □ すき間
ま
Khoảng trống, khe hở □ 手
て
数
すう
料
りょう
Phí sử dụng dịch vụ
□ 総
そう
合
ごう
Tổng hợp □ 先
せん
進
しん
国
こく
Nước phát triển □ 圧
あつ
力
りょく
Áp lực
□ 人
じん
工
こう
Nhân tạo □ 不
ふ
用
よう
品
ひん
Đồ không dùng đến □ 主
しゅ
人
じん
公
こう
Nhân vật chính
□ 気
き
配
くば
り Quan tâm, chu đáo □ 独
ひと
り言
ごと Độc thoại,
nói chuyện 1 mình □ 世
よ
論
ろん
Ý kiến dư luận
□ 民
みん
族
ぞく
Dân tộc □ 福
ふく
祉
し
Phúc lợi □ 食
しょく
料
りょう
 食
しょく
糧
りょう
Thực phẩm
□ 土
と
地
ち
Đất đai □ 倉
そう
庫
こ
Nhà kho □ 寝
ね
心
ごこ
地
ち
Cảm giác khi ngủ
□ 心
こころ
構
がま
え Chuẩn bị tâm lý □ 産
さん
地
ち
Nơi sản xuất □ 居
い
心
ごこ
地
ち Cảm giác cảm nhận được
khi ở 1 nơi nào đó
□くず Vụn rác, đồ bỏ đi □ 後
あと
回
まわ
し Để làm sau □ 日
ひ
差
ざ
し Ánh nắng mặt trời
□ しわ Nếp nhăn □ 服
ふく
装
そう
Quần áo, trang phục □ 日
ひ
当
あ
たり Nơi có ánh sáng
chiếu vào
□ 湯
ゆ
気
げ
Hơi, khí hơi nước □ 日
にっ
中
ちゅう
Ban ngày □ 斜
なな
め Nghiêng nghiêng,
chếch chếch
□ 窓
まど
口
ぐち
Cửa bán vé, tiếp tân □ 手
て
続
つづ
き Thủ tục, quá trình □ 歩
ほ
行
こう
者
しゃ
Người đi bộ
□ 感
かん
情
じょう
Cảm xúc □ 材
ざい
料
りょう
Nguyên liệu, cơ sở □ ひも Sợi dây
□ 娯
ご
楽
らく
Giải trí, tiêu khiển □ 世
せ
代
だい
Thế hệ □ 文
ぶん
明
めい
Văn minh
□ 年
ねん
代
だい Một giai đoạn khoảng
10 năm
□ 持
も
ち主
ぬし
Người sở hữu □ 人
じん
物
ぶつ
 Nhân vật
□ 各
かく
自
じ
Mỗi người □ 精
せい
神
しん
Tinh thần □ 気
き
分
ぶん Tâm tư, tinh thần,
tâm trạng
□ 姿
し
勢
せい - Tư thế
- Thái độ □ 苦
く
情
じょう
Phàn nàn □ 皮
ひ
肉
にく
Giễu cợt, mỉa mai
□ 行
ぎょう
儀
ぎ Tác phong,
cách cư xử □ 見
み
かけ Ngoại hình □ ふり Giả vờ
□ 意
い
義
ぎ
Ý nghĩa □ 主
しゅ
義
ぎ
Nguyên tắc, chủ nghĩa □ 典
てん
型
けい
Điển hình
□ 方
ほう
言
げん
Tiếng địa phương □ 気
け
配
はい
Dấu hiệu, cảm giác □ 生
い
きがい Mục đích sống, lẽ sống
□ 口
こう
実
じつ
Lấy cớ □ 動
どう
機
き
Động cơ, lý do □ 限
げん
度
ど
Mức độ
□ 限
げん
界
かい
Giới hạn, ranh giới □ 手
て
当
あ
て
- Phụ cấp,
- (chữa trị) xử lý
vết thương
□ 基
き
礎
そ
Cơ bản
□ 基
き
準
じゅん
Tiêu chí chuẩn □ 標
ひょう
準
じゅん
Tiêu chuẩn □ 書
か
き手
て
Người viết
□ 台
だい
無
な
し Công cốc,
vô nghĩa, vô ích □ 売
う
り上
あ
げ Doanh thu, doanh số □ 好
す
き嫌
きら
い Kén chọn, kén ăn
□ 対
たい
策
さく Đối sách, biện pháp
đối phó □ 宝
たから
くじ Xổ số □ 心
こころ
当
あ
たり Chút kí ức về ~
□ 行
ゆ
き帰
かえ
り Đi lẫn về □ 念
ねん
のため Để chắc chắn □ 寝
ね
つき Đi vào giấc ngủ
□ 温
ぬく
もり Ấm áp □ 能
のう
率
りつ
Hiệu quả, năng suất □ 性
せい
能
のう Tính năng,
hiệu suất
□ 誇
ほこ
り Niềm tự hào □ 手
て
間
ま
Thời gian, công sức □ でこぼこ Lồi lõm
□ 傾
けい
向
こう
Khuynh hướng □ 方
ほう
針
しん Phương châm,
chính sách □ 制
せい
度
ど
Chế độ, hệ thống
□ 状
じょう
況
きょう Trạng thái, tình trạng,
tình hình □ 形
けい
式
しき
Hình thức, định dạng □ 頂
ちょう
点
てん Đỉnh, điểm, đứng đầu,
đứng top
□ 予
よ
備
び
Dự bị, dự trữ □ 物
ぶっ
資
し
Vật tư □ 用
よう
途
と Công dụng,
tiện ích, hữu dụng
□ 分
ぶん
野
や
Lĩnh vực □ 需
じゅ
要
よう
Nhu cầu □ 周
しゅう
辺
へん
Xung quanh
□ 現
げん
場
ば Hiện trường,
công trường
□ 行
ゆく
方
え
Tung tích, nơi ở □ 欠
けっ
陥
かん
 Khuyết điểm, hỏng
□ 災
さい
難
なん Tai nạn, thiên tai,
khốn khổ □ 場
ば - Địa điểm/ Bối cảnh
- Trường hợp □ 元
もと
Nguyên, ban đầu
□ 跡
あと Dấu vết □ 境
さかい
Biên giới, ngăn cách □ 端
はし - Cạnh bên
- Điểm đầu, điểm cuối
□ 脇
わき
Hông, nách □ 運
うん
Số, vận mệnh □ 敵
てき
Kẻ thù
□ 他
ほか Người (khác),
ngoài ra
□ 者
もの
Người, kẻ □ 勘
かん
Trực giác, linh cảm
□ 説
せつ
Thuyết □ 差
さ Sai khác, khác biệt,
chênh lệch □ 間
ま Thời gian, thời điểm,
phòng
□ 針
はり
Kim □ 栓
せん
Nút, nắp □ 空
から
Trống rỗng
□ 便
びん Thư, xe thư
Chuyến bay □ 便
べん
Thuận tiện □ 券
けん
Vé
□ 表
ひょう
Bảng biểu □ 分
ぶん
Phần, lượng □ 筋
すじ - Cốt truyện, nguồn
- Gân
□ 粒
つぶ
Hạt, viên □ 得
とく
Lợi ích, lãi □ 損
そん
Lỗ, tổn thất
□ 輪
わ
Vòng tròn, vòng □ 害
がい
Thiệt hại, tổn hại □ 品
ひん - Hàng hóa
- Phẩm cách/ Phẩm giá
□ 騒
そう
々
ぞう
しい Ồn ào, sôi nổi □ 慌
あわ
ただしい Vội vã, cuống cuồng □ そそっかしい Cẩu thả
□ ばかばかしい Tào lao, nhảm nhí,
vớ vẩn □ ずうずうしい Mặt dày, vô liêm sỉ,
không biết xấu hổ □ 憎
にく
らしい Đáng ghét, ganh tị
□ 憎
にく
い Căm thù, ghét □ ずるい
- Không trung thực,
xảo quyệt
- Không công bằng
□ 険
けわ
しい
- Nghiêm khắc,
hung dữ
- Hiểm trở
□ 面
めん
倒
どう
くさい Phiền toái, rắc rối,
khó chịu □ しつこい - Cố chấp, lằng nhằng
- Đậm (vị, màu, mùi)
□ くどい
- Dài dòng, lắm lời,
lòe loẹt
- Đậm (vị, màu, mùi)
□ 煙
けむ
い Khói mù mịt □ きつい - Khó khăn, mệt, vất vả
- Nghiêm khắc □ 緩
ゆる
い - Lỏng, rộng
- Thoai thoải (dốc)
□ 鈍
にぶ
い Cùn, đần độn, kém □ 鋭
するど
い - Nhọn, sắc
- Sắc sảo □ 惜
お
しい Đáng tiếc, yêu quý,
quý trọng
□ 思
おも
いがけない Không ngờ đến □ 何
なに
気
げ
ない Ngẫu nhiên, tình cờ,
không cố ý □ だらしない
- Không gọn gàng,
luộm thuộm
- Vô kỉ luật
□ とんでもない
- Ngoài sức tưởng tượng/
Lố bịch, vớ vẩn, nhảm nhí
- Không có gì đâu
□ くだらない Vô giá trị, vô nghĩa □ 仕
し
方
かた
（が） ない Vô phương, bó tay
□ やむを得
え
ない Không tránh khỏi,
bất đắc dĩ □ 申
もう
し訳
わけ
ない Xin lỗi □ 恋
こい
しい Nhớ
□ 懐
なつ
かしい Nhớ, hoài niệm
Thân thuộc, thân quen □ 有
あり
難
がた
い Cảm ơn □ めでたい Đáng mừng,
tốt lành
□ 幼
おさな
い Non nớt, bé, ngây thơ □ 心
こころ
細
ぼそ
い Bất an □ 荒
あら
い・粗
あら
い
- Bạo lực, khốc liệt,
hung tợn
- Thô, qua loa, sơ sài
□ 怪
あや
しい Đáng nghi, nghi ngờ,
không chắc chắn □ 偉
えら
い Vĩ đại, chức cao □ 快
こころよ
い Sẵn lòng, vui vẻ
□ 等
ひと
しい Bằng nhau, giống nhau
□ 深
しん
刻
こく
な Nghiêm trọng □ 気
き
楽
らく
な Thoải mái, nhàn hạ □ 安
あん
易
い
な Dễ dàng
□ 強
つよ
気
き
な Tự tin, mạnh mẽ □ 頑
がん
固
こ
な Bảo thủ, cứng đầu □ 強
ごう
引
いん
な Cưỡng bức,
bắt buộc, bảo thủ
□ 勝
かっ
手
て
な Độc đoán, ích kỷ □ 過
か
剰
じょう
な Vượt quá, dư thừa □ 重
じゅう
大
たい
な Nghiêm trọng,
quan trọng
□ でたらめな Bừa bãi, vớ vẩn,
nhảm nhí □ 邪
じゃ
魔
ま
な Vướng víu, làm phiền □ かわいそうな Tội nghiệp,
đáng thương
□ 気の毒
どく
な Đáng tiếc,
đáng thương □ 幸
さいわ
いな May, hân hạnh □ 上
じょう
等
とう
な Xịn, thượng hạng
□ 上
じょう
品
ひん
な Thanh lịch,
quý phái □ ぜいたくな - Xa hoa
- Dùng nhiều □ 豪
ごう
華
か
な Xa xỉ, hoành tráng
□ 高
こう
級
きゅう
な Cao cấp □ 高
こう
価
か
な Đắt □ 手
て
ごろな Hợp lý, phù hợp
□ 合
ごう
理
り
的
てき
な Hợp lý, logic □ 適
てき
度
ど
な Thích hợp, vừa phải □ 高
こう
度
ど
な Cao độ, cấp cao
□ 器
き
用
よう
な Khéo léo, tinh xảo □ 手
て
軽
がる
な Nhẹ nhàng, đơn giản □ 活
かっ
発
ぱつ
な Hoạt bát
□ 奇
き
妙
みょう
な Kỳ lạ, kỳ dị □ 妙
みょう
な Lạ thường □ 異
い
常
じょう
な Bất thường, dị thường
□ 新
あら
たな Mới, được làm mới □ 慎
しん
重
ちょう
な Cẩn thận, cẩn trọng □ 穏
おだ
やかな Điềm tĩnh, yên lặng
□ 誠
せい
実
じつ
な Thật thà □ 謙
けん
虚
きょ
な Khiêm tốn □ 素
す
直
なお
な Chân thành, ngoan
□ 率
そっ
直
ちょく
な Trực tính, thẳng thắn □ 真
しん
剣
けん
な Nghiêm túc,
nghiêm trang □ 正
せい
式
しき
な Chính thức/
Trang trọng
□ 透
とう
明
めい
な Trong suốt,
trong trẻo □ さわやかな Sảng khoái □ 単
たん
純
じゅん
Đơn giản, đơn thuần
□ 純
じゅん
粋
すい
な - Tinh khiết
- Trong sáng
□ 貴
き
重
ちょう
な Quý giá □ 偉
い
大
だい
な Vĩ đại
□ 独
どく
特
とく
な Độc nhất, đặc biệt □ 特
とく
殊
しゅ
な Đặc trưng, riêng biệt □ 快
かい
適
てき
な Dễ chịu,
sảng khoái, thoải mái
□ 順
じゅん
調
ちょ
な Thuận lợi □ 主
おも
な Chính, chủ yếu □ 主
しゅ
要
よう
な Chủ chốt, quan trọng
□ 明
あき
らかな Rõ ràng, hiển nhiên □ あいまいな Mơ hồ, không rõ ràng □ 的
てき
確
かく
な Chính xác, xác đáng
□ 確
かく
実
じつ
な Chắc chắn,
đáng tin cậy □ 抽
ちゅう
象
しょう
的
てき
な Trừu tượng □ 公
こう
平
へい
な Công bằng
□ 次
し
第
だい
に Dần dần,
từng chút một □ 徐
じょ
々
じょ
に Dần dần, từng chút □ ほぼ Gần như
□ 相
そう
当
とう
Khá, tương đối □ たちまち Ngay lập tức,
đột nhiên □ 一
いっ
層
そう
Hơn hẳn, thêm nữa
□ 一
いち
段
だん
と Hơn hẳn □ より Hơn, thêm nữa □ まもなく Sắp, chẳng bao lâu
□ そのうち(に) Chẳng mấy chốc □ やがて Chẳng mấy mà,
hầu hết, cuối cùng □ 今
こん
度
ど
Lần tới, lần này
□ 今
こん
後
ご Từ nay về sau,
trong tương lai □ 後
のち
(に) Sau đó, kể từ đó □ ようやく Cuối cùng
□ 再
ふたた
び Lại, lại một lần nữa □ 先
さき
ほど Vừa mới đây, lúc nãy □ とっくに Lâu rồi,
một thời gian trước
□ 当
とう
時
じ
Lúc đó, khi ấy □ 一
いち
時
じ
Giây lát, tạm thời □ いずれ Một lúc nào đó
□ 常
つね
に Luôn luôn,
lúc nào cũng □ 絶
た
えず Liên tục,
không ngừng □ しばしば Hay, thường xuyên,
luôn luôn
□ たびたび Thường xuyên □ しょっちゅう Thường xuyên
(văn nói) □ 至
し
急
きゅう
 Khẩn cấp,
ngay lập tức
□ 直
ただ
ちに Ngay lập tức
(cách nói cứng) □ 早
さっ
速
そく Nhanh chóng, không
chần chờ gì nữa □ いきなり Bất ngờ, đột nhiên
□ たまに Thi thoảng, đôi khi □ めったに Hiếm khi □ すでに Đã rồi, sẵn có
□ 事
じ
前
ぜん
に Trước, từ trước □ 当
とう
日
じつ
Ngày đó, hôm đó
□ 割
わり
と・
 割
わり
合
あい Tương đối
□ 多
た
少
しょう Một chút, ít nhiều,
phần nào □ 何
なに
もかも Toàn bộ, mọi thứ □ たっぷり Đủ, nhiều, dư giả
□ さて Và sau đây, thế thì, giờ
thì (để chuyển chủ đề) □ では Được, vậy thì □ だが Nhưng, tuy nhiên
□ ところが Nhưng (diễn tả 1 việc
diễn ra ngoài dự tính) □ ところで Nhân tiện □ 従
したが
って Vì thế, do đó
□ しかも Bên cạnh đó,
hơn nữa □ すると Ngay sau đó □ だって Bởi vì
□ なぜなら Vì, bởi vì □ そう言
い
えば Nhắc mới nhớ □ ようするに Tóm lại là
□ すなわち Có nghĩa là, chính là,
nói cách khác □ あるいは Hoặc □ うろうろ Lảng vảng, loanh qua
loanh quanh
□のろのろ Chậm rãi,
chậm như sên □ ふらふら
- Choáng váng, lảo đảo
- Không biết đường nào
mà lần
□ はらはら Nóng ruột, lo lắng,
lả tả (rơi)
□ かんかん Nổi giận, nóng nảy
□ にやにや・
　にやりと
Cười nhếch mép,
cười đểu
□ どきどき・
　どきりと
Hồi hộp
□ びしょ・
 びっしょり Ướt sũng □ どうにか - Bằng cách nào đó
- Cách này hay cách khác □ どうにも Chẳng thể làm gì
□ 何となく Không có mục đích,
không hiểu sao □ 何だか Chả hiểu sao □ 何とか Điều gì đó, bằng cách
nào đó
□ 何とも Không… một chút nào □ さっぱり
- Hoàn toàn (~ không)
- Sảng khoái, thoải mái
- Vị mát
□ すっきり - Sảng khoái, dễ chịu
- Đơn giản, gọn gàng
□ ぎっしり Lèn chặt, đầy chặt,
kín lịch □ あっさり - Vị nhạt, thanh đạm
- Dễ dàng, nhanh chóng □ こっそり Bí mật, lén lút
□ ぼんやり
- Lờ mờ, mờ ảo,
không rõ
- Không tập trung
□ せっせと Siêng năng, cần cù □ ばったり Đột nhiên, đột ngột,
tình cờ
□ さっさと Nhanh chóng □ さっと Nhanh,
đột ngột □ すっと
- (Đứng) thẳng dậy,
phắt dậy
- Khoan khoái, sảng khoái
□ どっと
- (Cười) phá lên
- Cùng một lúc,
bất chợt ùn tới
□ ざっと Khoảng/ Nháp/ Qua □ ふと Đột nhiên, bất chợt
□ わざと Cố ý, cố tình □ わざわざ Cất công □ せっかく Đã mất công,
chẳng mấy khi
□ とにかく Dù sao,
Dù thế nào □ あいにく Đáng tiếc;
không may □ 実
じつ
に Thực sự là, vô cùng,
quả thực...
□ 思
おも
い切
き
り Hết sức, hết cỡ □ さすが Quả là, như dự đoán,
thật đúng là □ 案
あん
の定
じょう Đúng như dự đoán,
quả nhiên
□ いよいよ Cuối cùng, đã đến lúc,
càng ngày càng □ ずらりと Đầy dãy, hàng loạt,
một loạt
□ しんと・
 しいんと
Yên lặng, lặng lẽ,
im phăng phắc
□ ちゃんと Nghiêm túc,
cẩn thận □ 続
ぞく
々
ぞく Hết cái này đến cái kia,
người này đến người khác □ じかに Trực tiếp
□ 一
いち
度
ど
に Một lần, cùng lúc □ 一
いっ
斉
せい
に Cùng lúc, đồng loạt □ 共
とも
に Cùng với
□ 相
そう
互
ご
に Lẫn nhau, cùng nhau □ せめて Ít nhất, tối thiểu là □ せいぜい Tối đa, nhiều nhất có thể
□ どうせ Dù cho,
đằng nào thì □ いまだに Vẫn chưa □ ついでに Nhân tiện
□ 一
ひと
人
り
一
ひと
人
り Từng người một,
lần lượt □ いちいち Từng thứ một, chi tiết,
mọi thứ □ どうか Làm ơn
□できれば・
 できたら
Nếu có thể □ とりあえず Đầu tiên, tạm thời □ 万
まん
一
いち
・
 万がいち
Nhỡ đâu,
trường hợp xấu
□ かえって Ngược lại, ai ngờ,
ai dè...
□ 必ずしも ～
　ない
Không hẳn,
không cần thiết □ 単
たん
に Chỉ, đơn giản
□ たいして～ない Không ~ lắm □ 恐
おそ
らく Có lẽ □ むしろ Thay vào đó, ngược lại,
đúng ra thì...
□ 果
は
たして Quả nhiên,
liệu rằng □ 所
ところ
々
どころ
Đây đó □ 偶
ぐう
然
ぜん
Ngẫu nhiên, tình cờ
□ たまたま - Thỉnh thoảng
- Ngẫu nhiên, ăn may □ 生
い
き生
い
き Sinh động, đầy sức sống,
hăng hái □ ある - Có
- Một số
□ あらゆる Tất cả □ 元
もと
々
もと
Ban đầu, vốn dĩ □ 本
ほん
来
らい Từ đầu, nguyên bản,
vốn dĩ
□ たいした Quan trọng, to lớn □ いわゆる Cái được gọi là,
nói nôm na là □ 実
じっ
際
さい
 Thực tế, thực sự
□ 同
どう
様
よう
Giống như
□ 聞
き
き出
だ
す Chất vấn, hỏi ra □ 連
つ
れ出
だ
す Dẫn ra ngoài □ 投
な
げ出
だ
す Ném đi, từ bỏ, ngồi gác
chéo chân
□ 放
ほう
り出
だ
す Buông bỏ, quẳng ra □ 持
も
ち出
だ
す
- Mang ra ngoài
- Mang một vấn đề, chủ đề
ra nói
□ 追
お
い出
だ
す Đuổi cổ, đuổi đi
□ 引
ひ
っ張
ぱ
り出
だ
す Lôi ra, bới móc ra □ 見
み
つけ出
だ
す Tìm ra, tìm thấy □ 探
さが
し出
だ
す Tìm thấy được
□ 書
か
き出
だ
す Viết ra □ 貸
か
し出
だ
す Cho mượn □ 逃
に
げ出
だ
す Bỏ trốn, chạy trốn
□ 飛
と
び込
こ
む Nhảy vào, lao vào □ 駆
か
け込
こ
む Chạy lao vào □ 詰
つ
め込
こ
む Nhét vào, nhồi nhét
□ 飲
の
み込
こ
む - Hiểu/ Thành thục
- Nuốt vào □ 書
か
き込
こ
む Viết vào, nhập vào □ 巻
ま
き込
こ
む - Cuộn vào
- Dính líu
□ 呼
よ
び込
こ
む Mời gọi, lôi kéo,
thu hút □ 座
すわ
り込
こ
む Ngồi bệt xuống □ 寝
ね
込
こ
む Ngủ say, ngủ li bì,
nằm liệt giường
□ 泊
と
まり込
こ
む Trọ lại, ở lại □ 住
す
み込
こ
む Chuyển vào sống □ 割
わ
り込
こ
む Chen vào; xen ngang
□ 差
さ
し込
こ
む - (ánh sáng) Chiếu vào
- Cắm vào □ 染
し
み込
こ
む Thấm, ngấm □ 引
ひ
っ込
こ
む Co lại, lui về
□ 引
ひ
き込
こ
む Lôi kéo, dẫn vào □ 運
はこ
び込
こ
む Mang vào, đem vào □ 注
そそ
ぎ込
こ
む Đổ vào trong
□ 追
お
い込
こ
む Lùa vào, dồn vào □ 話
はな
し込
こ
む Say sưa nói chuyện □ 黙
だま
り込
こ
む Giữ im lặng
□ 打
う
ち込
こ
む
- Nhập vào, gõ
- Cống hiến hết mình ~
- Tập trung, đắm chìm
□ 煮
に
込
こ
む Nấu; ninh □ 売
う
り込
こ
む Tiếp thị, mời gọi
□ 頼
たの
み込
こ
む Nhờ vả;
khẩn khoản xin □ 教
おし
え込
こ
む Dạy, huấn luyện □ 飛
と
び上
あ
がる - Nhảy lên
- Vượt cấp
□ 浮
う
かび上がる Nổi bật lên □ 舞
ま
い上
あ
がる Cuộn lên, bay lên,
phấn khích □ 出
で
来
き
上
あ
がる Được hoàn thành;
làm xong
□ 書
か
き上
あ
げる Viết xong, hoàn thành □ 縮
ちぢ
み上
あ
がる Co rúm lại □ 干
ひ
上
あ
がる Khô, cạn
□ 立
た
ち上
あ
がる Đứng dậy; đứng lên □ 盛
も
り上
あ
がる Hào hứng, sôi nổi □ 沸
わ
き上
あ
がる - Sôi lên
- Dâng trào
□ 晴
は
れ上がる Nắng lên, sáng sủa ~ □ 震
ふる
え上がる Run lên cầm cập;
run bắn lên □ 燃
も
え上がる Bốc cháy
□ 積
つ
み上げる Chất đống, chồng lên □ 打
う
ち上
あ
げる Phóng lên, bắn,
báo cáo □ 読
よ
み上
あ
げる Đọc lên
□ 数
かぞ
え上げる Liệt kê □ 持
も
ち上
あ
げる Nhấc lên, nâng lên □ 見
み
上
あ
げる - Ngưỡng mộ
- Nhìn lên
□ 立
た
ち上
あ
げる Khởi động (máy tính),
bắt đầu □ 切
き
り上
あ
げる - Kết thúc
- Làm tròn
□ 磨
みが
き上
あ
げる Đánh bóng, mài giũa
□ 鍛
きた
え上げる Rèn luyện, rèn giũa □ 育
そだ
て上げる Nuôi lớn, nuôi dưỡng □ 繰
く
り上げる Sớm hơn lịch trình
□ 考
かんが
え直
なお
す Xem lại, suy nghĩ lại □ 思
おも
い直
なお
す Đổi ý □ 聞
き
き直
なお
す Nghe lại, hỏi lại
□ やり直
なお
す Làm lại □ かけ直す Gọi lại □ 出
で
直
なお
す Ra ngoài lần nữa/
Làm lại từ đầu
□ 持
も
ち直
なお
す - Đổi tay xách
- Chuyển biến tốt □ 話
はな
し合
あ
う Bàn bạc, thảo luận □ 言
い
い合
あ
う Tranh luận, cãi cọ
□ 語
かた
り合う Tâm sự, hàn huyên □ 分
わ
け合う Chia sẻ □ 出
だ
し合
あ
う Cùng đóng góp;
chia sẻ chung
□ 見
み
つめ合う Nhìn chằm chằm nhau □ 向
む
かい合う Đối diện với nhau □ 助
たす
け合う Giúp dỡ lẫn nhau
□詰
つめ
め合
あ
わせる Đóng gói,
đóng hộp □ 重
かさ
ね合
あ
わせる Chồng lên □ 問
と
い合
あ
わせる Hỏi đáp, tư vấn
(không trực tiếp)
□ 照
て
らし合
あ
わせる So sánh,
đối chiếu □ 申
もう
し合
あ
わせる - Sắp đặt
- Thống nhất □ 誘
さそ
い合
あ
わせる Rủ nhau
□ 隣
とな
り合
あ
わせる Ở bên cạnh □ 組
く
み合わせる
- Kết hợp;
- Liên kết lại,
- Lắp ghép
□ 居
い
合
あ
わせる Tình cờ gặp
□ 乗
の
り合
あ
わせる Đi cùng chuyến □ 持
も
ち合わせる Có mang sẵn trong
người 
□ アクセント - Trọng âm
- Điểm nhấn □ アドレス Địa chỉ □ アンコール Biểu diễn lại,
hát thêm
□ アンテナ Ăng ten □ アリバイ Chứng cứ
ngoại phạm □ アルコール Cồn, đồ có cồn
□ アルファベット Bảng chữ cái □ イラスト Minh họa □ インテリア - Nội thất
- Trang trí
□ インフォメー　
　ション
Thông tin □ インフレ Lạm phát □ ウエスト Eo, vòng eo
□ ウイークデー Ngày trong tuần □ エコノミー
- Nền kinh tế
- Hạng thường,
hạng phổ thông
□ エコロジー Hệ sinh thái
□ エラー Lỗi □ エピソード Câu chuyện, tập,
chương □ オーバー Quá
□ オープン Mở, mở cửa,
khai trương
□ オリエンテー　
　ション
Buổi định hướng,
giới thiệu □ カウンター Quầy
□ カウンセリング Tư vấn,
khuyến cáo □ カット Cắt bớt, giảm bớt
□ カルチャー　　
　ショック
Shock văn hóa
□ カロリー Calo □ カーブ Khúc cua, cong □ カリキュラム Giáo án
□ カバー - Bao che/ Che phủ
- Bù cho □ キー Chìa khóa □ キャラクター Nhân vật, tính cách
□ キャプテン Đội trưởng □ キャンパス - Khuôn viên
- Phân hiệu □ キャッチ Bắt
□ キャリア Sự nghiệp;
kinh nghiệm □ キャンセル Hủy bỏ □ キャッシュ Tiền mặt
□ クレーム Phàn nàn,
phản đối □ ケース - Trường hợp
- Bao, hộp □ コード Dây (điện)
□コーチ Huấn luyện viên □ コース Khóa học, quá trình,
con đường □ コーナー Góc, phần, mục
□ コラム Chuyên mục □コンクリート Bê tông □ コントロール Kiểm soát,
điều khiển
□ サイレン Còi □ サイン Chữ kí, dấu hiệu □ サークル Nhóm, câu lạc bộ
□ サービス Dịch vụ, hỗ trợ,
tặng kèm □ サンプル Hàng mẫu, vật mẫu □ システム Hệ thống
□ シーズン Mùa; kỳ □ シリーズ Loạt, chuỗi, series □ スター Ngôi sao nổi tiếng
□ スタイル Kiểu cách,
phong cách □ スペース Khoảng trống, chỗ □ ストップ Dừng lại
□ センター Trung tâm □ センス Giác quan,
cảm nhận □ トップ Đầu bảng
□ トラブル Rắc rối □ フリー Tự do;
miễn phí □ マーク Đánh dấu
□ マスター
Bậc thầy, giỏi,
thành thạo □ メーター Đồng hồ đo □ メーカー Công ty chế tạo, nhà
sản xuất, nhà máy
□ メディア Truyền thông □ モニター - Màn hình
- Theo dõi, giám sát □ モデル Mẫu, đồ mẫu,
người mẫu
□ ユニークな Độc nhất,
đặc biệt □ リハビリ Phục hồi chức năng □ リード Dẫn đầu, dẫn trước
□ リズム Nhịp điệu,
âm tiết □ ルーズな
- Luộm thuộm
- Không đúng giờ
- Lỏng lẻo
□ レクリエー
　ション
Hoạt động giải trí
□ レッスン Bài học □ レース Cuộc đua □ レジャー Nghỉ ngơi, giải trí
□ レギュラー
- Phổ thông
- Chính thức
- Đều đặn
□ ロマンチックな Lãng mạn □ ガイド Hướng dẫn viên
□ ゴール Đạt thành tích,
ghi bàn □ ダイヤ - Lịch trình
- Kim cương
□ ダム Đập
□ デコレーション Trang trí □ デモ Biểu tình,
phản đối □ ビジネス Kinh doanh
□ ブーム Bùng nổ,
thịnh hành □ ベテラン Chuyên gia,
có kinh nghiệm □ ベスト Tốt nhất
□ パターン Kiểu, mẫu,
họa tiết □ パス Qua, đỗ, bỏ qua □ プラン Kế hoạch
□プレシャー Áp lực □ プログラム Chương trình □ ペア Cặp
□ ポイント Điểm, mấu chốt
□ 改
かい
正
せい Sự thay đổi;
Sự chỉnh sửa □ 改
かい
定
てい
Sửa đổi □ 改
かい
修
しゅう Cải tiến; nâng cấp;
sự cải tạo
□ 改
かい
革
かく
Cải cách □ 改
かい
善
ぜん
Sự cải thiện □ 改
かい
良
りょう Sự cải thiện,
Cải tiến
□ 開
かい
業
ぎょう Bắt đầu kinh
doanh, khai trương □ 開
かい
発
はつ
Sự phát triển □ 開
かい
店
てん
Sự mở cửa hàng
□ 開
かい
催
さい Sự tổ chức;
tổ chức □ 開
かい
放
ほう Sự mở cửa;
sự tự do hoá □ 閉
へい
鎖
さ
 Sự phong bế;
Sự phong tỏa
□ 密
みっ
閉
ぺい Kín mít/
Niêm phong □ 増
ぞう
税
ぜい
Sự tăng thuế □ 増
ぞう
大
だい Sự mở rộng;
Sự tăng thêm
□ 増
ぞう
員
いん Tăng số lượng
người
□ 増
ぞう
量
りょう
Sự tăng về lượng □ 減
げん
量
りょう Giảm cân; giảm trọng
lượng, hao hụt
□ 減
げん
点
てん
Giảm điểm số □ 減
げん
退
たい Sự giảm sút,
sự suy yếu □ 一
いち
流
りゅう Hạng nhất; hàng đầu;
cao cấp
□ 一
いっ
定
てい Cố định;
nhất định □ 一
いっ
致
ち Sự nhất trí; sự giống
nhau; sự thống nhất □ 一
いっ
方
ぽう Một mặt,
mặt khác
□ 一
いち
人
にん
前
まえ Người trưởng thành,
khẩu phần một người
"""

def split_line_japanese_meaning(line):
    # Regex bắt phần đầu gồm Kanji/Hiragana/Katakana/Chữ kéo dài âm Katakana
    m = re.match(r'^([\u4E00-\u9FFF\u3040-\u309F\u30A0-\u30FFー]+)\s*(.*)$', line)
    if m:
        return m.group(1), m.group(2).strip()
    else:
        # Nếu dòng không có ký tự Nhật nào thì coi toàn bộ là nghĩa
        return '', line.strip()

items = re.split(r'□\s*', raw_text)
if items[0].strip() == '':
    items = items[1:]

data = []

for i, item in enumerate(items):
    lines = [line.strip() for line in item.strip().split('\n') if line.strip() != '']
    kanji_parts = []
    nghia_parts = []

    for line in lines:
        kanji_part, nghia_part = split_line_japanese_meaning(line)
        if kanji_part:
            kanji_parts.append(kanji_part)
        if nghia_part:
            nghia_parts.append(nghia_part)

    kanji = ''.join(kanji_parts)
    nghia = ' '.join(nghia_parts)

    data.append({
        "id": i+1,
        "kanji": kanji,
        "nghia": nghia
    })
def process_entry(entry):
    text = entry["kanji"]
    nghia = entry["nghia"]
    result = {"id": entry["id"], "nghia": nghia}

    # Trường hợp từ đã sạch (toàn Katakana hoặc toàn Kanji không có Furigana)
    if re.fullmatch(r'[\u30A0-\u30FFー]+', text) or re.fullmatch(r'[\u4E00-\u9FFF]+', text):
        result["kanji"] = text
        result["reading"] = text  # với Katakana thì giữ nguyên
        return result

    # Trường hợp đã đúng định dạng (như 見直す), không có Furigana
    if not re.search(r'[\u3040-\u309F]', text):
        result["kanji"] = text
        return result

    # Trường hợp có nhiều cặp Kanji + Hiragana
    matches = list(re.finditer(r'([\u4E00-\u9FFF]+)([\u3040-\u309F]+)', text))

    # Nếu có đúng 1 hoặc 2 cặp → có thể là từ ghép
    if len(matches) == 1:
        kanji = matches[0].group(1)
        reading = matches[0].group(2)
        result["kanji"] = kanji
        result["reading"] = reading
    elif len(matches) == 2:
        kanji = "".join(m.group(1) for m in matches)
        reading = "".join(m.group(2) for m in matches)
        result["kanji"] = kanji
        result["reading"] = reading
    else:
        # Trường hợp nhiều từ đồng âm/dạng phức tạp → tạo variants
        result["kanji_raw"] = text
        variants = []
        for m in matches:
            k = m.group(1)
            r = m.group(2)
            variants.append({"kanji": k + r, "reading": r})
        result["variants"] = variants

    return result

with open('kanji_data1.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

cleaned = [process_entry(entry) for entry in data]
with open("clear_data.json", 'w', encoding='utf-8') as f:
        json.dump(cleaned, f, ensure_ascii=False, indent=2)