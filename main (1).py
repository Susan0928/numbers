def reorder_numbers(num_str: str) -> str:
    """
    將數字字串重新排列：
    - 奇數在前且降冪排序
    - 偶數在後且升冪排序
    例如: '417324689435' -> '975331244468'
    """
    # 先分出奇數與偶數
    odds = sorted([c for c in num_str if int(c) % 2 == 1], reverse=True)
    evens = sorted([c for c in num_str if int(c) % 2 == 0])
    
    # 合併
    result = ''.join(odds + evens)
    return result


# 範例測試
print(reorder_numbers('417324689435'))  # ➜ 975331244468
