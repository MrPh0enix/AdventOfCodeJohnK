

with open('test.txt', 'r') as file:
    input = file.read()
    input = input.split('\n')

points = []
for i in input:
    (x, y) = i.split(',')

    points.append((int(x), int(y)))
xmax = 0
ymax = 0
for i in points:
    if i[0] > xmax:
        xmax = i[0]
    if i[1] > ymax:
        ymax = i[1]
xmax += 1
ymax += 1


def is_inside(x, y):

    inside = False
    n = len(points)

    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i+1) % n]

        if ((y1 > y) != (y2 > y)):
            x_intersect = (x2 - x1)*(y - y1) / (y2 - y1 + 1e-12) + x1
            if x < x_intersect:
                inside = not inside
    
    return inside


inside_points = []
for x in range(0, xmax + 1):
    for y in range(0, ymax + 1):
        if is_inside(x, y):
            inside_points.append((x, y))


n = len(points)
maxArea = 0
for i in range(n):
    for j in range(i+1, n):
        x = abs(points[i][0] - points[j][0]) + 1
        y = abs(points[i][1] - points[j][1]) + 1
        area = x * y
        if area <= maxArea:
            continue
        elif (area > maxArea):
            all_inside = True
            for l in range(points[i][0], points[j][0]+1):
                for m in range(points[i][1], points[j][1]+1):
                    if not (l, m) in inside_points:
                        all_inside = False
            
            if all_inside:
                maxArea = area

print(maxArea)

