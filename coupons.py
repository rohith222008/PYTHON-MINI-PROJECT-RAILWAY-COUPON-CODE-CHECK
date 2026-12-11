from datetime import date, datetime
from errors import (CouponNotFoundError, CouponExpiredError,
                    CouponUsedError, MinimumAmountError)

FILE_NAME = "railway.txt"


def load_coupons():
    """Read railway.txt and return a dictionary of coupons."""
    coupons = {}
    with open(FILE_NAME, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            code, kind, percent, expiry, min_amount, used = line.split(",")
            coupons[code.upper()] = {
                "type": kind,
                "percent": int(percent),
                "expiry": datetime.strptime(expiry, "%Y-%m-%d").date(),
                "min_amount": int(min_amount),
                "used": used == "yes",
            }
    return coupons


def save_coupons(coupons):
    """Write coupons back so 'used' status is remembered."""
    with open(FILE_NAME, "w") as f:
        f.write("# code,type,percent,expiry,min_amount,used\n")
        for code, c in coupons.items():
            f.write(f"{code},{c['type']},{c['percent']},{c['expiry']},"
                    f"{c['min_amount']},{'yes' if c['used'] else 'no'}\n")


def check_coupon(code, fare, coupons):
    """Raise a specific error if the code is not valid."""
    code = code.upper()

    if code not in coupons:
        raise CouponNotFoundError(code)

    c = coupons[code]

    if c["expiry"] < date.today():
        raise CouponExpiredError(code, c["expiry"])

    if c["used"]:
        raise CouponUsedError(code)

    if fare < c["min_amount"]:
        raise MinimumAmountError(code, c["min_amount"], fare)

    return c


def apply_coupon(code, fare, coupons):
    """Validate the code, apply the discount and mark it as used."""
    c = check_coupon(code, fare, coupons)
    discount = fare * c["percent"] / 100
    c["used"] = True
    return discount, fare - discount