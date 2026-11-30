def apply_coupon(total_amount, coupon_code):
    if coupon_code == "SAVE20" and total_amount >= 500:
        return total_amount * 0.80
    return total_amount
