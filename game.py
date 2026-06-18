# game.py

import pygame

from settings import *

from systems.camera import Camera

from systems.particles import ParticleSystem
from systems.session_metrics import SessionMetrics
from ui.transitions import FadeTransition

from ui.menu import MainMenu
from ui.hud import HUD

from entities.player import Player

from world.level_loader import LevelLoader
from world.tilemap import TileMap

from systems.collision import CollisionSystem

from save_manager import SaveManager

class Game:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode(
            (WIDTH, HEIGHT)
        )

        pygame.display.set_caption(TITLE)

        self.particles = ParticleSystem()

        self.metrics = SessionMetrics()

        self.transition = FadeTransition()

        self.clock = pygame.time.Clock()

        self.running = True

        self.state = "menu"

        self.menu = MainMenu()

        self.hud = HUD()

        self.level_loader = LevelLoader()

        self.save_manager = SaveManager()

        self.save_data = self.save_manager.load()

        self.current_level = 1

        self.player = None
        self.tilemap = None
        self.collision_system = None

        self.coins = []
        self.exit_pos = None

        self.score = 0

        self.big_font = pygame.font.SysFont(
            FONT_NAME,
            64
        )

        self.camera = Camera()

    # ---------------------------------
    # LEVEL LOADING
    # ---------------------------------

    def load_level(self, level_number):

        level_data = self.level_loader.load(
            level_number
        )

        parsed = self.level_loader.parse_map(
            level_data
        )

        self.tilemap = TileMap(parsed)

        spawn_x, spawn_y = parsed[
            "player_spawn"
        ]

        self.player = Player(
            spawn_x * TILE_SIZE + 5,
            spawn_y * TILE_SIZE + 5
        )

        self.collision_system = CollisionSystem(
            parsed["walls"]
        )

        self.coins = parsed["coins"]

        self.exit_pos = parsed["exit"]

    # ---------------------------------
    # MAIN LOOP
    # ---------------------------------

    def run(self):

        while self.running:

            dt = self.clock.tick(FPS) / 1000

            self.events()

            if self.state == "menu":
                self.menu.update(dt)

            elif self.state == "playing":
                self.update_game(dt)

            self.draw()

        pygame.quit()

    # ---------------------------------
    # EVENTS
    # ---------------------------------

    def events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            if self.state == "playing":

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:

                        self.state = "menu"

                    elif event.key == pygame.K_r:

                        self.load_level(
                            self.current_level
                        )
            
            if self.state == "menu":

                result = self.menu.handle_event(
                    event
                )

                if result == "start":

                    self.current_level = 1
                    self.score = 0

                    self.load_level(
                        self.current_level
                    )

                    self.metrics.begin()

                    self.transition.start()

                    self.state = "playing"

                elif result == "quit":

                    self.running = False

    # ---------------------------------
    # GAME UPDATE
    # ---------------------------------

    def update_game(self, dt):

        self.particles.update(dt)

        self.transition.update(dt)

        self.player.update(
            dt,
            self.collision_system
        )

        self.metrics.update_player_position(
            self.player.rect.centerx,
            self.player.rect.centery
        )

        self.check_coins()

        self.check_exit()

        self.camera.update(
            self.player
        )

    # ---------------------------------
    # COIN COLLECTION
    # ---------------------------------

    def check_coins(self):

        remaining = []

        for coin in self.coins:

            x, y = coin

            coin_rect = pygame.Rect(
                x * TILE_SIZE + 12,
                y * TILE_SIZE + 12,
                16,
                16
            )

            if self.player.rect.colliderect(
                coin_rect
            ):
                
                self.particles.emit(
                    coin_rect.centerx,
                    coin_rect.centery
            )

                self.score += 1

                self.metrics.add_coin()

            else:
                remaining.append(
                    coin
                )

        self.coins = remaining

        if self.tilemap:
            self.tilemap.coins = remaining

    # ---------------------------------
    # LEVEL EXIT
    # ---------------------------------

    def check_exit(self):

        if not self.exit_pos:
            return

        x, y = self.exit_pos

        exit_rect = pygame.Rect(
            x * TILE_SIZE,
            y * TILE_SIZE,
            TILE_SIZE,
            TILE_SIZE
        )

        if self.player.rect.colliderect(
            exit_rect
        ):
            
            self.metrics.complete_level()

            self.current_level += 1

            if self.current_level > 5:

                self.save_data[
                    "highest_level"
                ] = 5

                self.save_data[
                    "total_coins"
                ] += self.score

                self.save_data[
                    "sessions_completed"
                ] += 1

                self.save_manager.save(
                    self.save_data
                )

                self.metrics.save_session()
                    
                self.state = "victory"

            else:

                self.load_level(
                    self.current_level
                )

    # ---------------------------------
    # DRAW GAME
    # ---------------------------------

    def draw_game(self):

        self.screen.fill(
            BACKGROUND
        )

        self.tilemap.draw(
            self.screen
        )

        self.player.draw(
            self.screen
        )

        self.particles.draw(
            self.screen
        )

        self.hud.draw(
            self.screen,
            self.current_level,
            self.score,
            len(self.coins)
        )

        self.transition.draw(
            self.screen
        )

    # ---------------------------------
    # VICTORY SCREEN
    # ---------------------------------

    def draw_victory(self):

        self.screen.fill(
            BACKGROUND
        )

        title = self.big_font.render(
            "Training Complete",
            True,
            NEON_GREEN
        )

        rect = title.get_rect(
            center=(
                WIDTH // 2,
                HEIGHT // 2
            )
        )

        self.screen.blit(
            title,
            rect
        )

    # ---------------------------------
    # DRAW
    # ---------------------------------

    def draw(self):

        if self.state == "menu":

            self.menu.draw(
                self.screen
            )

        elif self.state == "playing":

            self.draw_game()

        elif self.state == "victory":

            self.draw_victory()

        pygame.display.flip()
