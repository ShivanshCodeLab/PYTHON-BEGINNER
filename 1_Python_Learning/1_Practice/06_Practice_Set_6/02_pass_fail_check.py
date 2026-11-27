# Question: Check if a student passed (total >= 40% and each of 3 subjects >= 33%).
m1, m2, m3 = 45, 50, 38
total_pct = (m1 + m2 + m3) / 3
if total_pct >= 40 and m1 >= 33 and m2 >= 33 and m3 >= 33:
    print("Pass")
else:
    print("Fail")
