import pathlib as pth;
import typing as tp;
import pygame as pg;
import random;
import math;
import sys;
import os;

def getDirs() -> tuple[pth.Path, pth.Path]:

    outAppDir: pth.Path;
    inExeDir:  pth.Path;

    if getattr(sys, "frozen", False):
        outAppDir = pth.Path(sys.executable).resolve().parent;
        inExeDir  = pth.Path(getattr(sys, "_MEIPASS", outAppDir));

    else:
        outAppDir = pth.Path(__file__).resolve().parent;
        inExeDir  = pth.Path(__file__).resolve().parent;

    return (
        outAppDir,
        inExeDir ,
        );

def quit():

    pg.quit();
    sys.exit();

    return (
        None,
        );

pg.init();

scr  = pg.display.set_mode((640, 360));
clck = pg.time.Clock();

while True:

    for event in pg.event.get():
        if event.type == pg.QUIT:
            quit();

    scr.fill((20, 20, 25));
    pg.display.flip();
    clck.tick(60);

