import pygamestudio as studio;
import pygame as pg;

from typing import Any;

class Game(studio.Game):
    def __init__(self) -> None:

        super().__init__();

        self.speed: float = 300.0;
        self.player: Any = None;

        return (
            None
            );

    def on_start(self) -> None:

        self.speed = 300.0;

#           uncomment this <--        <--        <--        <--        <--            
#            /                                                               ^        
#           V                                                                 \       
        #self.player = studio.get_object_by_path("   # later: player object name   ");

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

        match (keys[pg.K_w], keys[pg.K_s]):
            case (True, False):
                self.player.y -= self.speed * dt;
            case (False, True):
                self.player.y += self.speed * dt;

        match (keys[pg.K_a], keys[pg.K_d]):
            case (True, False):
                self.player.x -= self.speed * dt;
            case (False, True):
                self.player.x += self.speed * dt;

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