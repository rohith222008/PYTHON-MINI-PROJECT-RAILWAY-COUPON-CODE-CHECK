class CouponError(Exception):
    """Base class for all coupon problems."""
    pass


class CouponNotFoundError(CouponError):
    def __init__(self, code):
        super().__init__(f"Code '{code}' does not exist.")


class CouponExpiredError(CouponError):
    def __init__(self, code, expiry):
        super().__init__(f"Code '{code}' expired on {expiry}.")


class CouponUsedError(CouponError):
    def __init__(self, code):
        super().__init__(f"Code '{code}' has already been used (one-time use only).")


class MinimumAmountError(CouponError):
    def __init__(self, code, minimum, amount):
        super().__init__(
            f"Code '{code}' needs a minimum fare of Rs.{minimum}, "
            f"but your fare is Rs.{amount}."
        )