import kivy
kivy.require("2.3.0")
import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window

Window.clearcolor = (0.95, 0.95, 1, 1)  # light background

class DieSimulator(App):
    def build(self):
        self.title = 'Dice Simulator'
        self.log = []  # store history of rolls
        self.dice_count = 2  # default 2 dice
        self.rolling = False
        
        # Main layout
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Dice images layout
        self.dice_layout = BoxLayout(orientation='horizontal', spacing=10)
        self.dice_images = [Image(size_hint=(0.5, 1)) for _ in range(self.dice_count)]
        for img in self.dice_images:
            self.dice_layout.add_widget(img)
        self.layout.add_widget(self.dice_layout)
        
        # Buttons layout
        buttons_layout = BoxLayout(size_hint=(1, 0.2), spacing=10)
        
        roll_button = Button(text='Roll Dice', background_color=(0.4, 0.7, 1, 1))
        roll_button.bind(on_press=self.start_roll)
        buttons_layout.add_widget(roll_button)
        
        reset_button = Button(text='Reset History', background_color=(1, 0.5, 0.5, 1))
        reset_button.bind(on_press=self.reset_history)
        buttons_layout.add_widget(reset_button)
        
        self.layout.add_widget(buttons_layout)
        
        # Roll history
        self.history_label = Label(text="Roll History: ", size_hint=(1, 0.2), halign='left', valign='top')
        self.history_label.bind(size=self.history_label.setter('text_size'))
        self.layout.add_widget(self.history_label)
        
        return self.layout
    
    def start_roll(self, instance):
        if self.rolling:
            return
        self.rolling = True
        self.roll_frames = 10
        Clock.schedule_interval(self.animate_roll, 0.05)  # animation interval
    
    def animate_roll(self, dt):
        for img in self.dice_images:
            img.source = f"images/die{random.randint(1,6)}.png"
        self.roll_frames -= 1
        if self.roll_frames <= 0:
            Clock.unschedule(self.animate_roll)
            self.final_roll()
            self.rolling = False
    
    def final_roll(self):
        roll_result = []
        for i, img in enumerate(self.dice_images):
            die_num = random.randint(1,6)
            img.source = f"images/die{die_num}.png"
            roll_result.append(die_num)
        self.log.append(roll_result)
        self.update_history()
        print(f"Rolled: {roll_result}")
    
    def update_history(self):
        history_text = "Roll History:\n"
        for i, roll in enumerate(self.log[-5:]):  # show last 5 rolls
            history_text += f"{i+1}: {roll}\n"
        self.history_label.text = history_text
    
    def reset_history(self, instance):
        self.log = []
        self.update_history()
        for img in self.dice_images:
            img.source = ""  # clear dice images

if __name__ == '__main__':
    DieSimulator().run()
