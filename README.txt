# Điềm Xá Media

## Cấu trúc
- `index.html`: Trang chủ / điều hướng
- `gio-le.html`: Giờ lễ
- `tin-mung.html`: Tin Mừng và suy niệm
- `tin-giao-xu.html`: Tin giáo xứ
- `tin-giao-phan.html`: Tin Giáo phận
- `tin-hoi-thanh.html`: Tin Hội Thánh toàn cầu
- `assets/`: CSS và logo
- `data/news.json`: Dữ liệu tin được đồng bộ tự động
- `scripts/update_news.py`: Lấy tiêu đề/liên kết bài mới từ website nguồn
- `.github/workflows/update-news.yml`: GitHub Actions chạy 6 giờ/lần

## Cách đưa lên GitHub Pages
1. Giải nén ZIP.
2. Tải toàn bộ nội dung bên trong thư mục `diem-xa-media` lên repository GitHub Pages hiện tại (giữ nguyên các thư mục `.github`, `assets`, `data`, `scripts`).
3. Vào Settings → Pages, chọn branch đang dùng và thư mục `/ (root)` nếu chưa cấu hình.
4. Vào tab Actions, bật workflow nếu GitHub yêu cầu; có thể chọn “Update Catholic news” → “Run workflow” để chạy lần đầu.
5. Chờ GitHub Pages triển khai lại. Trang chủ là `index.html`.

## Lưu ý cập nhật tự động
- Workflow định kỳ 6 giờ/lần lấy danh sách tiêu đề và liên kết công khai; website hiển thị trích yếu ngắn do hệ thống tạo, người đọc mở bài gốc để xem toàn văn.
- Không sao chép toàn bộ nội dung có bản quyền của các nguồn.
- Tin giáo xứ hiện là khung đăng nội dung, chưa có CMS/đăng nhập quản trị.
- Nguồn Giáo phận dùng tên miền chính đang hoạt động `giaophanthaibinh.net`; địa chỉ `.org` được yêu cầu ban đầu không truy cập được khi kiểm tra.
- Nếu nguồn thay đổi cấu trúc HTML hoặc chặn máy chủ tự động, workflow có thể cần điều chỉnh.


## Khu vực quản trị nội dung (mới)
- Truy cập `https://TEN-MIEN-CUA-BAN/admin/`.
- CMS sử dụng đăng nhập GitHub OAuth; không đặt mật khẩu tĩnh trong HTML vì như vậy không an toàn.
- Quản trị được giờ lễ (`data/schedule.json`), tin giáo xứ/thông báo/thư viện (`data/parish-content.json`) và bài suy niệm do giáo xứ tự biên soạn.
- Ảnh tải lên được lưu trong `assets/uploads/`.

### Bắt buộc cấu hình trước khi đăng nhập quản trị
1. Trong `admin/config.yml`, thay:
   - `YOUR_GITHUB_USERNAME/YOUR_REPOSITORY` bằng chủ sở hữu/tên repository.
   - `YOUR-OAUTH-WORKER.workers.dev` bằng URL Cloudflare Worker sau khi triển khai.
   - `YOUR-SITE-DOMAIN` bằng tên miền website thực tế (ví dụ `https://tenmien.github.io`).
2. Tạo GitHub OAuth App trong GitHub → Settings → Developer settings → OAuth Apps:
   - Homepage URL: tên miền website.
   - Authorization callback URL: URL Worker cộng `/callback`.
   - Lấy Client ID và Client secret.
3. Triển khai `oauth-worker` lên Cloudflare Workers. Thiết lập secrets/variables:
   - `GITHUB_CLIENT_ID`
   - `GITHUB_CLIENT_SECRET` (secret)
   - `CALLBACK_URL` = `https://TEN-WORKER.workers.dev/callback`
   - `ALLOWED_ORIGIN` = origin website, ví dụ `https://TEN-USER.github.io`
4. Chỉ cấp quyền quản trị repository cho những tài khoản GitHub được phép biên tập. Không chia sẻ tài khoản hoặc token.
5. Đưa toàn bộ file mới/cập nhật lên GitHub Pages. Chờ trang cập nhật rồi mở `/admin/`.

### Giới hạn
- Khu vực quản trị dùng GitHub làm nơi lưu dữ liệu; người đăng cần có quyền ghi vào repository.
- Cần cấu hình OAuth một lần trước khi dùng; bộ ZIP không chứa Client secret hay mật khẩu.
- Tin Giáo phận/Vatican tiếp tục lấy danh sách bài tự động qua workflow riêng.
