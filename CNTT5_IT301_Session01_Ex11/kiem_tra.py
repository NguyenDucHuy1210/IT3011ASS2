from giam_gia import discounted_price, apply_discount_in_place, discounted_copy, total_after_discount
prices = [259000, 99000, 1490000, 1500]
print(f"Giá 259.000đ giảm 15%: {discounted_price(259000, 15)}")
preview = discounted_copy(prices, 15)
print(f"Xem trước: {preview} | giá gốc: {prices}")
print(f"Tổng nếu mua mỗi món một cái: {total_after_discount(prices, 15)}")
result = apply_discount_in_place(prices, 15)
print(f"Áp dụng tại chỗ trả về: {result}")
print(f"Giá sau khi áp dụng: {prices}")
empty_prices = []
print(f"Gian hàng trống: {discounted_copy(empty_prices, 15)} {total_after_discount(empty_prices, 15)}")
try:
    discounted_price(100000, 95)
except ValueError as error:
    print(f"Giảm 95%: {error}")