import pygamestudio as studio;
import pygame as pg;

from pygamestudio.game.object.base import ObjectBase; # as much as possible later on TODO: delete this!
from typing import Final;

#echo = print;

class Game(studio.Game):
    def __init__(self) -> None:

        super().__init__();

        self.DIAGONAL: Final[float] = 0.7071067811865476;
        self.NORM:     Final[float] = 1.0;

        self.player: ObjectBase | None = None; # as much as possible later on TODO: replace this with a for real strict type!

        return (
            None
            );

    def on_start(self) -> None:

        self.speed: float = 300.0;

        screen: pg.Surface = studio.get_screen();
        studio.load_scene(screen);

        self.player = studio.get_object_by_path("Canvas/Player");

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

        self.player.x += vx * distance;
        self.player.y += vy * distance;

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