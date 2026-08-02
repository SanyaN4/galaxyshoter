from random import randint

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.image import Image
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager

# Кольори для анімації (RGBA)
YELLOW_COLOR = (0, 0, 0.5, 0.89)
RED_COLOR = (0, 0.9, 1, 0.5)

LIFE_TIME_DEF = 3
DIRECTION_UP = 1
DIRECTION_DOWN = -1
SPEED_DEF = 100  # Швидкість руху частинки в dp


class Particle(Image):
    def __init__(self, direction=DIRECTION_DOWN, life=LIFE_TIME_DEF, speed=SPEED_DEF, **kwargs):
        super().__init__(**kwargs)
        self.direction = direction
        self.life = life  # Скільки живе частинка в секундах

        # Розрахунок швидкості руху
        self.speed = self.direction * dp(randint(int(speed * self.life / 2), int(speed * self.life)))
        self.size_hint = (None, None)

        # Анімація кольору
        anim = Animation(color=YELLOW_COLOR, duration=self.life * 0.3) + \
               Animation(color=RED_COLOR, duration=self.life * 0.7, transition="out_quad")

        # Анімація зменшення ширини
        anim &= Animation(width=dp(20), duration=self.life)

        # Зміщення по Y
        anim &= Animation(y=self.y + self.speed, duration=self.life)

        # Запуск анімації та прив'язка видалення
        anim.start(self)
        anim.bind(on_complete=self.destroy)

    def destroy(self, *args):
        if self.parent:
            self.parent.remove_widget(self)


class MainScreen(MDScreen):
    def on_kv_post(self, base_widget):
        super().on_kv_post(base_widget)
        # Спавн частинок з частотою 30 FPS
        Clock.schedule_interval(self.spawn_fire, 1 / 30)

    def spawn_fire(self, dt):
        # Створюємо нову частинку
        p = Particle(
            source="assets/images/particle_simple.png",
            width=dp(50 + randint(0, 50)),
            center_x=self.center_x + dp(randint(-10, 10)),
            y=self.center_y + dp(randint(-5, 5)),
            life=2,
            speed=80,
            direction=DIRECTION_UP
        )
        self.add_widget(p)


class ParticlesApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Purple"

        self.sm = MDScreenManager()
        self.sm.add_widget(MainScreen(name='main'))
        return self.sm


if __name__ == "__main__":
    app = ParticlesApp()
    app.run()
