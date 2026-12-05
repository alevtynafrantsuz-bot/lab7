def point_in_circle(x, y, xc, yc, r):
    belongs = (x - xc) ** 2 + (y - yc) ** 2 <= r ** 2
    return ("NO", "YES")[belongs]

x = float(input())
y = float(input())
xc = float(input())
yc = float(input())
r = float(input())

print(point_in_circle(x, y, xc, yc, r))
