def calculate_gst_penalty(delay_days, tax_amount, is_nil_return):
    """
    GST Late Filing Penalty Calculator
    delay_days: कितने दिन late हुआ (int)
    tax_amount: टैक्स अमाउंट (float)
    is_nil_return: True या False
    """

    # Late fee rate तय करना
    if is_nil_return:
        late_fee_per_day = 20
    else:
        late_fee_per_day = 50

    # Late fee calculation
    late_fee = delay_days * late_fee_per_day

    # Interest calculation (18% per year)
    interest = (tax_amount * 0.18 / 365) * delay_days

    # Total amount
    total_penalty = late_fee + interest

    # Result dictionary
    result = {
        "delay_days": delay_days,
        "late_fee": round(late_fee, 2),
        "interest": round(interest, 2),
        "total_penalty": round(total_penalty, 2)
    }

    return result


# ===== Example Test =====
if __name__ == "__main__":
    data = calculate_gst_penalty(
        delay_days=10,
        tax_amount=10000,
        is_nil_return=False
    )

    print("GST Late Filing Penalty Result:")
    print(data)
