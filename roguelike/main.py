# beginMonkeyPatch;

import pygamestudio as studio;
import pygame as pg;

from pygamestudio.api.core.scene import SceneLoader;

_orig_draw_key = SceneLoader._draw_key;

@staticmethod
def _draw_key_with_world(obj):
    r = obj._get_world_rect();
    return (*_orig_draw_key(obj), r.x, r.y);

SceneLoader._draw_key = _draw_key_with_world;

# endMonkeyPatch;



import pygamestudio as studio;
import pygame as pg;

import math;

from pygamestudio.game.object.base import ObjectBase; # as_much_as_possible_later_on_TODO: delete this!
from typing import Final;

#echo = print;

class Game(studio.Game):
    def __init__(self) -> None:

        super().__init__();

        self.DIAGONAL: Final[float] = 0.7071067811865476;
        self.NORM:     Final[float] = 1.0;

        self.player: ObjectBase | None = None; # as_much_as_possible_later_on_TODO: replace this with a for real strict type!
        self.playerChild: Final[dict[str, ObjectBase | None]] = {
            "Body":  None,
            "Left_hand": None,
            "Right_hand":  None,
            };

        return (
            None
            );

    @staticmethod
    def moveChild(
        child: ObjectBase,
        target_x: float,
        target_y: float,
        speed: float,
        dt: float,
        ) -> None:
        dx: float = target_x - child.x;
        dy: float = target_y - child.y;
        distance: float = math.sqrt(dx * dx + dy * dy);
        if distance > 0.0:
            step: float = speed * dt;
            if step > distance:
                step = distance;
            child.pos = (
                child.x + (dx / distance) * step,
                child.y + (dy / distance) * step,
                );
        return (
            None
            );

    def on_start(self) -> None:

        self.speed: float = 300.0;
        self.animationSpeed: float = 150.0;
        self.helpCounter: int = 181;

        screen: pg.Surface = studio.get_screen();
        studio.load_scene(screen);

        self.player = studio.get_object_by_path("Canvas/Player");

        self.playerChild["Body"]  = studio.get_object_by_path("Canvas/Player/Body");
        self.playerChild["Left_hand"] = studio.get_object_by_path("Canvas/Player/Left_hand");
        self.playerChild["Right_hand"]  = studio.get_object_by_path("Canvas/Player/Right_hand");

        self.rightHand_bx: float = self.playerChild["Right_hand"].x;
        self.rightHand_by: float = self.playerChild["Right_hand"].y;
        self.leftHand_bx: float = self.playerChild["Left_hand"].x;
        self.leftHand_by: float = self.playerChild["Left_hand"].y;

        return (
            None
            );

    def on_update(self, dt: float) -> None:

        screen: pg.Surface = studio.get_screen();
        studio.load_scene(screen);

        keys: pg.key.ScancodeWrapper = pg.key.get_pressed();

        if self.player is None:
            return (
                None
                );

        vx: int = keys[pg.K_d] - keys[pg.K_a]; # v - vector;
        vy: int = keys[pg.K_s] - keys[pg.K_w]; # v - vector;
        distance: float = self.speed * dt * (self.DIAGONAL if vx and vy else self.NORM);

        self.player.pos = (
            self.player.x + vx * distance,
            self.player.y + vy * distance,
            );

        if keys[pg.K_q]:
            self.helpCounter = 180;
            self.moveChild(self.playerChild["Left_hand"], (self.leftHand_bx + 0.0), ( self.leftHand_by + (-50.0) ), self.animationSpeed, dt);
        elif keys[pg.K_e]:
            self.helpCounter = 180;
            self.moveChild(self.playerChild["Right_hand"], (self.rightHand_bx + 0.0), ( self.rightHand_by + (-50.0) ), self.animationSpeed, dt);
        else:
            if self.helpCounter == 0:
                self.moveChild(self.playerChild["Right_hand"], self.rightHand_bx, self.rightHand_by, self.animationSpeed, dt);
                self.moveChild(self.playerChild["Left_hand"], self.leftHand_bx, self.leftHand_by, self.animationSpeed, dt);
            else:
                self.helpCounter -= 1;
                


        return (
            None
            );

    def on_quit(self) -> None:

        pass;

        return (
            None
            );


if __name__ == "__main__":
    gm: Game = Game();
    gm.run();