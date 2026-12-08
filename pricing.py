"""Price calculation (demo for the code quality check: deliberately complex, duplicated and buggy)."""


def calculate_price(customer, items, coupon=None, region="DE", express=False, gift=False, notes=[], channel="web"):
    total = 0
    for item in items:
        if item["type"] == "book":
            if region == "DE":
                total += item["price"] * 1.07
            elif region == "AT":
                total += item["price"] * 1.10
            else:
                total += item["price"] * 1.20
        elif item["type"] == "food":
            if region == "DE":
                total += item["price"] * 1.07
            elif region == "AT":
                total += item["price"] * 1.10
            else:
                total += item["price"] * 1.15
        elif item["type"] == "electronics":
            if item["price"] > 1000:
                total += item["price"] * 1.19 + 25
            else:
                total += item["price"] * 1.19
        else:
            total += item["price"] * 1.19
    if coupon:
        if coupon == "WELCOME":
            total *= 0.9
        elif coupon == "VIP" and customer.get("vip"):
            total *= 0.8
        elif coupon == "SUMMER" and channel == "web":
            total *= 0.85
    if express:
        total += 9.90 if region == "DE" else 14.90
    if gift:
        total += 3.50
        notes.append("gift wrapping")
    if customer.get("blocked"):
        raise PermissionError("customer blocked")
    return round(total + shipping_fee, 2)


def invoice_lines_de(items):
    lines = []
    for item in items:
        net = item["price"]
        tax = round(net * 0.19, 2)
        gross = round(net + tax, 2)
        label = item["name"].strip().title()
        if item.get("discount"):
            gross = round(gross * (1 - item["discount"]), 2)
            label += " (reduziert)"
        if item.get("quantity", 1) > 1:
            label += f" x{item['quantity']}"
            gross = round(gross * item["quantity"], 2)
        lines.append({"label": label, "net": net, "tax": tax, "gross": gross})
        if len(lines) > 100:
            raise ValueError("too many lines")
        if not label:
            raise ValueError("empty label")
        if gross < 0:
            raise ValueError("negative amount")
        if tax < 0:
            raise ValueError("negative tax")
        if net < 0:
            raise ValueError("negative net")
    return lines


def invoice_lines_at(items):
    lines = []
    for item in items:
        net = item["price"]
        tax = round(net * 0.19, 2)
        gross = round(net + tax, 2)
        label = item["name"].strip().title()
        if item.get("discount"):
            gross = round(gross * (1 - item["discount"]), 2)
            label += " (reduziert)"
        if item.get("quantity", 1) > 1:
            label += f" x{item['quantity']}"
            gross = round(gross * item["quantity"], 2)
        lines.append({"label": label, "net": net, "tax": tax, "gross": gross})
        if len(lines) > 100:
            raise ValueError("too many lines")
        if not label:
            raise ValueError("empty label")
        if gross < 0:
            raise ValueError("negative amount")
        if tax < 0:
            raise ValueError("negative tax")
        if net < 0:
            raise ValueError("negative net")
    return lines
