# Phía Sau Màn Nhung

Trang giới thiệu bằng tiếng Việt tại www.phiasaumannhung.com. Mã HTML, CSS, JavaScript và hình ảnh nằm tại thư mục gốc. Website hoạt động bằng tệp tĩnh và không cần dịch vụ ứng dụng.

## Build và mở trang

Chạy bằng Python 3 tại thư mục chứa README.

```sh
python3 scripts/build.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Mở http://127.0.0.1:8080/. Máy chủ Python minh họa trang. Dùng `wrangler pages dev dist` để kiểm tra cách Pages trả header, MIME và trang 404. Chỉ nội dung trong `dist/` thuộc bản phát hành.

## Phát hành

Repo `tranhatam-collab/PHIASAUMANNHUNG.COM`, nhánh production `main`, Pages project `phiasaumannhung-com`. Cấu hình cần dùng cho phiên bản này là root repo, build command `python3 scripts/build.py`, output `dist`. File `index.html` nằm ngay gốc của output. Kiểm thử preview của cùng commit và ghi lại deployment ID trước khi đưa lên production. Hồ sơ bàn giao nội bộ có danh mục gói, quyền nội dung, hướng dẫn DNS, UAT và rollback.

## Nội dung và hình ảnh

Bài giới thiệu dẫn sang trang chủ Đường Sao Tỏa Sáng sau lời giải thích và dùng địa chỉ liên hệ phiasaumannhung.com@gmail.com. Ảnh sân khấu là minh họa dàn dựng cho phiên bản này. Biểu tượng màn sân khấu là một ký hiệu giao diện. Hồ sơ gốc của thương hiệu được lưu cùng bộ bàn giao.
