import tkinter as tk
from tkinter import ttk, messagebox

processes = []

def add_process():
    try:
        p = {
            "pid": pid_entry.get(),
            "arrival": int(arrival_entry.get()),
            "burst": int(burst_entry.get()),
            "priority": int(priority_entry.get())
        }

        processes.append(p)

        process_list.insert(
            tk.END,
            f"{p['pid']} | AT={p['arrival']} | BT={p['burst']} | Priority={p['priority']}"
        )

        pid_entry.delete(0, tk.END)
        arrival_entry.delete(0, tk.END)
        burst_entry.delete(0, tk.END)
        priority_entry.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Enter valid values")

def round_robin(processes, quantum=2):

    processes = sorted(processes, key=lambda x: x["arrival"])

    remaining = {}
    completion = {}
    gantt = []

    for p in processes:
        remaining[p["pid"]] = p["burst"]

    time = 0
    queue = []
    i = 0

    while queue or i < len(processes):

        while i < len(processes) and processes[i]["arrival"] <= time:
            queue.append(processes[i])
            i += 1

        if not queue:
            time += 1
            continue

        current = queue.pop(0)

        run_time = min(quantum, remaining[current["pid"]])

        start = time
        time += run_time

        gantt.append(
            (current["pid"], start, time)
        )

        remaining[current["pid"]] -= run_time

        while i < len(processes) and processes[i]["arrival"] <= time:
            queue.append(processes[i])
            i += 1

        if remaining[current["pid"]] > 0:
            queue.append(current)
        else:
            completion[current["pid"]] = time

    return completion, gantt


def run_scheduler():

    if len(processes) == 0:
        messagebox.showwarning("Warning", "Add processes first")
        return

    algo = algorithm.get()

    p = processes.copy()

    if algo == "FCFS":
        p = sorted(p, key=lambda x: x["arrival"])

    elif algo == "SJF":
        p = sorted(p, key=lambda x: x["burst"])

    elif algo == "Priority":
        p = sorted(p, key=lambda x: x["priority"])

    result = ""
    gantt = []

    current_time = 0
    total_wt = 0
    total_tat = 0

    result += f"\nAlgorithm: {algo}\n"
    result += "-" * 50 + "\n"

    for proc in p:

        if current_time < proc["arrival"]:
            current_time = proc["arrival"]

        start_time = current_time

        current_time += proc["burst"]

        completion_time = current_time

        turnaround_time = completion_time - proc["arrival"]

        waiting_time = turnaround_time - proc["burst"]

        total_wt += waiting_time
        total_tat += turnaround_time

        gantt.append(
            (proc["pid"], start_time, completion_time)
        )

        result += (
            f"{proc['pid']} "
            f"CT={completion_time} "
            f"WT={waiting_time} "
            f"TAT={turnaround_time}\n"
        )

    avg_wt = total_wt / len(p)
    avg_tat = total_tat / len(p)

    throughput = len(p) / current_time

    cpu_utilization = 100

    result += "\n"
    result += "=" * 50 + "\n"
    result += f"Average Waiting Time: {avg_wt:.2f}\n"
    result += f"Average Turnaround Time: {avg_tat:.2f}\n"
    result += f"Throughput: {throughput:.2f}\n"
    result += f"CPU Utilization: {cpu_utilization}%\n"

    result += "\n\nGantt Chart:\n"

    for item in gantt:
        result += f"[{item[0]} {item[1]}-{item[2]}] "

    output_text.delete("1.0", tk.END)
    output_text.insert("1.0", result)

# GUI

root = tk.Tk()
root.title("CPU Scheduling Visualizer")
root.geometry("900x650")

title = tk.Label(
    root,
    text="CPU Scheduling Visualizer & Performance Analyzer",
    font=("Arial", 16, "bold")
)

title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="PID").grid(row=0, column=0)
tk.Label(frame, text="Arrival").grid(row=0, column=1)
tk.Label(frame, text="Burst").grid(row=0, column=2)
tk.Label(frame, text="Priority").grid(row=0, column=3)

pid_entry = tk.Entry(frame, width=10)
arrival_entry = tk.Entry(frame, width=10)
burst_entry = tk.Entry(frame, width=10)
priority_entry = tk.Entry(frame, width=10)

pid_entry.grid(row=1, column=0)
arrival_entry.grid(row=1, column=1)
burst_entry.grid(row=1, column=2)
priority_entry.grid(row=1, column=3)

tk.Button(
    frame,
    text="Add Process",
    command=add_process
).grid(row=1, column=4, padx=10)

algorithm = ttk.Combobox(
    root,
    values=["FCFS", "SJF", "Priority", "Round Robin"]
)

algorithm.current(0)
algorithm.pack(pady=10)

tk.Button(
    root,
    text="Run Scheduling",
    command=run_scheduler
).pack()

process_list = tk.Listbox(root, height=8)
process_list.pack(
    fill="x",
    padx=20,
    pady=10
)

output_text = tk.Text(root)
output_text.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

root.mainloop()