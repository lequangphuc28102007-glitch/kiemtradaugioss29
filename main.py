from models import Spellblade, VolcanoZone, apply_battleground_effect


def main():
    current_hero = None
    while True:

        print("\n===== RPG SYSTEM MENU =====")
        print("1. Khởi tạo Ma kiếm sĩ Spellblade & và xem MRO")
        print("2. Giao tranh & kích hoạt chiến trường")
        print("0. Thoát")

        choice = input("nhập vào lựa chọn:")

        match choice:
            case "1":
                hp = int(input("nhập số lượng máu cơ bản (hp):"))
                strength = int(input("nhập chỉ số sức mạnh (strength):"))

                current_hero = Spellblade(hp, strength)

                total_hp = current_hero + current_hero

                print("[thành công]: khởi tạo nhân vật spellblade thành công!")
                print(f"MRO: {Spellblade.__mro__}") 
                print(f"tổng HP = {total_hp}")

            case "2":

                if current_hero is None:
                    print("chưa khởi tạo nhân vật!")
                    continue

                damage = current_hero.attack_enemy()
                print(f"sát thương đã gây ra: {damage}")

                volcano = VolcanoZone()
                apply_battleground_effect(volcano, current_hero)

            case "0":
                print("đã thoát")
                break
            
            case _:
                print("lựa chọn không hợp lệ")
if __name__ == "__main__":
    main()
