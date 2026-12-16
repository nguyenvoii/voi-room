Voi's Room - portfolio 3D ca nhan
=================================

REPO PRIVATE, CHI DUNG CA NHAN. Day la ban sua tu trang room.bokoko33.me cua bokoko33
(model phong, bo cuc, code JS/CSS deu la cua tac gia, chua duoc phep dang cong khai).
Dung bien thanh public hay deploy len mang neu chua xin phep tac gia. Xem CREDITS.txt.

Chay thu tren may
-----------------
  python -m http.server 5174 --bind 127.0.0.1
  mo http://127.0.0.1:5174

Cau truc
--------
  index.html, _resources/, _assets/   trang da dung (phong xanh, noi dung cua Phi, che do toi chinh lai)
  *.orig.*                            ban goc cua tac gia, can de dung lai bang script
  tools/build_content.py              dung lai chu trong index.html tu index.orig.html
  tools/build_js.py                   che do toi: mau anh sang + mau dia nen (JS)
  tools/patch_glb.py                  doi mau vat lieu trong room.glb
  tools/remap_media.py                doi mau video man hinh + anh dien thoai
  tools/cdp_scroll.py                 chup trang that bang Brave khong giao dien (de kiem tra)
  NOI_DUNG_WEB.txt                    toan bo chu tren trang

Luu y: cac script dung duong dan tuyet doi C:/Users/Voi/... can sua neu chuyen may.
