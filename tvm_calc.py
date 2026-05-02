# DSC2608 TVM Calculator | UNISA BCom Business Informatics
# Goal: Quant Dev at RMB 2029

def future_value(pv, rate, periods):
    """FV = PV * (1 + r)^n"""
    return pv * (1 + rate) ** periods

def present_value_annuity(pmt, rate, periods):
    """PV of ordinary annuity"""
    return pmt * (1 - (1 + rate) ** -periods) / rate

# Test: DSC2608 2024 Q2 example
pmt = 2000
i_monthly = 0.12 / 12
n = 5 * 12
pv = present_value_annuity(pmt, i_monthly, n)
print(f"PV of annuity = R{pv:.2f}")
# Should print: R90,073.45
