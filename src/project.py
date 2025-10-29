import sys
import csv

class Robot:
    def __init__(self, robot_id):
        self.robotID = robot_id
        self.telemetry = []


database_path = "data/smart_factory_robots.csv"


class RobotAnalyzer:
    def __init__(self):
        self.robots = []

    def avg_speed(self, v1, v2):
        return NotImplemented

    def top_speed(self, k):
        return NotImplemented

    def idle_ratio(self, minimum, maximum):
        return NotImplemented

    def collisions(self, t1, t2):
        return NotImplemented

    def deadlocks(self, w):
        return NotImplemented

    def dominance(self):
        return NotImplemented

    def iceberg(self, k, s):
        return NotImplemented

    def similar_robots(self, theta):
        return NotImplemented

    def proximity_events(self, d):
        return NotImplemented

    def lagged_corr(self, a, b, l):
        return NotImplemented

    def parse_command(self, command: str):
        s = command.strip()
        parts = s.split()
        cmd = parts[0]
        args = parts[1:]
        def arg_count(expected):
            if len(args) != expected:
                return f"Error: '{cmd}' expects {expected} argument(s), got {len(args)}."
            return None

        def to_int(name, value):
            try:
                return int(value)
            except ValueError:
                raise ValueError(f"Error: '{name}' must be an integer (got '{value}').")

        def to_float(name, value):
            try:
                return float(value)
            except ValueError:
                raise ValueError(f"Error: '{name}' must be a number (got '{value}').")
        try:
            if cmd == "avg_speed":
                err = arg_count(2)
                if err: return err
                v1 = to_float("V1", args[0])
                v2 = to_float("V2", args[1])
                return self.avg_speed(v1, v2)
            elif cmd == "top_speed":
                err = arg_count(1)
                if err: return err
                k = to_float("K", args[0])
                return self.top_speed(k)
            elif cmd == "idle_ratio":
                err = arg_count(2)
                if err: return err
                minimum = to_float("MIN", args[0])
                maximum = to_float("MAX", args[1])
                return self.idle_ratio(minimum, maximum)
            elif cmd == "collisions":
                err = arg_count(2)
                if err: return err
                t1 = to_int("T1", args[0])
                t2 = to_int("T2", args[1])
                return self.collisions(t1, t2)
            elif cmd == "deadlocks":
                err = arg_count(1)
                if err: return err
                w = to_int("W", args[0])
                return self.deadlocks(w)
            elif cmd == "dominance":
                return self.dominance()
            elif cmd == "iceberg":
                err = arg_count(2)
                if err: return err
                k = to_int("K", args[0])
                s = to_float("S", args[1])
                return self.iceberg(k, s)
            elif cmd == "similar_robots":
                err = arg_count(1)
                if err: return err
                theta = to_float("Θ", args[0])
                return self.similar_robots(theta)
            elif cmd == "proximity_events":
                err = arg_count(1)
                if err: return err
                d = to_float("D", args[0])
                return self.proximity_events(d)
            elif cmd == "lagged_corr":
                err = arg_count(3)
                if err: return err
                a = args[0]
                b = args[1]
                l = to_int("L", args[2])
                return self.lagged_corr(a, b, l)
            elif cmd == "exit":
                print("Thanks for using the Robot Simulator!")
                sys.exit(0)
            else:
                return f"Error: unknown command '{cmd}'. Type 'help' to see available commands."
        except ValueError as ve:
            return str(ve)

    def build_database(self):
        try:
            with open(database_path, "r") as f:
                reader = csv.reader(f)
                next(reader, None)  # skip the header
                for line in reader:
                    telemetry = {
                        "current_time": float(line[1]),
                        "current_time_step": int(line[2]),
                        "px": float(line[3]),
                        "py": float(line[4]),
                        "pz": float(line[5]),
                        "vx": float(line[6]),
                        "vy": float(line[7]),
                        "goal_status": line[8],
                        "idle": line[9].strip().lower() == "true",
                        "linear": line[10].strip().lower() == "true",
                        "rotational": line[11].strip().lower() == "true",
                        "deadlock": line[12].strip().lower() == "true",
                        "body_contact": line[13].strip().lower() == "true"
                    }
                    existing = False
                    for robot in self.robots:
                        if robot.robotID == line[0]:
                            #print("Robot " + robot.robotID + " is already in the database. Appending telemetry...")
                            existing = True
                            robot.telemetry.append(telemetry)
                            break
                    if not existing:
                        print("Robot " + line[0] + " is not in the database. Creating new robot...")
                        new_robot = Robot(line[0])
                        new_robot.telemetry.append(telemetry)
                        self.robots.append(Robot(line[0]))
            print(f"Loaded {len(self.robots)} robots successfully.")
            return True
        except FileNotFoundError:
            print("Error: data/smart_factory_robots.csv not found.")
            return False
        except Exception as e:
            print(e)
            return False


def main():
    help_message = '''
            Available commands:
                avg_speed V1 V2
                top_speed K
                idle_ratio D
                collisions T1 T2
                deadlocks W
                dominance
                iceberg K S
                similar_robots Θ
                proximity_events D
                lagged_corr A B L
                exit
    '''

    print("Welcome to the Robot Simulator!")
    print("Initializing analyzer...")
    analyzer = RobotAnalyzer()
    print("Initializing database...")
    database = analyzer.build_database()
    if database:
        print("Database initialized!")
    else:
        print("Database not initialized! Exiting...")
        sys.exit()
    while True:
        print(help_message)
        command = input("What would you like to do? \n")
        result = analyzer.parse_command(command)
        print("Command: ", command, " returned:")
        print(result)


if __name__ == "__main__":
    main()