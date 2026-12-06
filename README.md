<div align="center">

# 📺 YTKACE — AltStore Source

**Cài YTKACE (YouTube có tải video, SponsorBlock, phát nền) trực tiếp từ AltStore và SideStore.**

[![Thêm vào AltStore](https://img.shields.io/badge/Thêm%20vào-AltStore-1C7EF2?style=for-the-badge&logo=apple&logoColor=white)](https://intradeus.github.io/http-protocol-redirector?r=altstore://source?url=https://raw.githubusercontent.com/loyldnguyen/YTKACE-AltStore-Source/main/apps.json)
[![Thêm vào SideStore](https://img.shields.io/badge/Thêm%20vào-SideStore-8A2BE2?style=for-the-badge&logo=apple&logoColor=white)](https://intradeus.github.io/http-protocol-redirector?r=sidestore://source?url=https://raw.githubusercontent.com/loyldnguyen/YTKACE-AltStore-Source/main/apps.json)

[![Cập nhật source](https://img.shields.io/github/actions/workflow/status/loyldnguyen/YTKACE-AltStore-Source/update-source.yml?style=flat-square&label=t%E1%BB%B1%20c%E1%BA%ADp%20nh%E1%BA%ADt)](https://github.com/loyldnguyen/YTKACE-AltStore-Source/actions)
[![YTKACE mới nhất](https://img.shields.io/github/v/release/itzzace/ytkace?style=flat-square&label=YTKACE)](https://github.com/itzzace/ytkace/releases/latest)
[![Lần cập nhật cuối](https://img.shields.io/github/last-commit/loyldnguyen/YTKACE-AltStore-Source?style=flat-square&label=c%E1%BA%ADp%20nh%E1%BA%ADt%20l%E1%BA%A7n%20cu%E1%BB%91i)](https://github.com/loyldnguyen/YTKACE-AltStore-Source/commits/main)

</div>

---

## 🔗 Link source

```
https://raw.githubusercontent.com/loyldnguyen/YTKACE-AltStore-Source/main/apps.json
```

## 📲 Cách thêm vào AltStore / SideStore

1. Mở **AltStore** (hoặc **SideStore**) trên iPhone/iPad.
2. Vào tab **Sources** → bấm **＋** ở góc trên.
3. Dán link source ở trên → **Add**.
4. Mở **YTKACE** trong danh sách → bấm **Free** / **Install**.

> 💡 Mở README này ngay trên iPhone thì có thể bấm thẳng nút **Thêm vào AltStore** ở đầu trang.

## 📦 Chọn bản nào?

AltStore tự chọn bản hợp với máy bạn:

| iOS của bạn | Bản được cài | Nền YouTube |
| :--- | :--- | :--- |
| **iOS 17 trở lên** | YTKACE + YouTube 21.47.6 | 21.47.6 |
| **iOS 16** | YTKACE + YouTube 21.33.6 | 21.33.6 |

## ✨ Tính năng nổi bật của YTKACE

| | |
| :--- | :--- |
| ⬇️ **Tải xuống** | Video, âm thanh, Shorts và cả playlist; lưu vào Ảnh hoặc chia sẻ |
| 🎧 **Phát nền & PiP** | Nghe khi tắt màn hình, cửa sổ nổi, lặp lại, chỉnh tốc độ |
| ⏭️ **SponsorBlock** | Tự bỏ qua đoạn quảng cáo của nhà sáng tạo |
| 📋 **Hàng chờ** | Phát tiếp / phát sau không cần Premium |
| 🧊 **Liquid Glass** | Giao diện kính trên iOS 26, chế độ OLED |
| 🗂️ **Tuỳ biến tab** | Ẩn, sắp xếp, thêm tab |
| 🌐 **Đa ngôn ngữ** | 15 ngôn ngữ, có cả tiếng Việt |

Xem đầy đủ tại repo gốc: **[itzzace/ytkace](https://github.com/itzzace/ytkace)**.

## 🤖 Tự động cập nhật

Source này được **GitHub Actions** cập nhật tự động:

- ⏰ Cứ **6 tiếng** kiểm tra [Releases của YTKACE](https://github.com/itzzace/ytkace/releases) một lần.
- 📥 Có bản mới → tải IPA, đọc phiên bản, tính `size` và `sha256`, rồi cập nhật `apps.json`.
- ✅ Không có gì mới → không commit.

Muốn chạy ngay: tab **Actions** → **Cập nhật AltStore source** → **Run workflow**.

<details>
<summary><b>📁 Cấu trúc repo</b></summary>

```
.
├── apps.json                          # AltStore source
├── scripts/
│   └── update_source.py               # Script cập nhật
└── .github/
    └── workflows/
        └── update-source.yml          # Lịch chạy tự động
```

</details>

## ❓ Câu hỏi thường gặp

<details>
<summary><b>Vì sao phiên bản hiện là 21.47.6 chứ không phải 1.2.0?</b></summary>

YTKACE được gắn vào app YouTube, nên phiên bản AltStore đọc được là phiên bản YouTube. Phiên bản YTKACE vẫn được ghi kèm, ví dụ `1.2.0 (YouTube 21.47.6)`.
</details>

<details>
<summary><b>YTKACE ra bản mới mà AltStore không báo cập nhật?</b></summary>

Nếu bản YTKACE mới vẫn dùng cùng phiên bản YouTube, AltStore sẽ coi như chưa có gì mới. Bạn mở YTKACE trong source và cài lại là được.
</details>

<details>
<summary><b>Dùng Apple ID miễn phí có được không?</b></summary>

Được. AltStore sẽ bỏ bớt vài quyền như thông báo đẩy, nhưng các tính năng chính (tải video, phát nền, SponsorBlock) vẫn chạy. Nhớ refresh app mỗi 7 ngày.
</details>

<details>
<summary><b>Không đăng nhập được tài khoản Google?</b></summary>

Đây là giới hạn chung của YouTube khi sideload với Apple ID miễn phí, không phải lỗi của source. Có thể thử chứng chỉ trả phí hoặc TrollStore nếu máy hỗ trợ.
</details>

## 🙏 Ghi công

- **[itzzace](https://github.com/itzzace)** — tác giả YTKACE.
- **[AltStore](https://altstore.io)** & **[SideStore](https://sidestore.io)** — công cụ sideload.

> ⚠️ Repo này chỉ là source để cài đặt, **không** chứa mã nguồn YTKACE. YTKACE không liên kết với YouTube hay Google.

<div align="center">

⭐ Thấy hữu ích thì cho repo một sao nhé!

</div>
