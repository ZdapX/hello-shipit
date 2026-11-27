from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class HelloShipitApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=50, spacing=20)
        self.label = Label(text='Halo dari Shipit OS!', font_size='24sp')
        btn = Button(text='Ketuk Saya', size_hint=(1, 0.3))
        btn.bind(on_press=self.on_button_press)
        layout.add_widget(self.label)
        layout.add_widget(btn)
        return layout

    def on_button_press(self, instance):
        self.label.text = 'Tombol berhasil ditekan!'

if __name__ == '__main__':
    HelloShipitApp().run()
