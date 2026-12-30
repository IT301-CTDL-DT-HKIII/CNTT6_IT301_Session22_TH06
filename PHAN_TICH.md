# Phân tích và thiết kế: điện tiêu thụ theo ngày EVN

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem từng ngày | Không có | In kWh mỗi ngày, số ngày và tổng | Sổ rỗng có tổng 0 |
| Tổng theo khoảng | Hai ngày dạng số nguyên | Tổng kWh từ ngày đầu đến ngày cuối | Ngày ngoài sổ hoặc ngày đầu lớn hơn ngày cuối báo lỗi |
| So với kỳ trước | Hai ngày dạng số nguyên | Tổng kỳ này, kỳ trước và chênh lệch có dấu | Kỳ trước thiếu ngày thì báo chưa đủ dữ liệu |
| Kỳ dùng nhiều nhất | Số ngày k | Ngày bắt đầu, kết thúc và tổng lớn nhất | Bằng nhau chọn kỳ sớm nhất; k ngoài 1 đến n báo lỗi ở menu |
| Các kỳ vượt ngưỡng | Số ngày k và ngưỡng nguyên | Danh sách ngày bắt đầu của các kỳ có tổng lớn hơn ngưỡng | Tổng bằng ngưỡng không tính; không có thì in thông báo riêng |
| Thoát | Lựa chọn 6 | In lời chào và dừng | Lựa chọn ngoài 1–6 báo lỗi rồi quay lại menu |

## 2. Luồng chương trình

B1. Tạo dữ liệu mẫu và dựng prefix một lần.

B2. In menu, đọc lựa chọn. Chọn xem thì in từng ngày và tổng từ prefix cuối.

B3. Khi hỏi khoảng hoặc so kỳ, kiểm tra hai ngày rồi gọi usage_between hoặc compare_previous.

B4. Khi tìm kỳ lớn nhất hoặc vượt ngưỡng, kiểm tra k và ngưỡng nếu cần rồi duyệt các ngày bắt đầu hợp lệ.

B5. Bắt lỗi dữ liệu để in thông báo và tiếp tục. Chọn thoát thì dừng vòng lặp.

## 3. Mảng cộng dồn và công thức

| Chỉ số prefix | Giá trị |
|---:|---:|
| 0 | 0 |
| 1 | 8 |
| 2 | 15 |
| 3 | 24 |
| 4 | 36 |
| 5 | 51 |
| 6 | 65 |
| 7 | 74 |
| 8 | 82 |
| 9 | 90 |
| 10 | 101 |
| 11 | 119 |
| 12 | 140 |
| 13 | 159 |
| 14 | 169 |
| 15 | 178 |
| 16 | 185 |
| 17 | 193 |
| 18 | 209 |
| 19 | 229 |
| 20 | 246 |

Tổng ngày a đến b là prefix[b] - prefix[a - 1]. Kỳ dài d = b - a + 1 có kỳ trước từ a - d đến a - 1. Tổng kỳ trước là prefix[a - 1] - prefix[a - d - 1], chỉ dùng khi a - d >= 1.

Ngày 4 đến 6 có tổng 65 - 24 = 41. Ngày 1 đến 3 có tổng 24 - 0 = 24. Chênh lệch là +17.

Ngày 3 đến 5 có tổng 51 - 15 = 36. Kỳ trước phải bắt đầu ngày 0 nên chưa đủ dữ liệu.

Ngày 11 đến 13 có tổng 159 - 101 = 58. Ngày 8 đến 10 có tổng 101 - 74 = 27. Chênh lệch là +31.

## 4. Kỳ k ngày

Kỳ bắt đầu ngày s và dài k ngày kết thúc ngày s + k - 1. Tổng là prefix[s + k - 1] - prefix[s - 1]. Với 1 <= k <= n, s chạy từ 1 đến n - k + 1 và có n - k + 1 kỳ. Nếu k sai thì peak_period trả None, periods_over trả [].

Khi tìm kỳ lớn nhất, lưu kỳ đầu và chỉ đổi khi gặp tổng lớn hơn. Khi tìm kỳ vượt ngưỡng, chỉ thêm ngày bắt đầu nếu tổng lớn hơn ngưỡng.

## 5. Cửa sổ trượt so với mảng cộng dồn

Cộng trực tiếp từng kỳ mất O(k(n - k + 1)) thời gian. Cửa sổ trượt cộng k phần tử đầu rồi mỗi bước trừ phần tử ra và cộng phần tử vào. Cách này mất O(n) thời gian, O(1) bộ nhớ phụ ngoài kết quả.

Mảng cộng dồn cần n phép cộng để dựng và O(n) bộ nhớ. Sau đó mỗi kỳ dùng một phép trừ, tổng cộng n - k + 1 phép trừ để xét mọi kỳ. Cách này cũng mất O(n) cho việc tìm kỳ lớn nhất sau khi đã dựng prefix, và trả lời được nhiều khoảng bất kỳ.

usage_between và compare_previous mất O(1) sau khi dựng prefix, trong khi cộng trực tiếp có thể mất O(n). peak_period và periods_over mất O(n - k + 1) khi k hợp lệ. periods_over cần thêm bộ nhớ cho danh sách ngày vượt ngưỡng.
