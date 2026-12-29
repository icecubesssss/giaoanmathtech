# Quy trình ghi link Drive lên Google Sheets (để duyệt)

> Thầy chốt 29/12/2026, sau nhiều lần link dán lệch dòng / trỏ thư mục cũ đã vào thùng rác, phải nhắc 2–3 lượt.
> Áp cho MỌI tác nhân (Claude, Gemini, người). **Không dán link bằng tay hay theo vị trí.** Dùng script.

## Nơi ghi

| Sheet | Tab | Cột | Ghi gì |
|---|---|---|---|
| Bảng theo dõi tiến độ học liệu – Level C (`1ucQH5yw5bn3C1Bh_V4tAToa6NN5-F-nt8_2yxf2LNOM`) | `ThaiTD - Checklist duyệt phiếu chi tiết 9C` (và tab checklist của từng người) | A chương · B nhãn ("Thuyết minh" / "Phiếu 9.k" / "KT chương …") · C `=HYPERLINK(link; tên)` | Dòng thuyết minh, mỗi phiếu một dòng, đề KT một dòng riêng |
| TIẾN ĐỘ 9C (`1fH7vl99bXoV8AQ9xqnXOsVAC5XQ3ESWk5zM7APd1o4k`) | `TIẾN ĐỘ 9C - 2026 - ThaiTD` | S "Link tài liệu" | Chỉ sửa khi Thầy bảo; dòng là LỊCH dạy theo tuần, không phải danh sách phiếu |

Tab "Theo dõi tiến độ" tự đếm theo nhãn cột A của checklist (MATCH "Chương k") — không ghi tay vào đó.

## Các bước (bắt buộc theo thứ tự)

1. **Đẩy Drive trước**: `make drive FOLDER=inputs/seeds/…` (FOLDER là đường dẫn seed, không phải outputs). Tên thư mục Ca đổi ⇒ Drive tạo thư mục MỚI, ID MỚI; thư mục cũ chuyển vào `_Ban cu …` (không xoá), link cũ trên sheet thành link chết.
2. **Đọc hiện trạng sheet** bằng `gsheets readonly read <ID> "'<tab>'!A1:BD<n>" --value-render-option FORMULA --json` → lưu file, xác định đúng số dòng của chương (đọc cột A/B, đừng nhớ số dòng từ lần trước — người khác có thể đã chèn dòng).
3. **Thêm/bớt phiếu** thì chèn/xoá dòng TRƯỚC (raw-batch `insertDimension` + `copyPaste` định dạng, data validation, công thức cột trạng thái BB từ một dòng phiếu kề bên), rồi đọc lại.
4. **Viết kế hoạch JSON** (mỗi dòng: `row`, `nhan` cột B, `muc` = đường dẫn tương đối thư mục/tệp trên ổ Drive cục bộ, `ten` chữ hiện trên link, `loai` folder|file, `them` các ô chữ khác nếu cần) vào `storage/preview/<việc>/sheets/ke-hoach-link.json`.
5. **Chạy thử**: `python3 scripts/ghi_link_sheets.py <ke-hoach.json> --thu` — in bảng dòng ↔ thư mục ↔ ID. Thư mục chưa đồng bộ (chưa có ID) thì chờ, KHÔNG đoán ID.
6. **Ghi thật**: bỏ `--thu`. Script ghi xong tự đọc ngược, bóc ID từng ô, tra ra tên thư mục, so với nhãn cột B. Chỉ coi là xong khi in "Tất cả link khớp đúng thư mục".
7. **Báo Thầy** bảng đối chiếu (dòng | nhãn | thư mục) + link bấm được tới tab.

## Bẫy đã gặp

- Drive kẹt không tải lên (29/12/2026): `make drive` chép xong, ứng dụng Drive vẫn chạy và biết tên thư mục, nhưng hơn 1 giờ mọi thư mục/tệp tạo mới đều không có ID (xattr trống). Cách gỡ: Thầy **Thoát (Quit) Google Drive rồi mở lại** — vài phút sau đủ ID. Trong lúc chờ KHÔNG ghi link; ghi tạm nhãn + ghi chú "link chưa thay" ở cột Z, rồi chạy script. Dấu hiệu nhận biết nhanh: thư mục cũ chuyển chỗ vẫn giữ ID, thư mục mới tạo thì không.
- Sau khi ghi link, kiểm tra cả PDF bên trong thư mục đã có ID (đã lên mạng), để link mở ra không trống.
- Locale vi_VN: đối số công thức ngăn bằng `;` — dấu `,` ra `#ERROR!`.
- Link lệch một dòng (12/11/2026): ghi theo vị trí, không đối chiếu tên thư mục với nhãn dòng.
- Link trỏ thư mục đã vào thùng rác (18/12/2026): đổi tên thư mục Ca ⇒ đổi ID.
- Ô checkbox: ghi `FALSE` qua API để lại chữ "FALSE" ở dòng không có validation.
- Không ghi đè ô tự duyệt/duyệt L1–L2 của người khác; phiếu dựng lại thì ghi chú vào cột "Ghi chú tự rà soát", để người duyệt chấm lại.
- Lệnh gọi `gsheets` từ sandbox Claude: `ANTIGRAVITY_APP_DATA_DIR=~/.gemini/antigravity-cli`, khai `allowed_domains` `sheets.googleapis.com`, `oauth2.googleapis.com`, `*.googleapis.com`.
