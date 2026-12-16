# Voi's Room

Portfolio cá nhân dạng **căn phòng 3D tương tác** của **Nguyễn Anh Phi (Voi)**, sinh viên Công nghệ thông tin tại FPT Polytechnic.
Cuộn trang thì camera di chuyển quanh một căn phòng ngủ isometric nhỏ, mỗi phần của căn phòng mở ra một mục nội dung.

**Xem trực tiếp:** https://nguyenvoii.github.io/voi-room/

> **Đây không phải thiết kế gốc của mình.** Đây là bản chỉnh sửa cá nhân từ căn phòng portfolio của
> **bokoko33**: https://room.bokoko33.me/ . Model 3D, bố cục, code cảnh và hoạt ảnh của căn phòng là tác phẩm
> của bokoko33; mọi quyền thuộc về tác giả. Xem phần [Ghi công và pháp lý](#ghi-công-và-pháp-lý).

## Trang này là gì

- Một cảnh WebGL (Three.js): căn phòng isometric xoay và phóng to khi cuộn, nội dung chữ hiện ra bên cạnh.
- Nút chuyển **sáng / tối** (góc trên bên phải). Chế độ tối làm phòng tối đi và bật đèn bàn.
- Các mục: About me, My works (dự án web), Music (nhạc nghe, chơi guitar, thiết bị), Contact.
- Màn hình máy tính và điện thoại trong phòng chiếu lại một đoạn ghi hình của trang.

## Mình đã thay đổi gì so với bản gốc

| Phần | Thay đổi |
|---|---|
| Màu sắc | Bảng màu hồng đổi sang xanh / tím lavender / bạc hà. Sửa vật liệu trong model phòng, biến màu CSS, và màu của video trên màn hình lẫn ảnh trên điện thoại. |
| Nội dung | Toàn bộ chữ thay bằng nội dung của mình (About, Works, Music, Contact), kèm nút dẫn tới trang thiết bị [Equipboard](https://equipboard.com/nguyen_voi). |
| Chế độ tối | Chỉnh lại: ánh sáng trăng lạnh, ít bão hòa, nền xanh chàm đậm, màu nhấn sáng hơn. Bản gốc biến căn phòng xanh thành màu cobalt chói. |
| Nút bấm | Chữ trên nút pastel đổi sang màu tối (trước là màu kem, độ tương phản chỉ khoảng 1,7:1). Sửa lỗi chữ hiệu ứng khi rê chuột lòi ra phía trên nhãn. |
| Đường dẫn | Đổi đường dẫn tài nguyên sang dạng tương đối để trang chạy được dưới `/voi-room/` trên GitHub Pages. |

Mình **không** sửa logic cảnh 3D, đường đi camera hay hoạt ảnh.

## Chạy trên máy

Không cần build. Dùng server tĩnh nào cũng được:

```bash
python -m http.server 5174 --bind 127.0.0.1
# mở http://127.0.0.1:5174
```

Cần trình duyệt có WebGL và đã bật tăng tốc phần cứng, cùng kết nối mạng để tải font Google Fonts
(Montserrat, Noto Sans JP).

## Cấu trúc thư mục

```
index.html                     chữ của trang (mỗi chữ cái tách thành span để làm hiệu ứng)
_resources/                    JS và CSS đã đóng gói
_assets/models/room.glb        model căn phòng (nén Draco), đã đổi màu
_assets/draco/                 bộ giải nén Draco (Google, Apache-2.0)
_assets/videos, images/        video trên màn hình và ảnh trên điện thoại (đã đổi màu)
tools/                         các script mình dùng để tạo ra các file trên
CREDITS.txt                    ghi công
NOI_DUNG_WEB.txt               bản chữ thuần của toàn bộ nội dung trang
.nojekyll                      để GitHub Pages không bỏ qua các thư mục bắt đầu bằng dấu gạch dưới
```

### Các script trong `tools/`

| Script | Công dụng |
|---|---|
| `build_content.py` | Dựng lại chữ trong `index.html` với từng chữ cái tách span |
| `build_css.py` | Bảng màu, màu chế độ tối, sửa nút |
| `build_js.py` | Màu ánh sáng chế độ tối và các đĩa nền |
| `patch_glb.py` | Đổi màu vật liệu trong file `.glb` bằng cách chỉ sửa phần JSON |
| `remap_media.py` | Đổi tông màu video và ảnh hiển thị trên màn hình |
| `cdp_scroll.py` | Chụp trang ở nhiều độ cuộn bằng trình duyệt không giao diện |

Các script này đọc các **bản gốc chưa sửa** (`*.orig.*`). **Các bản gốc không nằm trong repo này**
vì chúng là file của bokoko33; muốn dựng lại thì phải tự tải từ trang gốc. Các script cũng dùng đường dẫn
Windows tuyệt đối (`C:/Users/Voi/...`), cần sửa nếu chạy trên máy khác.

## Hạn chế đã biết

- Video trên màn hình và ảnh trên điện thoại là bản đổi màu của ảnh ghi lại **trang gốc**, nên khi phóng to vẫn
  thấy chữ Nhật và thương hiệu của trang gốc.
- Chỉ mới kiểm tra trên máy tính (trình duyệt nhân Chromium, rộng 1440 px). Chưa kiểm tra giao diện điện thoại.
- Cần WebGL; không có tăng tốc phần cứng thì trang sẽ chậm.

## Ghi công và pháp lý

- **Thiết kế phòng, model 3D, bố cục, code cảnh, hoạt ảnh:** bokoko33 (https://room.bokoko33.me/).
  Mình **không có giấy phép** cho các phần này và repo này cũng không cấp giấy phép nào. Mình chỉnh sửa một bản sao
  để dùng cá nhân và đăng lên kèm ghi công, nhưng **chưa được sự cho phép rõ ràng của tác giả**.
  Nếu bokoko33 (hoặc ai đó) muốn gỡ, hãy liên hệ mình qua trang GitHub cá nhân, mình sẽ gỡ ngay.
- **Bộ giải nén Draco:** Google, Apache-2.0.
- **Font:** Montserrat và Noto Sans JP, giấy phép SIL Open Font, tải từ Google Fonts.
- **Chữ trong trang và các script trong `tools/`:** do mình viết.
- Chi tiết trong [CREDITS.txt](CREDITS.txt).

### English notice (for the original author)

This site is an unofficial, modified copy of the room portfolio by **bokoko33** (https://room.bokoko33.me/).
The 3D model, layout, scene code and animations are bokoko33's work and all rights remain with the author.
It was published with credit but without explicit permission, and will be taken down immediately on request.
