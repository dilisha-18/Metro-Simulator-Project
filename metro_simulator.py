fileName = "metro_data.txt"
file = open(fileName, 'r')

# Importing data
Blue_noida_lis = []
Blue_vaishali_lis = []
Magenta_lis = []
Blue_noida_times = []
Blue_vaishali_times = []
Magenta_times = []

data = file.readlines()
for l in data:
    row = l.strip().split(",")
    line_name, station, nextstation, time, interchange = row
    try:
        time = int(time)
    except:
        time = 0
    if line_name == "Blue_noida":
        Blue_noida_lis.append(station.strip())
        Blue_noida_times.append((station.strip(), (time)))
    elif line_name == "Blue_vaishali":
        Blue_vaishali_lis.append(station.strip())
        Blue_vaishali_times.append((station.strip(),(time)))
    elif line_name == "Magenta":
        Magenta_lis.append(station.strip())
        Magenta_times.append((station.strip(), (time)))

# side functions
def mins_midnight(y):
    h, m = map(int, y.split(":"))
    return h*60 + m

def timeformat(time):
    return f"{time//60:02d}:{time%60:02d}"

def peak_hour(y):
    return (
        mins_midnight('08:00') <= y <= mins_midnight("10:00") or
        mins_midnight("17:00") <= y <= mins_midnight("19:00")
    )

def find_line(station):
    if station in Magenta_lis:
        return "Magenta"
    elif station in Blue_noida_lis:
        return "Blue_noida"
    elif station in Blue_vaishali_lis:
        return "Blue_vaishali"
    return None

def real_line(station):
    if station in Magenta_lis:
        return "Magenta"
    else:
        return "Blue"


def first_metro_time(station, time_list):
    start = mins_midnight("06:00")
    for s, t in time_list:
        if s != station:
            start += t
        else:
            break
    return start


def timing_module(line_name, station, current_time):
    if mins_midnight(current_time) <= mins_midnight("06:00") or mins_midnight(current_time) >= mins_midnight("23:00"):
        return False
    
    
    if line_name == "Blue_noida":
        start = first_metro_time(station, Blue_noida_times)
    elif line_name == "Blue_vaishali":
        start = first_metro_time(station, Blue_vaishali_times)
    else:
        start = first_metro_time(station, Magenta_times)

    t = mins_midnight(current_time)
    freq = 4 if peak_hour(t) else 8
    i = 0
    all_dep_times = []
    while mins_midnight("06:00")<= start + i*freq <= mins_midnight("23:00"):
        all_dep_times.append(i*freq)
        i += 1
    
    future_metros = [j for j in all_dep_times if j >= mins_midnight(current_time)]
    next_time = future_metros[0]
    
    return max(next_time, mins_midnight("06:00"))


# Q1) calculating next metro time
def func1():
    input_line = input("Enter line (Blue/Magenta): ")
    station = input("Enter station: ").strip().upper()
    time = input("Enter time (HH:MM): ")

    current_line = find_line(station)
    if not current_line:
        print("Station not found on any line!")
        return

    x = timing_module(current_line, station, time)
    if not x:
        print("Metro service not available.")
        return

    print(f"Next metro at: {timeformat(x)}")

    freq = 4 if peak_hour(x) else 8
    submetros = [timeformat(x + i*freq) for i in range(1,5)]
    print(f"Subsequent metros: {', '.join(submetros)}")


# Time Between Stations
def time_between_stations(source, dest, line_name, current_time):
    current_mins = mins_midnight(current_time)
    next_train_time = timing_module(line_name, source, current_time)
    

    time_taken = 0
    if line_name == "Magenta":
        lst, times = Magenta_lis, Magenta_times
    elif line_name == "Blue_noida":
        lst, times = Blue_noida_lis, Blue_noida_times
    else:
        lst, times = Blue_vaishali_lis, Blue_vaishali_times

    s_i, d_i = lst.index(source), lst.index(dest)
    step = 1 if s_i <= d_i else -1
    while s_i != d_i:
        time_taken += times[s_i][1]
        s_i += step

    return next_train_time - current_mins + time_taken


# Same Line Planner
def same_line_planner(source, dest, current_time):
    line_name = find_line(source)
    travel_time = time_between_stations(source, dest, line_name, current_time)
    start_time = timing_module(line_name, source, current_time)
    end_time = timeformat(start_time + travel_time)

    print(f"Start at {source}, {real_line(source)} line")
    print(f"Next metro at {timeformat(start_time)}")
    print(f"Reach {dest} at {end_time}")
    print(f"Travel time = {travel_time} mins")


# Different Line Planner
def diff_line_planner(source, dest, current_time):
    interchange_time = 5
    possible_interchanges = list(set(Blue_noida_lis) & set(Magenta_lis))

    best = None
    best_time = float('inf')

    for i in possible_interchanges:
        t1 = time_between_stations(source, i, find_line(source), current_time) + interchange_time
        new_time = timeformat(mins_midnight(current_time) + t1)
        t2 = t1 + time_between_stations(i, dest, find_line(dest), new_time)
        if t2 < best_time:
            best_time = t2
            best = i

    print(f"Start at {source}, {real_line(source)} line")
    print(f"Next metro is at {timeformat(timing_module(find_line(source), source, current_time))}")
    print(f"Arrive at {best} at {new_time}")
    print(f"Interchange at {best} to {real_line(dest)} line")
    print(f"Next metro is at {timeformat(timing_module(find_line(dest), best, new_time))}")
    print(f"Reach {dest} at {timeformat(mins_midnight(new_time)+ time_between_stations(i, dest, find_line(dest), new_time))}")
    print(f"Total travel time = {t2} mins")

#Q2) Finding best route
def func2():
    try:
        source = input("Enter source: ").strip(" ").upper()
        dest = input("Enter destination: ").strip(" ").upper()
        time = input("Enter start time(HH:MM): ")

        if find_line(source) == find_line(dest):
            same_line_planner(source, dest, time)
        else:
            diff_line_planner(source, dest, time)
    except:
        print("Invalid data")

# RUN PROGRAM
print('''HELLO AND WELCOME TO METRO HELPER. HOW MAY I HELP YOU? \n a) Next metro timing \n b) Journey planner''')
user_input = input("Enter:").lower()
if user_input == "a":
    func1()
elif user_input == "b":
    func2()
else:
    print("Invalid input, please enter a or b")

print("THANK YOU")