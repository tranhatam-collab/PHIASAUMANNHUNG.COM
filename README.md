# Phía Sau Màn Nhung

Trang giới thiệu bằng tiếng Việt tại www.phiasaumannhung.com. Mã HTML, CSS, JavaScript và hình ảnh nằm tại thư mục gốc. Website hoạt động bằng tệp tĩnh và không cần dịch vụ ứng dụng.

## Build và mở trang

Chạy bằng Python 3 tại thư mục chứa README.

```sh
python3 scripts/build.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Mở http://127.0.0.1:8080/. Máy chủ Python minh họa trang. Dùng `wrangler pages dev dist` để kiểm tra cách Pages trả header, MIME và trang 404. Chỉ nội dung trong `dist/` thuộc bản phát hành.

## Cổng máy (LICH30)

Không cần Cloudflare hay secrets. Chạy tại gốc repo:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/e2e_local.py
```

`e2e_local` dựng `dist` tạm, phục vụ loopback và kiểm tra đường dẫn phát hành. Workflow GitHub Actions `Machine gate` lặp lại hai lệnh này trên PR và `main`.

## Phát hành

Repo `tranhatam-collab/PHIASAUMANNHUNG.COM`, nhánh production `main`, Pages project `phiasaumannhung-com-v3` (account sở hữu domain). Artifact phát hành là danh sách `PUBLIC_FILES` qua `python3 scripts/build.py` → `dist` (`index.html` ở gốc output). Production đang gắn deployment từ `main`; kiểm thử preview của cùng commit và ghi lại deployment ID trước khi đưa lên production. Hồ sơ bàn giao nội bộ có danh mục gói, quyền nội dung, hướng dẫn DNS, UAT và rollback. Trạng thái LICH30 gần nhất: `STATUS.md`.

## Nội dung và hình ảnh

Bài giới thiệu dẫn sang trang chủ Đường Sao Tỏa Sáng sau lời giải thích và dùng địa chỉ liên hệ phiasaumannhung.com@gmail.com. Ảnh sân khấu là minh họa dàn dựng cho phiên bản này. Biểu tượng màn sân khấu là một ký hiệu giao diện. Hồ sơ gốc của thương hiệu được lưu cùng bộ bàn giao.
