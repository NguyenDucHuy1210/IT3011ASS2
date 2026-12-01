from van_don import normalize_code, has_duplicate_v1, has_duplicate_v2, print_check_message
def check(title, condition):
    if condition:
        print(f"ĐẠT - {title}")
    else:
        print(f"KHÔNG ĐẠT - {title}")
def main():
    original = ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]
    check("1. Chuẩn hóa mã trùng", has_duplicate_v1(original) and has_duplicate_v2(original))
    check("2. Hai giải pháp cho kết quả giống nhau", has_duplicate_v1(original) == has_duplicate_v2(original))
    two_ends = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    check("3. Trùng ở hai đầu", has_duplicate_v1(two_ends) and has_duplicate_v2(two_ends))
    unchanged = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    before = unchanged[:]
    has_duplicate_v1(unchanged)
    has_duplicate_v2(unchanged)
    check("4. Không sửa list đầu vào", unchanged == before)
    check("5. Lô 1 vận đơn", not has_duplicate_v1(["SPX0001"]) and not has_duplicate_v2(["SPX0001"]))
    check("6. Lô rỗng", print_check_message([]) == "Chưa có vận đơn để in.")
    codes_100000 = [f"SPX{i:06d}" for i in range(100000)]
    check("7. Lô 100.000 mã không trùng", not has_duplicate_v1(codes_100000) and not has_duplicate_v2(codes_100000))
if __name__ == "__main__":
    main()