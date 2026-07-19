from kivymd.app import MDApp
from kivymd.uix.widget import MDWidget
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window
from kivy import platform
from kivy.uix.image import Image
from random import randint
from kivymd.uix.button import MDFlatButton
from kivymd.uix.dialog import MDDialog
from kivy.core.window import Keyboard
from kivy.properties import NumericProperty
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.fitimage import FitImage
from particles import Particle

FPS = 30
BULLET_SPEED = dp(600)
SHIP_SPEED = dp(300)
SHIP_SPEED_FORWARD = dp(180)
DIR_UP = 1
DIR_DOWN = -1

SPAWN_ENEMY_TIME = 2

HP_DEF = 3

FIRE_RATE_MIN = 0.5
FIRE_RATE_MEDIUM = 2
FIRE_RATE_DEF = FIRE_RATE_MIN

class Shot(MDWidget):
    def __init__(self, direction, owner, **kwargs):
        super().__init__(**kwargs)
        self.direction = direction
        self.owner = owner  # хто стріляв (гравець або ворог)


class Ship(Image):
    hp = NumericProperty()
    max_hp = NumericProperty()

    def __init__(self, direction = DIR_UP, hp = HP_DEF, fire_rate = FIRE_RATE_MEDIUM, **kwargs):
        super().__init__(**kwargs)
        self.direction = direction
        self.hp = self.max_hp = hp
        # Швидкострільність
        self.fire_rate = fire_rate
        self._last_shot = self.fire_rate
        # Анімація
        self.anim_delay = 1 / 30
        self._lastAnim = self.anim_delay
        self._currentAnim = 0

    def moveLeft(self, dt):
        self.pos[0] -= SHIP_SPEED * dt

    def moveRight(self, dt):
        self.pos[0] += SHIP_SPEED * dt

    def shot(self):
        shot = Shot(self.direction, owner=self)
        shot.center_x = self.center_x
        shot.y = self.top if self.direction == DIR_UP else self.y - shot.height
        self.parent.parent.parent.parent.bullets.append(shot)
        self.parent.add_widget(shot)

        self._last_shot = 0

    def update(self, dt):
        self._last_shot += dt
        self.animation(dt)

    def animation(self, dt):
        pass

class PlayerShip(Ship):
    def __init__(self, **kwargs):
        super().__init__(direction=DIR_UP, fire_rate=FIRE_RATE_MIN, **kwargs)

    def on_kv_post(self, base_widget):
        super().on_kv_post(base_widget)

    def update(self, dt, keys):
        super().update(dt)

        for key in keys:
            if keys[key]:
                if key == 'left' and self.center_x > 0:
                    self.moveLeft(dt)
                if key == 'right' and self.center_x < Window.width:
                    self.moveRight(dt)
                if key == 'shot':
                    if self._last_shot >= self.fire_rate:
                        self.shot()
                        keys[key] = False

    def animation(self, dt):
        if self._lastAnim >= self.anim_delay:
            p = Particle(
                source="assets/images/particle_real.png",
                width = dp(70 + randint(0, 50)),
                center_x=dp(self.center_x + randint(-10, 10)),
                y= dp(self.y + randint(-15, 0)),
                life=0.4,
                speed = dp(200),
                direction = self.direction * -1
            )
            if self.parent:
                self.parent.add_widget(p)

            self._lastAnim = 0
        self._lastAnim += dt

class EnemyShip(Ship):
    def __init__(self, **kwargs):
        super().__init__(direction=DIR_DOWN, **kwargs)

    def update(self, dt):
        super().update(dt)

        self.y -= SHIP_SPEED_FORWARD * dt

        if self._last_shot >= self.fire_rate:
            self.shot()

    def animation(self, dt):
        if self._lastAnim >= self.anim_delay:
            p = Particle(
                source="assets/images/particle_real.png",
                width = dp(50 + randint(0, 50)),
                center_x=dp(self.center_x + randint(-15, 15)),
                y=dp(self.center_y + randint(-5, 0)),
                life=0.3,
                speed=0,
                direction = self.direction * -1,
                opacity=1
            )
            if self.parent:
                self.parent.add_widget(p)

            self._lastAnim = 0

        self._lastAnim += dt



