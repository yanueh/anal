def analyze(price, tf="M5"):
    if tf == "M5":
        sl_pips = 5
    elif tf == "M15":
        sl_pips = 10
    else:
        sl_pips = 20

    # logic arah (simple tapi konsisten)
    if int(price) % 2 == 0:
        side = "BUY"
        sl = price - sl_pips
        tp = price + (sl_pips * 2)
        trend = "Bullish"
    else:
        side = "SELL"
        sl = price + sl_pips
        tp = price - (sl_pips * 2)
        trend = "Bearish"

    return {
        "trend": trend,
        "side": side,
        "entry": price,
        "sl": round(sl, 2),
        "tp": round(tp, 2),
        "sl_pips": sl_pips
    }