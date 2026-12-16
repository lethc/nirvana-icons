"""Path helpers shared by the rounded action icon drawings."""


def rect(x, y, width, height, radius):
    """A rounded rectangle as path data, so the soft body and its outline share one shape."""
    r = radius
    return (f'M{x+r} {y}H{x+width-r}A{r} {r} 0 0 1 {x+width} {y+r}V{y+height-r}A{r} {r} 0 0 1 {x+width-r} {y+height}'
            f'H{x+r}A{r} {r} 0 0 1 {x} {y+height-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}z')


def circle(cx, cy, r):
    return f'M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'


def body(path, kind='s'):
    """A faint filled body plus its outline."""
    return [('nf' if kind == 'n' else 'f', path), (kind, path)]


FRAME = rect(3.5, 4.5, 17, 15, 3.5)
