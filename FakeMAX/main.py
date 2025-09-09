from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.graphics import Color, Rectangle

class MaxApp(App):
    def build(self):
        # Устанавливаем цвет фона (черный)
        Window.clearcolor = get_color_from_hex('#000000')
        
        # Создаем основной layout
        layout = BoxLayout(orientation='vertical', padding=50, spacing=50)
        
        # Создаем метку "MAX"
        max_label = Label(
            text='MAX',
            font_size='100sp',
            bold=True,
            color=get_color_from_hex('#FFFFFF'),  # Белый цвет
            size_hint=(1, 0.7)
        )
        
        # Создаем метку "Временно не работает"
        message_label = Label(
            text='Временно не работает.',
            font_size='30sp',
            color=get_color_from_hex('#CCCCCC'),  # Светло-серый цвет
            size_hint=(1, 0.3)
        )
        
        # Добавляем метки в layout
        layout.add_widget(max_label)
        layout.add_widget(message_label)
        
        return layout

if __name__ == '__main__':
    MaxApp().run()