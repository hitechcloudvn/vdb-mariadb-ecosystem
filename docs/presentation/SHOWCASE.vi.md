<p align="center"><img src="images/banner-vi.png" alt="Hệ sinh thái vDB MariaDB"></p>

# Showcase: Hệ sinh thái vDB MariaDB

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Mục lục công cụ, ứng dụng mẫu và bài học mã nguồn mở quanh HiTechCloud vDB MariaDB.

Tải về: [PowerPoint](vdb-mariadb-ecosystem-vi.pptx) · [PDF](vdb-mariadb-ecosystem-vi.pdf)

## Tìm đúng kho mã bạn cần

| Trước đây | Với dự án này |
| --- | --- |
| Dự án nằm rải rác ở nhiều kho mã | Mỗi chủ đề một bảng, có mô tả ngắn và trạng thái CI |
| Danh sách viết tay trong README dần lỗi thời | Bảng được sinh từ catalog.json và được CI kiểm tra |
| Khó biết đâu là sản phẩm chính thức của MariaDB | Mọi kho mã trong danh sách theo cùng quy tắc nhãn hiệu và có tuyên bố rõ |

## Mục lục gồm những mảng nào

<img src="images/features-vi.png" alt="Agent và MCP; MariaDB Vector; Vận hành; Ứng dụng mẫu; Workshop; Công cụ cộng đồng">

## Mục lục được giữ đúng ra sao

<img src="images/flow-vi.png" alt="catalog.json → catalog.py → CI kiểm tra → Kiểm tra từ xa">

## Các tệp trong kho này

| Thành phần | Nhiệm vụ |
| --- | --- |
| catalog.json | Tên kho mã, chủ đề và mô tả |
| scripts/catalog.py | Sinh bảng, kiểm tra bảng và kiểm tra trên GitHub |
| ecosystem.md | Hồ sơ HiTechCloud cho MariaDB Ecosystem Hub |
| docs/brand-and-licensing.md | Quy tắc nhãn hiệu và giấy phép cho mọi kho mã |

## Ba cách bắt đầu

1. Viết ứng dụng: mở vdb-mariadb-snippets hoặc ứng dụng mẫu theo framework
2. Vận hành dịch vụ: xem Terraform, migrate, backup và observability
3. Dùng agent: bắt đầu với vdb-mariadb-mcp và vdb-mariadb-agent-plugins

```bash
# edit catalog.json, then render both READMEs
python scripts/catalog.py

# what CI runs
python scripts/catalog.py --check
python scripts/catalog.py --verify-remote
pytest -q
```

## Mục lục này không phải là

- **Không có giá ở đây.** Giá chỉ nằm trên trang sản phẩm vDB MariaDB
- **Đang tham gia Ecosystem Hub.** HiTechCloud đang trong quá trình tham gia MariaDB Ecosystem Hub, chưa được xác nhận
- **Không sửa bảng bằng tay.** Sửa catalog.json rồi chạy scripts/catalog.py

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](vdb-mariadb-ecosystem-vi.pdf)
