def normalize_code(code):
    return code.strip().upper()
def has_duplicate_v1(codes):
    for i in range(len(codes)):
        code_i = normalize_code(codes[i])
        for j in range(i + 1, len(codes)):
            if code_i == normalize_code(codes[j]):
                return True
    return False
def has_duplicate_v2(codes):
    normalized_codes = []
    for code in codes:
        normalized_codes.append(normalize_code(code))
    normalized_codes.sort()
    for i in range(len(normalized_codes) - 1):
        if normalized_codes[i] == normalized_codes[i + 1]:
            return True
    return False
def print_check_message(codes):
    if len(codes) == 0:
        return "Chưa có vận đơn để in."
    if has_duplicate_v2(codes):
        return "Phát hiện mã vận đơn trùng, dừng in."
    return f"Không có mã trùng, in {len(codes)} vận đơn."
if __name__ == "__main__":
    lot_5 = ["SPX0001", "SPX0002", "SPX0003", "SPX0004", "SPX0005"]
    lot_nhap_tay = ["SPX0001", " spx0002", "SPX0003", "SPX0002 ", "SPX0005"]
    lot_hai_dau = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    lot_1 = ["SPX0001"]
    lot_rong = []
    print(f"Lô 5 vận đơn: {has_duplicate_v1(lot_5)} {has_duplicate_v2(lot_5)} | {print_check_message(lot_5)}")
    print(f"Lô nhập tay: {has_duplicate_v1(lot_nhap_tay)} {has_duplicate_v2(lot_nhap_tay)} | {print_check_message(lot_nhap_tay)}")
    print(f"Trùng ở hai đầu: {has_duplicate_v1(lot_hai_dau)} {has_duplicate_v2(lot_hai_dau)}")
    print(f"Lô sau khi kiểm tra: {lot_hai_dau}")
    print(f"Lô 1 vận đơn: {print_check_message(lot_1)}")
    print(f"Lô rỗng: {print_check_message(lot_rong)}")