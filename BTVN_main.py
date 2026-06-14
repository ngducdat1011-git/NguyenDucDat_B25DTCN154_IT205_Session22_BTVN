import logging


def show_devices(devices):
    if not devices:
        print("\n[Thông báo]: Hệ thống hiện chưa có dữ liệu thiết bị nào!")
        return

    print("\n" + "=" * 85)
    print("DANH SÁCH THIẾT BỊ GIÁM SÁT")
    print("=" * 85)
    print(f"{'Mã TB':<8}{'Vị trí':<22}{'Chỉ số cũ':>12}{'Chỉ số mới':>12}{'Tiêu thụ (kWh)':>16}{'Trạng thái':>15}")
    print("-" * 85)
    for device in devices:
        consumption = device['new_index'] - device['old_index']
        print(f"{device['id']:<8}{device['location']:<22}"
              f"{device['old_index']:>12,}{device['new_index']:>12,}"
              f"{consumption:>16,}{device['status']:>15}")
    print("=" * 85)


def update_indices(devices):
    print("\nCẬP NHẬT CHỈ SỐ ĐIỆN")
    device_id = input("Nhập mã thiết bị: ").strip().upper()

    target_device = None
    for device in devices:
        if device['id'] == device_id:
            target_device = device
            break

    if target_device is None:
        print(f"[Lỗi] (ERR-E01): Không tìm thấy mã thiết bị {device_id} trong hệ thống! Thao tác bị hủy!")
        logging.error(f"ERR-E01 - Cập nhật chỉ số thất bại: không tìm thấy mã thiết bị {device_id}.")
        return

    while True:
        try:
            old_index = int(input("Nhập chỉ số cũ: "))
            new_index = int(input("Nhập chỉ số mới: "))
        except ValueError:
            print("[Lỗi]: Chỉ số điện phải là số nguyên! Vui lòng nhập lại.")
            continue

        if old_index < 0 or new_index < 0:
            print("[Lỗi]: Chỉ số điện phải là số lớn hơn hoặc bằng 0! Vui lòng nhập lại.")
            continue

        if new_index < old_index:
            print("[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ! Vui lòng nhập lại.")
            logging.error(
                f"ERR-E02 - Thiết bị {device_id}: chỉ số mới ({new_index}) nhỏ hơn chỉ số cũ ({old_index})."
            )
            continue

        target_device['old_index'] = old_index
        target_device['new_index'] = new_index
        print(f"[Thành công]: Thiết bị {device_id} đã được cập nhật số liệu mới")
        logging.info(f"Thiết bị {device_id} đã được cập nhật chỉ số: {old_index} -> {new_index}.")
        break


def activate_overload_alert(devices):
    print("\n- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO")
    device_id = input("Nhập mã thiết bị cần duyệt: ").strip().upper()

    target_device = None
    for device in devices:
        if device['id'] == device_id:
            target_device = device
            break

    if target_device is None:
        print(f"[Lỗi] (ERR-E01): Không tìm thấy mã thiết bị {device_id} trong hệ thống! Thao tác bị hủy!")
        logging.error(f"ERR-E01 - Kích hoạt cảnh báo thất bại: không tìm thấy mã thiết bị {device_id}.")
        return

    if target_device['status'] == 'Overload':
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        logging.error(f"ERR-E04 - Thiết bị {device_id} đã ở trạng thái OVERLOAD từ trước, không thể kích hoạt lại.")
        return

    consumption = target_device['new_index'] - target_device['old_index']
    print(f"Tìm thấy thiết bị tại: {target_device['location']} (Lượng tiêu thụ: {consumption} kWh)")

    if consumption > 5000:
        target_device['status'] = 'Overload'
        logging.warning(
            f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!"
        )
        print(f"[Thành công]: Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD!")
    else:
        print(f"[Thông báo]: Thiết bị {device_id} vẫn trong ngưỡng an toàn "
              f"(Lượng tiêu thụ: {consumption} kWh), không cần kích hoạt cảnh báo!")
        logging.info(f"Thiết bị {device_id} vẫn trong ngưỡng an toàn (Lượng tiêu thụ: {consumption} kWh).")


def calculate_energy_financials(devices):
    total_consumption = 0
    for device in devices:
        total_consumption += device['new_index'] - device['old_index']

    UNIT_PRICE = 3000

    if total_consumption >= 50000:
        discount_percent = 3
    else:
        discount_percent = 0

    total_cost_before_discount = total_consumption * UNIT_PRICE
    total_cost_after_discount = total_cost_before_discount * (1 - discount_percent / 100)

    return (total_consumption, discount_percent, total_cost_after_discount)


def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]

    while True:
        print("\nSMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("[Lỗi]: Vui lòng nhập số nguyên từ 1 đến 5!")
            logging.error("Người dùng nhập sai kiểu dữ liệu tại Menu (không phải số nguyên).")
            continue

        if choice == 1:
            show_devices(devices)
        elif choice == 2:
            update_indices(devices)
        elif choice == 3:
            activate_overload_alert(devices)
        elif choice == 4:
            total_consumption, discount_percent, total_cost = calculate_energy_financials(devices)
            print("\n- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG")
            print(f"+ Tổng lượng điện tiêu thụ thực tế: {total_consumption:,} kWh")
            print(f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount_percent}%")
            print(f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {total_cost:,.0f} VND")
            logging.info(
                f"Báo cáo tài chính: Tổng tiêu thụ = {total_consumption:,} kWh, "
                f"Chiết khấu = {discount_percent}%, Tổng chi phí = {total_cost:,.0f} VND."
            )
        elif choice == 5:
            print("\nCảm ơn đã sử dụng SMART ENERGY MONITOR! Hẹn gặp lại!")
            logging.info("Người dùng thoát chương trình.")
            break
        else:
            print("[Lỗi]: Vui lòng chọn chức năng từ 1 đến 5!")
            logging.warning(f"Người dùng nhập lựa chọn menu không hợp lệ: {choice}.")


if __name__ == "__main__":
    main()