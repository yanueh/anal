def lot_calc(balance, sl_pips):
    risk_percent = 0.02  # 2%
    risk_money = balance * risk_percent
    lot = risk_money / (sl_pips * 10)
    return round(max(lot, 0.01), 2)