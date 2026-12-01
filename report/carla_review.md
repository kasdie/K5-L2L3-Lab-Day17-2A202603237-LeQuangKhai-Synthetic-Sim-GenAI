# Report review lô ảnh CARLA

Đối chiếu S-01 trong [SCENARIO.md](../SCENARIO.md), RGB gốc và [nhãn chuẩn](../labels_carla/README.md). Không dùng `road/qc/v1.json`. Các nhận xét hình học là quan sát từ ảnh, không thay thế log mô phỏng. Khoảng cách 10–12 m, seed, FOV và thông số thời tiết không thể xác nhận chỉ bằng RGB.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- **Hiện trạng:** Đường rộng trước khối nhà đỏ; xe buýt ngang đường, người ở nửa phải thân xe. Trời tối nhưng mặt đường sáng đều, không thấy rõ hạt mưa; bánh xe trông lơ lửng. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Mask người tách khỏi thân xe, box ôm đầu tới chân; mask bus bao cả vùng cửa kính. Không thấy xe con đủ rõ để kết luận thiếu nhãn. Nhãn có phần nhìn thấy: `bus#1` 579×242 px, visibility=0.986; `person#3` 42×128 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Cho xe ổn định vật lý trước chụp; thử mưa 65, wetness 80 và người xuất hiện từ mép xe thay vì giữa thân.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- **Hiện trạng:** Cây bên trái che một phần mái/cửa sổ xe buýt; người sát đầu xe bên phải. Đường có phản sáng dưới đèn, nhưng xe chắn cả đường và vỉa hè. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Mask bus loại vùng cây che; người hiện đầy đủ, không phải ca người bị xe buýt che. Nhãn có phần nhìn thấy: `bus#1` 659×271 px, visibility=0.938; `person#3` 48×145 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Dời bus khỏi vỉa hè, lấy thêm frame người còn khuất 25–60% sau đầu xe; giữ cây làm vật che phụ.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- **Hiện trạng:** Giao lộ thoáng với cột đèn; người gần giữa ảnh trước thân bus. Nền ít phương tiện, mưa khó nhận ra, bánh bus có khoảng hở với mặt đường. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Box người nhỏ hơn các ảnh cận nhưng còn đủ hình dáng; mask và box bám phần nhìn thấy. Nhãn có phần nhìn thấy: `bus#1` 569×240 px, visibility=0.987; `person#3` 40×120 px, visibility=0.999. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Đổi khoảng cách bus 8/12/18 m, thêm xe cắt ngang ở giao lộ và sửa độ cao spawn.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- **Hiện trạng:** Cây ở tiền cảnh trái, người gần bánh sau; xe đỏ ở đường nhánh phải. Có phản chiếu đèn trên đường, số vật thể nhìn thấy vẫn ít. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Cây làm bus bị che; xe đỏ bên phải có mask/box riêng đúng lớp car, không nhầm với đèn phản chiếu. Nhãn có phần nhìn thấy: `bus#1` 533×230 px, visibility=0.926; `person#3` 44×123 px, visibility=1.000; `car#16` 129×39 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Giữ xe đỏ làm giao thông nền; đổi thời điểm người đi qua cây và tăng đa dạng hướng xe nhánh.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- **Hiện trạng:** Bus rất lớn, gần mép trái; người giữa đường, chậu cây bên phải. Bánh bus trông rời mặt đất; có một dải vật thể rất mỏng dưới gầm. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** car#4 chỉ 77×5 px, visibility 0.012: bỏ khỏi tập detection thông thường; bus và người vẫn dùng được sau QC hình học. Nhãn có phần nhìn thấy: `bus#1` 713×316 px, visibility=0.987; `person#3` 46×156 px, visibility=0.999; `car#4` 77×5 px, visibility=0.012. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Hạ xe về mặt đường bằng mô phỏng vật lý; dịch xe con khỏi gầm để lộ ít nhất 20×20 px.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- **Hiện trạng:** Khúc cua cạnh nhà trắng mái đỏ; người phía phải giữa ảnh. Bus cắt ngang làn cong, nền gần như trống, đường tối có phản sáng nhẹ. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Người hiện trọn vẹn với tay/chân tách tương đối rõ; nhãn không chứng minh có tình huống người bất ngờ ló ra. Nhãn có phần nhìn thấy: `bus#1` 628×255 px, visibility=0.985; `person#3` 44×138 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Đặt bus đỗ dọc lề ở khúc cua, cho người băng từ sau đuôi và lấy nhiều thời điểm.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- **Hiện trạng:** Nhà đỏ bên phải; xe con xanh đậm bị cắt bởi mép trái, người đứng trước bus. Dưới gầm có thêm phần xe bị che. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Giữ car#12 bị cắt mép nhưng vẫn rõ; car#7 chỉ cao 18 px, visibility 0.183 nên lọc theo ngưỡng kích thước. Không kéo box ra phần khuất. Nhãn có phần nhìn thấy: `bus#1` 554×228 px, visibility=0.986; `person#3` 38×119 px, visibility=1.000; `car#7` 82×18 px, visibility=0.183; `car#12` 207×71 px, visibility=0.935. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Dịch camera hoặc xe trái để lấy cả ca trọn xe lẫn truncated; đưa xe sau bus ra cạnh thay vì dưới gầm.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- **Hiện trạng:** Trong hầm sáng đèn, cột lớn bên trái và tường trắng bên phải; người ở trước bánh sau. Đường bóng nhưng hầm không thể hiện trực tiếp mưa ngoài trời. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** car#2 chỉ 38×9 px, visibility 0.031, nên lọc; người không bị cột che trong ảnh này. Box bus có vùng nền vì hình dạng không chữ nhật, không tự động là lỗi. Nhãn có phần nhìn thấy: `bus#1` 606×260 px, visibility=0.986; `car#2` 38×9 px, visibility=0.031; `person#3` 49×138 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Giữ làm ca chuyển miền trong hầm, thêm cặp ảnh cửa hầm/ngoài trời cùng thời tiết và sửa bus chắn ngang.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- **Hiện trạng:** Nhà trắng nhiều cửa sổ bên phải; người phía đầu bus, xe chiếm phần lớn bề ngang. Mặt đường sáng, không có mưa nổi bật và bánh xe trông nổi. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Hai lớp bus/person thấy rõ và có nhãn; các hình ghế/cửa sổ trong bus không đủ cơ sở để coi là người bị bỏ sót. Nhãn có phần nhìn thấy: `bus#1` 614×275 px, visibility=0.988; `person#3` 43×133 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Thay blueprint người, đổi quần áo và hướng đi; chờ bus tiếp đất rồi chụp.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- **Hiện trạng:** Đường cong cạnh bãi cỏ và nhà mái dốc; người gần bánh sau bên trái. Bóng xe lệch trên đường làm cảm giác lơ lửng rõ hơn. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Người vẫn hiện đầy đủ dù tối; không nên gán occlusion chỉ do thiếu sáng. Mask bus theo thân và bánh. Nhãn có phần nhìn thấy: `bus#1` 604×255 px, visibility=0.980; `person#3` 45×129 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Kiểm tra tiếp xúc bánh/mặt đường trên đoạn cong; thêm người ở lề và thay đổi góc bus 0/30/60 độ so với làn.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- **Hiện trạng:** Đoạn đường có tường gạch và cây bên phải; bus nhỏ hơn các ảnh cận, người trước nửa phải. Mặt đường có các mảng phản sáng vuông, vật liệu còn nhân tạo. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Box người đủ rộng/cao để giữ; bus/person có mask riêng, chưa thấy đối tượng rõ ràng nào thiếu nhãn. Nhãn có phần nhìn thấy: `bus#1` 544×239 px, visibility=0.989; `person#3` 38×115 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Đa dạng wetness và puddles, tránh một mẫu mặt đường lặp; thêm giao thông nền ở khoảng xa.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- **Hiện trạng:** Bus lớn gần mép trái trước khu nhà nhiều tầng; người trước bánh sau. Khung cảnh trống và bus nghiêng nhẹ, bánh không có tiếp xúc đường thuyết phục. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Mask người không bị nhập vào bánh bus; box trọn người. Những chi tiết trong cửa kính không đủ rõ để gán person mới. Nhãn có phần nhìn thấy: `bus#1` 680×302 px, visibility=0.978; `person#3` 52×146 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Tăng thời gian ổn định actor, đổi hướng người đi và thêm xe con ở bên phải bus.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- **Hiện trạng:** Bus sát tường đá bên phải, đèn pha tạo đốm sáng mạnh trên tường; người giữa làn, có xe ló ở mép trái bus. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** car#2 chỉ 80×6 px, visibility 0.028 nên lọc; car#17 23×29 px, visibility 0.265 có thể giữ trong tập che khuất, cần xem riêng vì sát ngưỡng. Nhãn có phần nhìn thấy: `bus#1` 533×216 px, visibility=0.989; `car#2` 80×6 px, visibility=0.028; `person#3` 36×113 px, visibility=1.000; `car#17` 23×29 px, visibility=0.265. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Dịch bus xa tường 1–2 m và lấy chuỗi xe trái lộ 25/50/75%; tránh đèn pha chỉ chiếu vào tường.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- **Hiện trạng:** Xe đỏ rõ ở mép phải, người trước nửa trái bus; đường dọc tường có đèn. Ca giao thông nền phong phú hơn ảnh chỉ có bus/person. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** car#14 bị cắt mép phải nhưng phần còn lại rõ, giữ nhãn với truncated; không mở rộng box vượt ảnh. Nhãn có phần nhìn thấy: `bus#1` 615×263 px, visibility=0.987; `person#3` 48×140 px, visibility=1.000; `car#14` 181×59 px, visibility=0.968. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Thêm một frame camera dịch phải để xe đỏ trọn vẹn; tăng rain streaks nhưng giữ tương phản người.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- **Hiện trạng:** Bus ngang đường cạnh tường đá, người sát đầu xe bên phải; bánh sau nằm gần vỉa hè. Đường ướt nhẹ, không có đông xe như mục tiêu bao phủ giao thông. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Người nằm trước bus và visibility gần 1, không phải ca khuất sau đầu xe; mask hai lớp phân biệt được. Nhãn có phần nhìn thấy: `bus#1` 564×230 px, visibility=0.981; `person#3` 38×122 px, visibility=0.999. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Đổi thời điểm người từ sau đầu xe ra trước, lưu cả frame trước khi lộ và khi lộ nửa thân.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- **Hiện trạng:** Ngoài người chính sát đầu bus còn người áo xanh trên vỉa hè phải cạnh ghế/thùng rác; đường phản sáng. Có thêm kiểu người nhưng bus vẫn ngang bất thường. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Hai người có nhãn riêng person#3 và #7; #7 lớn hơn do gần camera, không nên gộp hai box. Nhãn có phần nhìn thấy: `bus#1` 629×271 px, visibility=0.978; `person#3` 48×145 px, visibility=0.999; `person#7` 53×187 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Giữ ca hai người; cho người vỉa hè tiến tới mép đường, thay khoảng cách và trang phục để giảm lặp.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- **Hiện trạng:** Người bước trước bánh sau bên trái, nền tường gạch và cây; bus lớn, đường gần trống. Mặt đường xuất hiện mảng sáng lặp, mưa không rõ. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Box người ôm thân và chân, bus bị người che một phần nhỏ; không thấy cần thêm box cho vùng bóng đổ. Nhãn có phần nhìn thấy: `bus#1` 656×298 px, visibility=0.984; `person#3` 53×148 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Thay vị trí camera và seed giao thông; sửa shader/wetness và kiểm tra tiếp xúc bánh.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- **Hiện trạng:** Bus rất gần, người trước giữa thân, vạch rẽ phải rõ dưới đầu bus. Cây và hàng rào phải tạo nền mới nhưng bố cục bus/người vẫn lặp. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Person 52×163 px đủ lớn, không bị che; box bus rất rộng nên có nhiều nền dưới gầm, hợp lý với rectangle. Nhãn có phần nhìn thấy: `bus#1` 726×292 px, visibility=0.986; `person#3` 52×163 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Cho bus chạy đúng hướng làn rẽ rồi dừng; tạo ca người ở xa thay vì luôn lớn và giữa ảnh.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- **Hiện trạng:** Giao lộ có đèn tín hiệu đỏ và nhà gạch, người nhìn nghiêng rất mảnh. Có phản sáng nhưng hầu như chỉ hai đối tượng chính. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Person chỉ rộng 27 px nhưng cao 126 px: vẫn giữ, đây là tư thế nghiêng chứ không tự động là nhãn lỗi. Nhãn có phần nhìn thấy: `bus#1` 582×237 px, visibility=0.988; `person#3` 27×126 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Thêm tư thế quay lưng/nhìn thẳng và nhóm người, đồng bộ đèn tín hiệu với luồng xe thay vì chỉ nền tĩnh.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- **Hiện trạng:** Dưới cầu cạn với dầm sáng ở phía trên, người gần đầu bus bên phải. Bus trông treo trên mặt đường, vùng có mái che ít thể hiện mưa. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Box người không lẫn cột phía sau; mask bus giữ biên thân xe. Thiếu sáng/che mưa do cầu không đồng nghĩa occlusion của người. Nhãn có phần nhìn thấy: `bus#1` 594×258 px, visibility=0.986; `person#3` 41×128 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Lấy cặp ảnh dưới cầu và ngoài cầu, thêm mưa rõ ở vùng hở; kiểm tra spawn trên địa hình dưới cầu.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- **Hiện trạng:** Giao lộ dưới kết cấu cầu; xe con trái ló một phần sau bus, người trước bánh sau. Đèn xe chiếu lên đường tạo tương phản. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Giữ car#4 129×77 px visibility 0.58 làm ca che khuất; car#2 chỉ 6×2 px visibility 0.001 nên bỏ. Nhãn có phần nhìn thấy: `bus#1` 687×271 px, visibility=0.985; `car#2` 6×2 px, visibility=0.001; `person#3` 54×154 px, visibility=1.000; `car#4` 129×77 px, visibility=0.580. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Dịch xe trái ra thêm để có nhiều mức visibility; bỏ những mảnh nhãn cực nhỏ trước khi huấn luyện.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- **Hiện trạng:** Hầm, cột trái che đuôi bus khá nhiều; người gần đầu xe vẫn hiện đầy đủ. Phần trái bus tối, tường phải sáng đèn. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Bus visibility 0.862 phù hợp bị cột che; mask tránh cột, box vẫn trải trên phần nhìn thấy. Người không bị cột che. Nhãn có phần nhìn thấy: `bus#1` 552×249 px, visibility=0.862; `person#3` 44×137 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Giữ ca bus bị che; đổi đường đi người để có ca chính người bị che rồi xuất hiện, thay mức sáng hầm.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- **Hiện trạng:** Dưới cầu trước nhà đỏ, bus lớn chắn từ làn trái tới vỉa hè phải; người giữa khung hình. Bánh rời đường và môi trường vắng làm cảnh thiếu tự nhiên. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Hai box lớn rõ, mask người tách khỏi bus; không thấy xe con đủ rõ để bổ sung nhãn bằng suy đoán. Nhãn có phần nhìn thấy: `bus#1` 683×282 px, visibility=0.984; `person#3` 49×153 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Cho bus đỗ song song lề, bật vật lý và spawn giao thông đi qua vùng camera thay vì chỉ tăng số actor toàn bản đồ.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- **Hiện trạng:** Cột hầm ở giữa che khoảng một phần ba bus; người tối đứng ở phía trước nền cột. Không nên mô tả người bị cột che hoàn toàn: silhouette vẫn nhìn được. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Bus visibility 0.660 phản ánh che khuất; person visibility 1.0 dù độ tương phản rất thấp. Giữ làm ca thiếu sáng khó, kiểm tra biên chân/tay riêng. Nhãn có phần nhìn thấy: `bus#1` 628×274 px, visibility=0.660; `person#3` 53×150 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Tăng phơi sáng một mức nhỏ hoặc đèn phụ rồi giữ cả cặp tối/sáng; dịch người sang mép cột để tạo che khuất thật.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- **Hiện trạng:** Giao lộ tối với vạch qua đường rõ, người gần đầu bus; xe đỏ ló phía phải. Đây là ca crossing có bối cảnh hợp lý hơn nhiều ảnh giữa làn. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Giữ car#6 57×36 px visibility 0.457; car#2 3×3 px visibility 0.002 bỏ. Người tối nhưng không khuất. Nhãn có phần nhìn thấy: `bus#1` 547×248 px, visibility=0.987; `car#2` 3×3 px, visibility=0.002; `person#3` 33×117 px, visibility=1.000; `car#6` 57×36 px, visibility=0.457. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Giữ vạch qua đường, đỗ bus trước vạch theo hướng làn; tăng mưa và ánh đèn có kiểm soát để không mất người.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- **Hiện trạng:** Dưới cầu có hàng cột kéo dài về trái; người giữa ảnh trước bus, một xe cực xa bên trái. Mảng phản sáng vuông lặp trên đường. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** car#4 visibility 1 nhưng chỉ 9×4 px: vẫn lọc vì quá nhỏ; visibility cao không đảm bảo nhãn hữu ích. Giữ bus/person. Nhãn có phần nhìn thấy: `bus#1` 654×279 px, visibility=0.987; `person#3` 48×146 px, visibility=1.000; `car#4` 9×4 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Đưa xe xa tới gần hơn hoặc tăng độ phân giải có kiểm soát; sửa vật liệu đường và độ cao bus.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- **Hiện trạng:** Không gian rất tối giữa tường/cột trái và tường đá phải; đuôi bus bị khuất, người ở sát vùng đen bên trái. Có phản chiếu đèn dưới chân. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Bus visibility 0.797, mask cắt theo vật che; người visibility 1 nhưng chỉ rộng 29 px và tương phản thấp, giữ trong nhóm khó. Nhãn có phần nhìn thấy: `bus#1` 492×243 px, visibility=0.797; `person#3` 29×131 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Bổ sung camera dịch ngang và cặp phơi sáng; cho người đi ra khỏi bóng tối, giữ nhãn theo phần thấy thay vì nội suy.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- **Hiện trạng:** Bus gần nhà nhiều tầng; người chính sát đầu xe, người thứ hai nhỏ hơn trên vỉa hè phải. Hai người khác vị trí nhưng đường vẫn ít xe. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** person#29 40×92 px đủ giữ và đã có nhãn; person#3 lớn hơn ở gần camera. Không gộp người bên phải vào bus. Nhãn có phần nhìn thấy: `bus#1` 670×274 px, visibility=0.980; `person#3` 53×152 px, visibility=1.000; `person#29` 40×92 px, visibility=0.999. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Thêm tương tác hai người đi ngược chiều và biến thiên thời gian qua đường, giữ khoảng cách an toàn với xe.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- **Hiện trạng:** Giao lộ thoáng, cột đèn trắng sát đầu bus; người trước bánh sau. Trời tối và đường phản sáng, nhưng vẫn không thấy mưa rõ. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** Người và bus có box/mask tương đối sát; cột phía phải là nền, không gán thêm lớp trong ba lớp của bài. Nhãn có phần nhìn thấy: `bus#1` 598×245 px, visibility=0.982; `person#3` 40×131 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Đổi bus sang góc chéo nhỏ và người xuất hiện từ sau cột/đuôi xe, tăng rain 65 và đổi seed để tránh lặp.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- **Hiện trạng:** Bus cạnh tường đá chiếu đèn mạnh, người phía phải giữa ảnh; có dải xe con dưới gầm trái. Nền giống nhiều frame cùng tường. Có bus chắn ngang và người phía trước như S-01; ảnh tĩnh không xác nhận được chuyển động và mức mưa 42 bằng số.
- **Nhận xét nhãn:** car#2 81×11 px visibility 0.094 nên lọc; người 38×117 px giữ. Không coi dải dưới gầm là một xe quan sát rõ. Nhãn có phần nhìn thấy: `bus#1` 539×226 px, visibility=0.985; `car#2` 81×11 px, visibility=0.094; `person#3` 38×117 px, visibility=1.000. Các actor `bbox_xywh=null` không được biến thành box nhìn thấy.
- **Cần cải thiện kịch bản:** Đổi vị trí tuyến đường và cho xe con lộ bên cạnh bus; lấy chuỗi người bị che thay vì chỉ frame đã hiện toàn thân.

## Tổng kết cả lô

### Ba vấn đề lặp lại

1. **Hình học và tiếp xúc mặt đường:** nhiều frame có bánh bus trông lơ lửng; bus thường chắn ngang cả đường/vỉa hè. Đây là dấu hiệu cần kiểm tra transform, collision, physics và thời gian ổn định, chưa đủ bằng chứng kết luận chính xác dòng code nào sai. Không nên để mô hình học khoảng hở dưới bánh như đặc trưng của bus.
2. **Độ phủ tình huống:** cùng bus trắng/xanh và người mặc đồ màu nâu xuất hiện lặp lại. Người chính có visibility 0.999–1.000 trong cả 30 frame, nên lô chưa phủ tốt người chỉ vừa ló ra sau bus. Cột/cây chủ yếu che bus; người tối ở hầm không đồng nghĩa bị che khuất.
3. **Thời tiết và mật độ trong ảnh:** trời tối, đường bóng và phản sáng là rõ; vệt mưa/hạt mưa không nổi bật. Có nhiều mặt đường với mảng phản sáng nhân tạo. Chỉ vài đối tượng hiện trong camera; “tối đa 40 xe, 20 người” là giới hạn toàn cảnh, không phải cam kết từng ảnh phải thấy đủ số lượng đó.

Kiểm tra bằng `scripts/validate_submission.py`: 30 bus, 32 person và 14 car có phần nhìn thấy; 8 box có ít nhất một chiều dưới 20 px, 457 bản ghi actor có box null. Tất cả box khớp biên mask instance và số pixel ghi trong JSON; lớp semantic tại các pixel của từng instance cũng khớp. Đây là kiểm tra tính nhất quán dữ liệu, không phải kết luận mọi hình ảnh đều chân thực.

### Tình huống còn thiếu và quyết định dữ liệu

- Trẻ em/thấp người, áo mưa, ô, người chạy hoặc quay lưng, người bị bus che 25–75%; chưa đủ ca nhiều người và giao thông đông.
- Đêm mưa lớn có nước bắn, glare, giọt trên kính; ngõ hẹp Việt Nam; sương mù/ngược sáng; bus đỗ dọc lề thay vì luôn ngang.
- Giữ mask/box chuẩn của bus và người nhìn rõ. Nhãn có visibility thấp nhưng còn nhận diện được giữ trong nhóm khó; các mảnh car dưới gầm rất mỏng hoặc cực nhỏ nên loại khỏi bộ detection thông thường. Ngưỡng thực hành đề xuất: cả chiều rộng và cao ít nhất khoảng 20 px; báo cáo riêng số nhãn bị lọc, không sửa nhãn gốc của giảng viên.
- Không dùng `bbox=null` làm positive, không vẽ box vào vùng khuất hoàn toàn, không gán bóng đổ/phản chiếu là vật thể. Box chữ nhật chứa nền quanh mask không tự động là lỗi.

### Đề xuất lần chạy tiếp theo

- Chạy thử vài frame và xác nhận bánh tiếp đất trước khi thu lô; lưu transform và camera metadata. Đặt bus đỗ sát lề đúng hướng làn, sau đó thêm biến thể góc 0/30/60/90° và khoảng cách 8/12/18 m.
- Lập ma trận mưa 20/42/65/85, wetness 40/80/100, mặt trời −3/−8/−15°, sương 0/30/60. Đây là **giá trị đề xuất**, chưa phải kết quả chạy. Kiểm tra ảnh xem thời tiết thực sự nhìn thấy và không cháy sáng.
- Cho người đi từ sau bus ra trước, lấy visibility mục tiêu 0/0.25/0.5/0.75/1; thay blueprint, vóc dáng, trang phục và tốc độ. Bổ sung xe con/van và người lái hai bánh nếu simulator hỗ trợ phù hợp.
- Tách train/validation/test theo tuyến đường, seed và lượt chạy, tránh các frame gần nhau lọt qua nhiều tập. Cân bằng cảnh ngoài trời/hầm và giữ một tập thật Việt Nam độc lập để đánh giá domain gap.
- Dùng G1–G5 của phần AI để bổ sung biểu hiện hình ảnh còn thiếu; không xem ảnh AI là bằng chứng vật lý hoặc thay thế đánh giá trên ảnh thật.
