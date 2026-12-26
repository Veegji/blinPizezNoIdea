import pathlib as pth;
import typing as tp;
import pygame;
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

