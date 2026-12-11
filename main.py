from coupons import load_coupons, save_coupons, apply_coupon
from errors import CouponError


def main():
    coupons = load_coupons()

    while True:
        print("\n===== Railway Discount Code Checker =====")
        print("1. Apply a discount code")
        print("2. Show all codes")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            code = input("Enter discount code: ").strip()
            try:
                fare = float(input("Enter ticket fare (Rs.): "))
            except ValueError:
                print("Please enter a valid number for the fare.")
                continue

            try:
                discount, final = apply_coupon(code, fare, coupons)
                save_coupons(coupons)
                print(f"\nCode applied successfully!")
                print(f"Discount : Rs.{discount:.2f}")
                print(f"Final fare: Rs.{final:.2f}")
            except CouponError as e:
                print(f"\nCode rejected: {e}")

        elif choice == "2":
            for code, c in coupons.items():
                status = "USED" if c["used"] else "available"
                print(f"{code:10} {c['type']:15} {c['percent']}% off  "
                      f"expires {c['expiry']}  min Rs.{c['min_amount']}  [{status}]")

        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()