with open("/Users/josephinesmith/Documents/advent-of-code/input-day2.txt", "r") as file:
    robot_program_list = file.readlines()

waypoint_colours = ["r", "o", "y", "g", "b", "v"]

robot_program_input = robot_program_list[0]
robot_program_string = robot_program_input.strip()


robot_program = list(robot_program_string)

waypoint = waypoint_colours * 3000


steps = 0

for robot_program_color in robot_program:

    if robot_program_color == waypoint[1]:
        steps = steps + 1
        waypoint = waypoint[1:]
        

    elif robot_program_color == waypoint[2]:
        steps = steps + 2
        waypoint = waypoint[2:]
        

    elif robot_program_color == waypoint[3]:
        steps = steps + 3
        waypoint = waypoint[3:]
        

    elif robot_program_color == waypoint[4]:
            steps = steps + 4
            waypoint = waypoint[4:]
            

    elif robot_program_color == waypoint[5]:
            steps = steps + 5
            waypoint = waypoint[5:]
        

    elif robot_program_color == waypoint[0]:
            steps = steps + 6
            waypoint = waypoint[6:]
           

    else:
          continue 

print(steps)
