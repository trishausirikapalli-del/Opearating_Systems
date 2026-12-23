
processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

processes.sort(key=lambda x: x[1])

ct = 0
total_wt = 0
total_tat = 0

print("FCFS")
print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

for pid, at, bt, pr in processes:

    if ct < at:
        ct = at

    ct = ct + bt

    wt = ct - at - bt
    tat = ct - at

    total_wt += wt
    total_tat += tat

    print(pid, "\t", at, "\t", bt, "\t",
          pr, "\t", ct, "\t", wt, "\t", tat)

n = len(processes)

print("\nAverage WT:", total_wt / n)
print("Average TAT:", total_tat / n)
