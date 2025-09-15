from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import NumericProperty, ReferenceListProperty
from kivy.vector import Vector
from kivy.clock import Clock
from random import randint

class PongPaddle(Widget):
    score = NumericProperty(0)

    def bounce_ball(self, ball):
        if self.collide_widget(ball):
            speedup = 1.1
            offset = 0.02 * Vector(0, ball.center_y - self.center_y)
            ball.velocity = speedup * (offset - ball.velocity)

class PongBall(Widget):
    velocity_x = NumericProperty(0)
    velocity_y = NumericProperty(0)
    velocity = ReferenceListProperty(velocity_x, velocity_y)

    def move(self):
        self.pos = Vector(*self.velocity) + self.pos

class PongGame(Widget):

    def on_touch_move(self, touch):
        if touch.x < self.width / 3:
            self.player_1.center_y = touch.y
        if touch.x > self.width - self.width / 3:
            self.player_2.center_y = touch.y

    def serve_ball(self, vel=(5, 0)):
        self.ball.center = self.center
        self.ball.velocity = Vector(*vel).rotate(randint(0, 360))

    def update(self, *args):
        self.ball.move()

        self.player_1.bounce_ball(self.ball)
        self.player_2.bounce_ball(self.ball)

        if self.ball.y < 0 or (self.ball.top > self.height):
            self.ball.velocity_y *= -1

        if self.ball.x < 0 or (self.ball.right > self.width):
            self.ball.velocity_x *= -1

        if self.ball.x < self.x:
            self.player_2.score += 1
            self.serve_ball(vel=(5, 0))
        if self.ball.right > self.width:
            self.player_1.score += 1
            self.serve_ball(vel=(-5, 0))

class PongApp(App):
    def build(self):
        game = PongGame()
        game.serve_ball()
        Clock.schedule_interval(game.update, 1.0/60.0)
        return game


PongApp().run()
