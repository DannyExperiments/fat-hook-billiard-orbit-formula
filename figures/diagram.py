"""The diagram (6^4,3^3) after deleting its first row and column."""

title = "The fat-hook interface"
subtitle = "Binary adjacency kernel of the trimmed Young diagram"
formula = "Wide width 5  ·  Narrow width 2"
notes = [
    "The example starts with (6^4, 3^3).",
    "Deleting the top row and first column leaves",
    "three wide rows and three narrow rows.",
    "",
    "Teal edges are adjacencies within each rectangle.",
    "Orange edges join the two rows at the interface.",
    "",
    "The narrow first row enters the wide recurrence",
    "by inclusion. In the opposite direction, keep",
    "only the first two wide-row coordinates.",
]
alt = "A fat-hook grid graph with three width-five rows above three width-two rows. Two highlighted edges form the interface."
lines = []
dots = []
labels = []
coords = {(i, j): ((j - 2) * .53, .30 if i < 3 else -.30, (2.5 - i) * .40)
          for i in range(6) for j in range(5 if i < 3 else 2)}
for (i, j), point in coords.items():
    dots.append(('open', point))
    for neighbor in ((i, j + 1), (i + 1, j)):
        if neighbor in coords:
            kind = 'tangent' if i == 2 and neighbor[0] == 3 else 'curve'
            lines.append((kind, [point, coords[neighbor]]))
labels.extend([('Wide', coords[0, 4], 7, -10),
               ('Interface', coords[3, 1], 9, -20),
               ('Narrow', coords[5, 1], 6, -1)])
