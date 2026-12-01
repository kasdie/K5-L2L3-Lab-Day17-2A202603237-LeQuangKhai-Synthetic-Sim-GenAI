# Ảnh sinh bằng AI

## Công cụ, nguồn gốc và số lượng

- **Công cụ:** OpenAI image generation tích hợp trong phiên Codex, gọi qua `image_gen.imagegen` (built-in), hỗ trợ AI trong cả tạo ảnh và rà nhãn.
- **Tên model backend / phiên bản:** giao diện công cụ không trả metadata định danh model; không suy đoán là Stable Diffusion hoặc một phiên bản GPT Image cụ thể. Không dùng CLI/API trả phí riêng và không dùng ảnh fallback có sẵn trong repo.
- **Ngày thực hiện:** 01/12/2026, múi giờ Việt Nam.
- **Số ảnh sinh:** 20, qua 20 lần tạo độc lập. **Giữ:** 20. **Loại:** 0. Không phát hiện lỗi biến dạng nặng đến mức phải loại; các hạn chế nhẹ và chênh lệch prompt được ghi từng ảnh bên dưới.
- **Định dạng:** 20 PNG, mỗi ảnh 1672×941 px; giữ nguyên đầu ra, không cắt một ảnh thành nhiều ảnh để đủ số lượng. Không đặt seed/sampler/steps vì công cụ không cung cấp các tùy chọn đó.
- **Prompt:** toàn bộ nguyên văn ở phần cuối và [prompts.json](prompts.json); mỗi khóa trùng tên ảnh. Hash SHA-256 của từng ảnh nằm trong [validation.json](validation.json).

| Nhóm | Nội dung | Sinh | Giữ |
|---|---|---:|---:|
| G1 | Trẻ em xuất hiện từ sau bus đỗ, thay bên và mức lộ người | 4 | 4 |
| G2 | Đêm mưa, người qua đường; áo mưa/ô/áo tối | 4 | 4 |
| G3 | Ngõ hẹp ban ngày, nhiều người và xe đỗ | 4 | 4 |
| G4 | Hai cảnh sương mù, hai cảnh ngược sáng | 4 | 4 |
| G5 | Giờ tan tầm đông xe, người đi bộ và người lái hai bánh | 4 | 4 |

## Gán nhãn và kiểm tra

Nhãn nằm trong [boxes.xml](../ai_images/boxes.xml), CVAT for images 1.1, task `Day17-ai-images`. Tọa độ được xác định bằng quan sát ảnh ở độ phân giải gốc, xuất bằng `simkit.cvat.write_xml`, rà lại trên ảnh vẽ box và vùng hậu cảnh, sau đó đọc lại bằng parser và `scripts/label_ai.py --resume`. Không khai rằng đã gán trên CVAT server hoặc bấm tải XML trong giao diện; file được xuất trực tiếp đúng schema của repo.

- `person`: người đi bộ và người lái xe hai bánh; `car`: ô tô con, SUV, xe tải nhẹ, van; `bus`: bus, minibus/xe khách.
- Mỗi đối tượng một box theo phần **nhìn thấy**; không kéo box vào phần thân hoàn toàn khuất, không gán xe máy/xe đạp, bóng hoặc phản chiếu. Phần nắp capo của xe mang camera không phải đối tượng mục tiêu. Không bổ sung hành khách sau kính bus vào nhóm người đi bộ/người lái hai bánh của bài.
- Giữ các phần nhìn thấy có cả rộng và cao ít nhất 20 px; bỏ những chấm rất xa hoặc không phân biệt được đối tượng. Áo mưa và mũ bảo hiểm thuộc hình dạng người; tán ô và giỏ/thùng hàng rời không làm mở rộng box người.
- `occluded=1` khi vật khác che đối tượng, kể cả người bị xe máy che phần chân hoặc bus bị người phía trước che. Thiếu sáng, sương và bóng đổ không tự động là occlusion. `truncated=true` khi box chạm biên ảnh.
- Kiểm tra cấu trúc không chứng minh độ chính xác tuyệt đối của nhãn. Biên vật thể mờ, rất nhỏ hoặc bị áo mưa che hình dạng vẫn có sai số nhận định; nên có một vòng mentor review trước khi dùng làm dữ liệu sản xuất.

Kết quả kiểm tra cuối: **20 ảnh, 167 box** gồm **100 person, 51 car, 16 bus**; 105 box bật `occluded`. Tất cả box trong biên ảnh, đúng lớp và XML đọc lại thành công.

| Ảnh | person / car / bus | Nhận xét và quyết định |
|---|---:|---|
| [g1_01.png](../ai_images/g1_01.png) | 2 / 2 / 1 | Trẻ em ló phía mép bus phải; giữ ca che khuất. Xe và người lái hai bánh xa đã rà. Cảnh khá sạch, biển số/chữ là nội dung tổng hợp. |
| [g1_02.png](../ai_images/g1_02.png) | 1 / 3 / 1 | Nữ sinh cạnh đuôi bus trái, một chân khuất; giữ. Đường vắng và bố cục tương tự g1_01, chưa đại diện mọi ngõ Việt Nam. |
| [g1_03.png](../ai_images/g1_03.png) | 1 / 2 / 1 | Trẻ đã bước hẳn ra cạnh minibus; giữ như thời điểm sau khi xuất hiện, không coi là ca che khuất mạnh. Cây che một phần xe trái. |
| [g1_04.png](../ai_images/g1_04.png) | 3 / 1 / 1 | Trẻ áo mưa ló sát góc bus; giữ để luyện phần nhìn thấy. Quan hệ chiều sâu giữa trẻ và góc thân xe hơi khó đọc, cần thận trọng khi dùng ngoài bài lab. |
| [g2_01.png](../ai_images/g2_01.png) | 6 / 3 / 1 | Mưa, vệt nước và phản sáng rõ; người áo mưa lớn giữa ảnh. Giữ; ánh sáng và độ nét người có phần quá thuận lợi cho cảnh mưa lớn. |
| [g2_02.png](../ai_images/g2_02.png) | 4 / 1 / 1 | Hai người băng vạch, một người cầm ô, một người áo mưa; giữ. Box người không bao tán ô; ánh đèn và màu vàng khá điện ảnh. |
| [g2_03.png](../ai_images/g2_03.png) | 1 / 2 / 1 | Người mặc tối ở trung cảnh và xe đỗ hai bên; giữ ca độ tương phản thấp. Không gán bóng/phản chiếu dưới người. |
| [g2_04.png](../ai_images/g2_04.png) | 9 / 3 / 1 | Người cầm ô cạnh van, nhiều người lái xe máy phía xa; giữ. Người gần đã lộ gần toàn thân, mức che khuất không đúng hoàn toàn mong muốn prompt; van thuộc car. |
| [g3_01.png](../ai_images/g3_01.png) | 3 / 2 / 0 | Ba người ở ba khoảng cách, hai xe đỗ trong ngõ; giữ. Hình ảnh sạch và khoảng trống giữa hai xe có phần lý tưởng hóa. |
| [g3_02.png](../ai_images/g3_02.png) | 5 / 3 / 0 | Xe tải nhẹ trái, hai sedan phải, nhiều người; giữ. Model sinh xe tải thay van, vẫn thuộc car theo đề; người trái bị xe che. |
| [g3_03.png](../ai_images/g3_03.png) | 3 / 2 / 0 | Người lớn tuổi gần trái, người áo xanh phía sau, người mang giỏ phải; giữ. Người áo xanh bị người phía trước che một phần, không hoàn toàn theo quan hệ che khuất đã yêu cầu. |
| [g3_04.png](../ai_images/g3_04.png) | 5 / 2 / 0 | Người mang thùng hàng, người đi xa dần và người ở cửa; giữ. Người trong chợ đủ rõ/đủ lớn được gán, vùng rất nhỏ/khó phân biệt bỏ qua. |
| [g4_01.png](../ai_images/g4_01.png) | 1 / 2 / 1 | Sương dày làm xe xa giảm tương phản, người lề trái rõ hơn; giữ. Không xem sương là vật che để bật occluded. |
| [g4_02.png](../ai_images/g4_02.png) | 2 / 1 / 1 | Minibus, xe đỏ và hai người hai lề trong sương; giữ. Kết cấu mờ xa tương đối hợp lý nhưng không có độ sâu thật để kiểm chứng. |
| [g4_03.png](../ai_images/g4_03.png) | 1 / 3 / 1 | Ngược nắng, người silhouette bên trái, bus và xe phía trước; giữ. Box theo người, loại bóng kéo dài trên đường. |
| [g4_04.png](../ai_images/g4_04.png) | 2 / 1 / 1 | Người bên sedan chỉ lộ phần trên, người phải toàn thân; giữ. Có glare/ngược sáng nhưng sương nhẹ hơn yêu cầu. |
| [g5_01.png](../ai_images/g5_01.png) | 8 / 4 / 1 | Sáu người lái hai bánh tiền cảnh, hai người vỉa hè và hàng xe/bus; giữ. Xe máy không có lớp riêng, chỉ gán người; dòng xe quá ngay ngắn. |
| [g5_02.png](../ai_images/g5_02.png) | 21 / 3 / 1 | Năm người lái hai bánh gần, ba người chờ bên trái, bus và xe; giữ. Hậu cảnh có đám đông nhỏ, vài khuôn mặt kém chi tiết; không suy đoán body bị che. |
| [g5_03.png](../ai_images/g5_03.png) | 10 / 3 / 1 | Bốn người áo mưa đi hai bánh và người vỉa hè; giữ. Áo mưa làm biên người rộng, box bao áo nhưng không bao toàn bộ xe máy. |
| [g5_04.png](../ai_images/g5_04.png) | 12 / 8 / 1 | Ba người qua vạch phía trước hàng xe, bốn người lái hai bánh gần; giữ. Vài biển số trống/khó đọc và số lượng xe thực tế khác prompt. |

## Lỗi thường gặp và so sánh CARLA

Ảnh AI có chữ, biển số và logo tổng hợp; không xem chúng là thông tin thật về địa điểm, tuyến xe hay chủ phương tiện. Có bố cục lặp lại (bus một bên, xe một bên), giao thông xếp hàng quá đều, chi tiết khuôn mặt hậu cảnh kém và quan hệ che khuất chưa luôn theo prompt. Cần gán theo kết quả nhìn thấy thay vì số người/xe đã yêu cầu.

So với lô CARLA, phần AI đa dạng hơn về trẻ em, trang phục, mưa nhìn thấy, ánh đèn, ngõ Việt Nam, sương/ngược nắng và người lái xe máy. Tuy vậy, AI không có ground truth 3D, độ sâu, chuyển động, visibility hay tham số camera/thời tiết được kiểm soát và kiểm chứng như mô phỏng. Box AI là nhãn quan sát, không phải nhãn vật lý tự sinh. Ảnh đẹp hơn không chứng minh huấn luyện tốt hơn: bài này chưa huấn luyện hoặc đo mAP, nên không báo số liệu hiệu quả mô hình.

Đề xuất dùng AI để bổ sung tình huống còn thiếu sau QC, giữ provenance và phân chia theo prompt/cảnh; đánh giá trên tập ảnh thật Việt Nam độc lập. Không thay ảnh thật bằng toàn bộ dữ liệu tổng hợp.

## Môi trường tái kiểm tra

Máy thực thi có Python 3.14.10; đã dùng môi trường ảo riêng với Pillow 13.0.0, NumPy 2.5.5, PyYAML 6.0.4. Đây là khác biệt với Python 3.12 và phiên bản ghim trong `requirements.txt` của đề; không sửa requirements gốc và không khẳng định đã thử trên Python 3.12. Phiên bản thực thi được lưu tại [environment.txt](environment.txt).

Từ gốc repo, với môi trường có các thư viện của bài:

```bash
python scripts/validate_submission.py
python scripts/label_ai.py --resume ai_images/boxes.xml
```

Lệnh thứ hai tạo `out/label_ai.html` để mentor mở xem/sửa tiếp. Báo cáo kiểm tra tự động: [validation.json](validation.json). Nhãn CARLA gốc được giữ nguyên; kiểm tra mask/box cho 30 ảnh không phát hiện sai khác dữ liệu.

## Prompt nguyên văn

### g1_01.png

```text
Create one photorealistic synthetic dashcam training image, landscape. Vietnamese residential street in daytime, eye level 1.6m from a stopped vehicle. A parked city bus on right, one child cautiously stepping from behind its rear into view, partially occluded by bus, no collision or injury. One parked compact car on left. Authentic Vietnamese narrow houses and overhead cables. Clear natural anatomy and vehicle geometry, no added boxes, no captions, no watermark. Scene G1 variant 01.
```

### g1_02.png

```text
Photorealistic single landscape dashcam training photo from stopped car, Vietnamese residential street, overcast morning. Parked blue city bus on left; schoolgirl with backpack emerging partly from behind bus rear, visible head torso and one leg. A white sedan parked right. Natural anatomy and plausible vehicle geometry. Vietnamese houses, roadside plants and cables, quiet street. No collision, no annotation boxes, no captions or watermark. G1 variant 02.
```

### g1_03.png

```text
One photorealistic landscape dashcam photo, stopped vehicle perspective in a Vietnamese small town residential lane after school, warm late afternoon. A small cream minibus parked on the right about twelve metres away. A boy in red shirt has just emerged from behind the bus, full body visible beside its rear. Two parked cars on left at different distances. Realistic houses, no extra foreground people. Safe stationary scene, anatomically plausible, no overlays, no watermark. G1 variant 03.
```

### g1_04.png

```text
Photorealistic landscape dashcam image viewed from a stationary car at windshield height on a Vietnamese residential road, cloudy daylight after light rain. Green parked bus on left, child wearing yellow raincoat cautiously peeking from behind its rear, half body occluded. One dark compact car parked on right. Wet patches on asphalt, tiled houses, realistic anatomy and perspective. Safe scene no injury. No annotation boxes, no captions or watermark. G1 variant 04.
```

### g2_01.png

```text
Single photorealistic landscape dashcam photograph through a car windshield on a Hanoi street at night in heavy rain. One adult pedestrian in light raincoat crossing left to right in foreground, full body visible, a city bus stopped farther right, one sedan on left. Visible rain streaks and droplets, wet asphalt reflections, Vietnamese shopfronts, realistic anatomy and tires touching ground. Camera height 1.6 metres. No collision, no annotation or watermark. G2 variant 01.
```

### g2_02.png

```text
Single photorealistic landscape dashcam photograph from stopped car, Vietnamese urban street at rainy night. Two adults crossing a zebra crossing at middle distance, one under a dark umbrella and one wearing a blue rain poncho. A white taxi stopped left and red bus stopped right farther away. Heavy visible rainfall, amber streetlight glare, puddles and windshield droplets. Clear plausible anatomy, no injury, no annotation boxes or watermark. G2 variant 02.
```

### g2_03.png

```text
Photorealistic landscape dashcam image from stopped car on a modest Vietnamese neighborhood road at night, steady visible rain. An adult in dark clothes crosses right to left at middle distance, low contrast but visible full body in headlights. A small white minibus parked left and a silver car parked right, no other foreground traffic. Wet reflective asphalt, dim shop lights, some windshield droplets, realistic scale and anatomy. No annotations, no watermark, no collision. G2 variant 03.
```

### g2_04.png

```text
Single photorealistic landscape dashcam image of a Da Nang city street during heavy rain at night, viewed from stationary vehicle. One adult woman carrying a small umbrella crosses from the right curb, partly occluded by a parked white van; an amber city bus is farther left. Cool bluish shop lighting and red taillight reflections, visible diagonal rain and puddles. Natural anatomy, plausible road and tires. No injury, no boxes, no watermark. G2 variant 04.
```

### g3_01.png

```text
Single photorealistic landscape dashcam photograph from a stationary car in a narrow Vietnamese alley in daytime. Three adults walking at different depths between two parked compact cars, one on each side, room for a car to pass slowly. Weathered Hanoi houses, balconies, electric cables and potted plants. Soft overcast light, realistic anatomy and perspective, no buses because lane is too narrow, no annotation boxes or watermark. G3 variant 01.
```

### g3_02.png

```text
Single photorealistic landscape dashcam photo from stationary vehicle in a narrow Saigon alley under bright midday sunlight. A parked small delivery van on left and two parked sedans on right, four pedestrians walking or standing beside homes, one partially hidden behind van. Realistic Vietnamese shopfronts and overhead wires, hard shadows, plausible anatomy and tires. No collision, no captions, no boxes or watermark. G3 variant 02.
```

### g3_03.png

```text
Single landscape photorealistic dashcam photo on a narrow Vietnamese residential alley in morning shade. Three pedestrians: elderly man walking toward camera left, woman with shopping basket mid right, adult partly behind parked silver hatchback left. A blue sedan parked right farther away. Weathered yellow walls, leafy potted plants, cables and uneven paving, realistic human limbs and perspective. Camera inside stopped car, slight dashboard visible. No boxes, no watermark, no collision. G3 variant 03.
```

### g3_04.png

```text
Single photorealistic landscape dashcam photo looking down a narrow Vietnamese alley during bright late afternoon. Two parked cars staggered left and right, three adults: a woman walking away mid left, a man carrying a parcel mid right, and an older woman standing by a doorway farther away. A little shaded street market entrance at end of alley, realistic houses and hanging cables. Accurate anatomy, realistic vehicle dimensions, stopped camera car dashboard visible. No annotation boxes, no watermark. G3 variant 04.
```

### g4_01.png

```text
Single photorealistic landscape dashcam photograph on a northern Vietnamese town road in dense morning fog. One blue bus ahead on right, two cars ahead at staggered distances, one adult pedestrian on left roadside fully visible wearing dark jacket. Low contrast distance attenuation, damp asphalt, roadside houses fading naturally into gray mist. Camera height 1.6 metres, small dashboard edge, realistic anatomy and tires. No boxes, no watermark. G4 variant 01.
```

### g4_02.png

```text
Single landscape photorealistic dashcam photograph on a Vietnamese rural town road in patchy thick fog at dawn. A cream minibus ahead on left, a red compact car nearer right, one pedestrian wearing a pale jacket walking on right shoulder, another farther left near a house. Low contrast natural mist, wet road edges and banana plants, realistic anatomy and scale, view through stationary car windshield. No annotation, watermark or collision. G4 variant 02.
```

### g4_03.png

```text
Single photorealistic landscape dashcam photo of a Vietnamese suburban road facing a low bright setting sun. Strong backlighting and restrained lens flare, a city bus ahead on right and two cars ahead, an adult pedestrian crossing near left shoulder visible as dark silhouette with clear limbs. Vietnamese houses and roadside trees, realistic scale, stopped camera vehicle dashboard edge. Natural exposure challenge without losing all object boundaries. No annotations, watermark or collision. G4 variant 03.
```

### g4_04.png

```text
Single photorealistic landscape dashcam photograph on a Vietnamese town road at sunrise, backlit through light mist. White coach parked left, silver sedan ahead center right, two adults standing and walking on right roadside, one partly behind the sedan. Strong warm sun glare on windshield and silhouettes but identifiable object edges. Camera inside stationary car at 1.6m, houses and trees, plausible geometry and anatomy. No watermark, annotation boxes or injury. G4 variant 04.
```

### g5_01.png

```text
Single photorealistic landscape dashcam photograph from stopped vehicle in a busy Vietnamese city street at evening rush hour. One large green city bus ahead left, four cars queued across depth, six clearly distinguishable nearby motorbike riders wearing helmets, two pedestrians on right sidewalk. Traffic dense but individual silhouettes readable, authentic Hanoi storefronts and overhead cables, soft dusk light. Realistic human anatomy, correct vehicle geometry and contact with asphalt. No captions, boxes or watermark. G5 variant 01.
```

### g5_02.png

```text
Single photorealistic landscape dashcam image from a stopped car in Ho Chi Minh City at afternoon rush hour. A red city bus on right, three queued cars, five clearly separated nearby helmeted scooter riders, and three pedestrians waiting at left curb near zebra crossing. Busy Vietnamese storefronts, tropical roadside trees, warm humid light. Dense traffic with realistic occlusions and individually readable silhouettes; natural anatomy, grounded tires. No annotations, watermark or collision. G5 variant 02.
```

### g5_03.png

```text
Single photorealistic landscape dashcam image from a stationary car on a crowded Vietnamese city street during rainy evening rush hour. One blue city bus on left, three cars in slow queue, four nearby helmeted motorbike riders in rain ponchos, two pedestrians on right sidewalk. Wet reflections and moderate visible rain, Vietnamese shops under awnings, realistic occlusions, natural human limbs and vehicle geometry. Frame at driver eye level with slight dashboard edge. No boxes, captions, watermark or collision. G5 variant 03.
```

### g5_04.png

```text
Single photorealistic landscape dashcam photograph from stationary car at a Vietnamese city intersection in late afternoon rush hour. A yellow city bus ahead right, four compact cars queued ahead and left, four nearby helmeted scooter riders between lanes, three pedestrians crossing together in middle distance ahead of stopped traffic. Vietnamese shops, crosswalk, tropical trees and overhead wires, realistic density and occlusion with separate identifiable people. Natural human anatomy and grounded vehicles. No annotations, watermark or collision. G5 variant 04.
```
