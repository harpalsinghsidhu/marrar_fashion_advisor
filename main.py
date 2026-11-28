from kivy.app import App
from kivy.core.window import Window 
from kivy.graphics import Color, Ellipse, Line, Rectangle, Triangle
from kivy.metrics import dp, sp
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button 
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label 
from kivy.uix.widget import Widget
from kivy.utils import get_color_from_hex as hx

BG, FG, BTN, ACCENT = hx('#141518'), hx('#eceae4'), hx('#2a2d33'), hx('#c9b27c')

OWNER = 'Mr. Sukhjit Singh Marar'

# name, suit, shirt, tie, shoes, tip, bow tie?
OCC = [
    ('Interview', ('Navy suit', '#1f2a44'), ('White shirt', '#ffffff'), ('Burgundy tie', '#6d1a2a'),
     ('Black oxfords', '#111111'), 'Keep it quiet and plain', False),
    ('Wedding guest', ('Light grey suit', '#b8bcc2'), ('Pale pink shirt', '#f0cfd2'), ('Silver-grey tie', '#9aa0a6'),
     ('Brown oxfords', '#6b4226'), 'Never wear white or ivory', False),
    ('Groom', ('Charcoal suit', '#3a3d42'), ('White shirt', '#ffffff'), ('Silver-grey tie', '#9aa0a6'),
     ('Black oxfords', '#111111'), 'Add a boutonniere', False),
    ('Meeting', ('Charcoal suit', '#3a3d42'), ('Light blue shirt', '#bcd3ea'), ('Navy tie', '#1f2a44'),
     ('Black oxfords', '#111111'), 'Polish your shoes', False),
    ('Funeral', ('Black suit', '#111111'), ('White shirt', '#ffffff'), ('Black tie', '#000000'),
     ('Black oxfords', '#111111'), 'Plain, dark, no shine', False),
    ('Black tie', ('Tuxedo', '#0b0b0d'), ('White shirt', '#ffffff'), ('Bow tie', '#000000'),
     ('Patent shoes', '#000000'), 'No belt, no long tie', True),
    ('Dinner', ('Navy suit', '#1f2a44'), ('White shirt', '#ffffff'), ('Silver tie', '#9aa0a6'),
     ('Black oxfords', '#111111'), 'Black shoes at night', False),
    ('Office', ('Tan suit', '#c8b08a'), ('Light blue shirt', '#bcd3ea'), ('Navy tie', '#1f2a44'),
     ('Brown oxfords', '#6b4226'), 'Brown belt, brown shoes', False),
]


class Dot(Widget):
    def __init__(self, col, **kw):
        super().__init__(size_hint=(None, None), size=(dp(34), dp(34)), **kw)
        self.col = col
        self.bind(pos=self.draw, size=self.draw)
        self.draw()
        
    def draw(self, *a):
        self.canvas.clear()
        with self.canvas:
            Color(*hx(self.col))
            Ellipse(pos=self.pos, size=self.size)
            Color(0.6, 0.6, 0.6, 1)
            Line(ellipse=(self.pos[0], self.pos[1], self.size[0], self.size[1]))
            

class Man(Widget):
    """Draws a man wearing the chosen outfit."""
    
    def __init__(self, **kw):
        super().__init__(**kw)
        self.o = None
        self.bind(pos=self.draw, size=self.draw)
        
    def show(self, o):
        self.o = o
        self.draw()
        
    def draw(self, *a):
        self.canvas.clear()
        with self.canvas:
            Color(*hx('#d8d3c6'))
            Rectangle(pos=self.pos, size=self.size)
            if not self.o:
                return 
            suit, shirt, tie, shoes = (self.o[i][1] for i in (1, 2, 3, 4))
            skin = '#d9a074'
            u = min(self.height / 340.0, self.width / 240.0)
            cx = self.center_x
            y0 = self.y + (self.height - 340 * u) / 2
            Color(0, 0, 0, 0.2)
            Ellipse(pos=(cx - 75 * u, y0 - 4 * u), size=(150 * u, 12 * u))
            Color(*hx(suit))
            Rectangle(pos=(cx - 38 * u, y0 + 14 * u), size=(36 * u, 112 * u))
            Rectangle(pos=(cx + 2 * u, y0 + 14 * u), size=(36 * u, 112 * u))
            Rectangle(pos=(cx - 79 * u, y0 + 120 * u), size=(24 * u, 128 * u))
            Rectangle(pos=(cx + 53 * u, y0 + 120 * u), size=(24 * u, 128 * u))
            Rectangle(pos=(cx - 55 * u, y0 + 118 * u), size=(110 * u, 136 * u))
            Color(*hx(shoes))
            Rectangle(pos=(cx - 44 * u, y0), size=(42 * u, 14 * u))
            Rectangle(pos=(cx + 2 * u, y0), size=(42 * u, 14 * u))
            Color(*hx(skin))
            Ellipse(pos=(cx - 79 * u, y0 + 106 * u), size=(24 * u, 18 * u))
            Ellipse(pos=(cx + 53 * u, y0 + 106 * u), size=(24 * u, 18 * u))
            Color(*hx(shirt))
            Triangle(points=[cx - 16 * u, y0 + 254 * u, cx + 16 * u, y0 + 254 * u, cx, y0 + 182 * u])
            Color(*hx(tie))
            if self.o[6]:
                Triangle(points=[cx - 3 * u, y0 + 244 * u, cx - 22 * u, y0 + 254 * u, cx - 22 * u, y0 + 234 * u])
                Triangle(points=[cx + 3 * u, y0 + 244 * u, cx + 22 * u, y0 + 254 * u, cx + 22 * u, y0 + 234 * u])
            else:
                Rectangle(pos=(cx - 5 * u, y0 + 244 * u), size=(10 * u, 10 * u))
                Triangle(points=[cx - 6 * u, y0 + 244 * u, cx + 6 * u, y0 + 244 * u, cx, y0 + 165 * u])
            Color(*hx(skin))
            Rectangle(pos=(cx - 8 * u, y0 + 254 * u), size=(16 * u, 14 * u))
            Ellipse(pos=(cx - 22 * u, y0 + 266 * u), size=(44 * u, 54 * u))
            Color(0.12, 0.1, 0.1, 1)
            Ellipse(pos=(cx - 23 * u, y0 + 298 * u), size=(46 * u, 26 * u))
            
            
class Advisor(App):
    def build(self):
        self.title = 'Marar Fashion Advisor'
        Window.clearcolor = BG
        root = BoxLayout(orientation='vertical', padding=dp(8), spacing=dp(6))
        grid = GridLayout(cols=4, size_hint_y=None, height=dp(96), spacing=dp(4))
        for i, o in enumerate(OCC):
            b = Button(text=o[0], font_size=sp(12), background_normal='', background_color=BTN, color=FG)
            b.bind(on_release=lambda x, i=i: self.pick(i))
            grid.add_widget(b)
        self.man = Man()
        self.chips = BoxLayout(size_hint_y=None, height=dp(86), spacing=dp(4))
        self.tip = Label(size_hint_y=None, height=dp(30), color=ACCENT, font_size=sp(16))
        for w in (grid, self.man, self.chips, self.tip):
            root.add_widget(w)
        self.pick(0)
        return root
        
    def pick(self, i):
        o = OCC[i]
        self.man.show(o)
        self.tip.text = o[5]
        self.chips.clear_widgets()
        for name, col in o[1:5]:
            c = BoxLayout(orientation='vertical')
            a = AnchorLayout(anchor_y='center')
            a.add_widget(Dot(col))
            n = Label(text=name, font_size=sp(11), color=FG, size_hint_y=None, height=dp(34), halign='center')
            n.bind(width=lambda s, v: setattr(s, 'text_size', (v, None)))
            c.add_widget(a)
            c.add_widget(n)
            self.chips.add_widget(c)
            

if __name__ == '__main__':
    Advisor().run()
                
                
            
            
