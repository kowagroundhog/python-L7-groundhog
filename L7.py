from pycat.core import Window, Sprite, KeyCode, Scheduler, RotationMode
import random

window = Window(width = 2000, height = 1000, background_image = "img/forest.2000 1000.png")

class portal(Sprite):
    def on_create(self):
        self.y = 850
        self.image = "img/portal.gif"
        self.change_animation_frame_duration(0.0001)
        self.rotation_mode = RotationMode.RIGHT_LEFT
        self.score = 0
    def on_update(self, dt):
        self.move_forward(5)
        self.set_random_color()
        if self.is_touching_window_edge():
            self.rotation += 180
            
score = window.create_label()
score.text = "score: 0"




class cat(Sprite):

    def on_create(self):
        self.scale = 0.5
        self.image = "img/gem.gif"
        self.x = 50
        self.y = 100
        self.clicked = False

    def on_left_click(self):
        self.clicked = True
    
    def on_update(self, dt):
        self.move_forward(10)
        score.text = "score: " + str(portal.score)
        if self.clicked == True:
            self.y += 10
        if self.is_touching_window_edge():
            self.delete()
        if self.is_touching_sprite(portal):
            portal.score += 1
            
            self.delete()

def cat_create():
    window.create_sprite(cat)

Scheduler.update(cat_create, 0.8)
portal = window.create_sprite(portal)

window.run()
