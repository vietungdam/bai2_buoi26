from abc import ABC, abstractmethod

# Lớp cha: Khuôn mẫu Tướng sử dụng thư viện ABC
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass # Không cần raise lỗi thủ công nữa

# Lớp con 1: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ (Đã sửa lỗi thiết kế)
class Assassin(Hero):
    # Đã đổi tên stealth_kill thành use_ultimate để ghi đè đúng hàm trừu tượng
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN ---
print("--- LOADING TRẬN ĐẤU ---")
# Việc khởi tạo giờ đây sẽ an toàn 100%, nếu Assassin quên ghi đè hàm thì code sẽ crash ngay tại đây.
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình (Polymorphism) hoạt động trơn tru
for hero in team_heroes:
    hero.use_ultimate()
    


# Phân tích lỗi (Tóm tắt nhanh)
# Đa hình thể hiện thế nào?

# Vòng lặp gọi hero.use_ultimate() chạy đúng chiêu của từng tướng mà không cần dùng if/else để kiểm tra xem đó là Pháp Sư hay Sát Thủ.

# Code cũ văng lỗi khi nào? Sao lại là thảm họa?

# Văng lỗi lúc giao tranh tổng. Thảm họa vì bắt người chơi chờ tải game xong, vừa đánh thì crash văng ra ngoài gây ức chế.

# Dùng module abc, lỗi văng khi nào?

# Lỗi văng ngay lúc Loading trận đấu (khi khởi tạo Assassin()).

# Nguyên lý Fail Fast (Chết sớm)?

# Dùng abc giúp phát hiện class thiếu hàm ngay từ khâu tạo đối tượng, game báo lỗi liền để Dev sửa ngay, không để lọt lỗi vào tận lúc giao tranh.