#!/usr/bin/env python3
"""Printable cases for a XIAO ESP32-S3 + Wio-SX1262 stack with header pins.

Change the numbers in P, HOUSE and SHED, then run it. It writes stl/ and step/ next to this file.
Needs Python with cadquery. No part needs supports.

    python make_enclosures.py                 every part
    python make_enclosures.py shed_base       only the parts you name

Axes: the USB plug enters at -X. Z is up from the print bed. Everything is in millimetres.
"""
import sys
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).parent

P = {
    'wall': 2.4, 'floor': 3.0, 'lid': 3.0,
    'lip_height': 1.25, 'lip_thickness': 1.3, 'lip_gap': 0.4,
    'ear_radius': 5.3,
    'm3_clearance': 3.5,             # an M3 screw slides through
    'm3_pilot': 2.7,                 # an M3 screw cuts its own thread
    'pilot_depth': 14.0,
    # The board, standing on a post between its two rows of header pins
    'board_length': 21.0,
    'pin_strip_gap': 12.8,           # measured between the two black plastic strips
    'post_gap': 0.25,                # per side, between post and strip
    'pin_drop': 8.5,                 # underside of the board to the pin tips
    'pin_clearance': 2.5,            # free space below the pin tips
    'tape': 1.1,                     # foam tape between post and board
    'pcb': 1.3,
    'post_setback': 7.0,             # clears the solder bumps behind the USB socket
    'stop_width': 6.0,
}

HOUSE = {
    'length': 72.0, 'width': 52.0, 'height': 28.0,
    'board': (-20.5, 0.0),
    # Openings in the -X wall, open at the top. A tab on the lid closes each one down to 'lid_tab'.
    'openings': [{'y': 0.0, 'width': 15.0, 'bottom': 10.5, 'lid_tab': 21.5}],      # USB plug
    'long_screws': True,             # M3 x 35 right through, with nuts
}
SHED = {
    'length': 122.0, 'width': 60.0, 'height': 28.0,
    'board': (-45.5, 0.0),
    'openings': [{'y': 0.0, 'width': 15.0, 'bottom': 10.5, 'lid_tab': 21.5},       # USB plug
                 {'y': -21.5, 'width': 5.0, 'bottom': 16.5, 'lid_tab': 21.0}],     # battery wire
    'long_screws': False,            # M3 x 12 into the plastic
    # Adafruit 1609 half-size Perma-Proto: 81 x 51 mm, two holes 73.7 mm apart
    'proto': {'x': 16.0, 'spacing': 73.7, 'standoff': 5.0},
    # Tabs for hanging it on a wall stud, for #8 wood screws
    'wall_tabs': {'length': 17.0, 'width': 24.0, 'thickness': 4.0, 'hole': 4.6},
}


def block(x, y, z, cx=0, cy=0, cz=0):
    """A box centred on (cx, cy, cz)."""
    return cq.Workplane('XY').box(x, y, z).translate((cx, cy, cz)).val()


def rod(radius, height, x, y, z0):
    """An upright cylinder standing on z0."""
    return cq.Solid.makeCylinder(radius, height, cq.Vector(x, y, z0))


def ears(c):
    x, y = c['length']/2 - 10.0, c['width']/2 + 3.65
    return [(sx*x, sy*y) for sx in (-1, 1) for sy in (-1, 1)]


def cut_openings(solid, c):
    for o in c['openings']:
        top = c['height'] + 8.0
        solid = solid.cut(block(P['wall'] + 5.0, o['width'], top - o['bottom'],
                                -c['length']/2, o['y'], (o['bottom'] + top)/2))
    return solid


def board_post(x, y, z0):
    """Fits between the pin rows and carries the board. The stop at +X takes the push of the plug."""
    height = P['pin_drop'] + P['pin_clearance'] - P['tape']
    front = -P['board_length']/2 + P['post_setback']
    stop = P['board_length']/2 + 0.4
    post = block(stop - front, P['pin_strip_gap'] - 2*P['post_gap'], height,
                 x + (stop + front)/2, y, z0 + height/2)
    stop_height = height + P['tape'] + P['pcb'] + 0.3
    return post.fuse(block(2.5, P['stop_width'], stop_height, x + stop + 1.25, y, z0 + stop_height/2))


def base(c):
    L, W, H, wall, floor = c['length'], c['width'], c['height'], P['wall'], P['floor']
    shell = block(L, W, H, 0, 0, H/2)
    shell = shell.cut(block(L - 2*wall, W - 2*wall, H, 0, 0, floor + H/2))
    shell = cut_openings(shell, c)
    for x, y in ears(c):
        shell = shell.fuse(rod(P['ear_radius'], 5.0, x, y, 0))
        shell = shell.fuse(rod(P['ear_radius'] - 0.9, H - 5.0, x, y, 5.0))
        if c['long_screws']:
            shell = shell.cut(rod(P['m3_clearance']/2, H + 2, x, y, -1))
        else:
            shell = shell.cut(rod(P['m3_pilot']/2, P['pilot_depth'] + 1, x, y, H - P['pilot_depth']))
    shell = shell.fuse(board_post(*c['board'], floor))
    if 'proto' in c:
        p = c['proto']
        for s in (-1, 1):
            x = p['x'] + s*p['spacing']/2
            shell = shell.fuse(rod(3.6, p['standoff'], x, 0, floor))
            shell = shell.cut(rod(P['m3_pilot']/2, p['standoff'] + 2, x, 0, floor - 1))
    if 'wall_tabs' in c:
        t = c['wall_tabs']
        for s in (-1, 1):
            shell = shell.fuse(block(t['length'] + 1, t['width'], t['thickness'],
                                     s*(L/2 + (t['length'] - 1)/2), 0, t['thickness']/2))
            shell = shell.cut(rod(t['hole']/2, t['thickness'] + 2, s*(L/2 + t['length'] - 8.0), 0, -1))
    return shell.clean()


def lid(c):
    L, W, H, wall = c['length'], c['width'], c['height'], P['wall']
    cover = block(L, W, P['lid'], 0, 0, H + P['lid']/2)
    for x, y in ears(c):
        cover = cover.fuse(rod(P['ear_radius'] - 0.2, P['lid'], x, y, H))
        cover = cover.cut(rod(P['m3_clearance']/2, P['lid'] + 2, x, y, H - 1))
    ix, iy = L - 2*wall - 2*P['lip_gap'], W - 2*wall - 2*P['lip_gap']
    lip = block(ix, iy, P['lip_height'], 0, 0, H - P['lip_height']/2)
    lip = lip.cut(block(ix - 2*P['lip_thickness'], iy - 2*P['lip_thickness'], P['lip_height'] + 2,
                        0, 0, H - P['lip_height']/2))
    cover = cover.fuse(cut_openings(lip, c))
    for o in c['openings']:
        top = H + 0.5
        cover = cover.fuse(block(wall - 0.4, o['width'] - 0.8, top - o['lid_tab'],
                                 -L/2 + wall/2, o['y'], (top + o['lid_tab'])/2))
    # Turned over, so it loads in a slicer the way it prints: smooth face down
    return cover.clean().rotate(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), 180).translate(
        cq.Vector(0, 0, H + P['lid']))


def fit_test():
    """Print this first: five grams that tell you whether your board fits the post."""
    return block(35.0, 30.0, 3.0, 0, 0, 1.5).fuse(board_post(0, 0, 3.0)).clean()


PARTS = {
    'fit_test': fit_test,
    'house_base': lambda: base(HOUSE), 'house_lid': lambda: lid(HOUSE),
    'shed_base': lambda: base(SHED), 'shed_lid': lambda: lid(SHED),
}


def main():
    for name in sys.argv[1:] or PARTS:
        shape = PARTS[name]()
        assert shape.isValid() and len(shape.Solids()) == 1, f'{name}: not one valid solid'
        for kind in ('stl', 'step'):
            (HERE / kind).mkdir(exist_ok=True)
        cq.exporters.export(shape, str(HERE / 'step' / f'{name}.step'))
        cq.exporters.export(shape, str(HERE / 'stl' / f'{name}.stl'), tolerance=0.12, angularTolerance=0.12)
        b = shape.BoundingBox()
        print(f'{name:11s} {b.xlen:6.1f} x {b.ylen:5.1f} x {b.zlen:4.1f} mm  {shape.Volume()/1000:5.1f} cm3')


if __name__ == '__main__':
    main()
