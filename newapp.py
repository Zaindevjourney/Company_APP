import kivy
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp
from kivy.properties import StringProperty, ColorProperty
from kivy.uix.behaviors import ButtonBehavior
from kivy.graphics import Color, RoundedRectangle

kivy.require('2.1.0')

# Custom button with rounded corners
class RoundedButton(ButtonBehavior, Label):
    button_color = ColorProperty([0.1, 0.5, 0.6, 1])
    def __init__(self, **kwargs):
        super(RoundedButton, self).__init__(**kwargs)
        self.size_hint_y = None
        self.height = dp(50)
        with self.canvas.before:
            Color(*self.button_color)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(10)])
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

# Login Screen Layout
class LoginLayout(GridLayout):
    def __init__(self, screen_manager, **kwargs):
        super(LoginLayout, self).__init__(**kwargs)
        self.cols = 1
        self.spacing = dp(15)
        self.padding = [dp(50), dp(100), dp(50), dp(100)]
        self.screen_manager = screen_manager
        self.background_color = (0.95, 0.95, 0.95, 1)  # Light background

        # Header
        self.add_widget(Label(
            text='Company Portal Login',
            font_size=dp(32),
            color=(0.1, 0.5, 0.6, 1),
            size_hint_y=None,
            height=dp(60),
            bold=True
        ))

        # Form
        self.form = GridLayout(cols=2, spacing=dp(15), size_hint_y=None)
        self.form.bind(minimum_height=self.form.setter('height'))

        self.form.add_widget(Label(
            text='Username',
            font_size=dp(20),
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        self.username = TextInput(
            height=dp(40),
            size_hint_y=None,
            font_size=dp(18),
            background_color=(1, 1, 1, 1),
            foreground_color=(0, 0, 0, 1)
        )
        self.form.add_widget(self.username)

        self.form.add_widget(Label(
            text='Password',
            font_size=dp(20),
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        self.password = TextInput(
            password=True,
            height=dp(40),
            size_hint_y=None,
            font_size=dp(18),
            background_color=(1, 1, 1, 1),
            foreground_color=(0, 0, 0, 1)
        )
        self.form.add_widget(self.password)

        self.add_widget(self.form)

        # Login Button
        self.login_btn = RoundedButton(
            text='Login',
            button_color=(0.1, 0.5, 0.6, 1),
            color=(1, 1, 1, 1),
            font_size=dp(20)
        )
        self.login_btn.bind(on_press=self.validate_user)
        self.add_widget(self.login_btn)

        # Error Message
        self.msg = Label(
            text='',
            color=(1, 0, 0, 1),
            font_size=dp(16),
            size_hint_y=None,
            height=dp(40)
        )
        self.add_widget(self.msg)

    def validate_user(self, instance):
        user = self.username.text.strip()
        pwd = self.password.text.strip()

        if user == 'admin' and pwd == '1234':
            self.msg.text = ''
            self.screen_manager.current = 'employee_form'
        else:
            self.show_popup("Invalid username or password!")

    def show_popup(self, message):
        popup = Popup(
            title='Login Failed',
            content=Label(
                text=message,
                font_size=dp(16),
                color=(0.2, 0.2, 0.2, 1)
            ),
            size_hint=(None, None),
            size=(dp(300), dp(200)),
            title_size=dp(20),
            title_color=(0.1, 0.5, 0.6, 1)
        )
        popup.open()

class LoginScreen(Screen):
    def __init__(self, screen_manager, **kwargs):  # Modified to accept screen_manager
        super(LoginScreen, self).__init__(**kwargs)
        self.add_widget(LoginLayout(screen_manager=screen_manager))

# Employee Form Screen Layout
class EmployeeFormLayout(GridLayout):
    def __init__(self, **kwargs):
        super(EmployeeFormLayout, self).__init__(**kwargs)
        self.cols = 1
        self.spacing = dp(15)
        self.padding = [dp(50), dp(100), dp(50), dp(100)]
        self.background_color = (0.95, 0.95, 0.95, 1)

        # Header
        self.add_widget(Label(
            text='Employee Registration',
            font_size=dp(32),
            color=(0.1, 0.5, 0.6, 1),
            size_hint_y=None,
            height=dp(60),
            bold=True
        ))

        # Form
        self.form = GridLayout(cols=2, spacing=dp(15), size_hint_y=None)
        self.form.bind(minimum_height=self.form.setter('height'))

        # Employee Name
        self.form.add_widget(Label(
            text='Employee Name',
            font_size=dp(20),
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        self.e_name = TextInput(
            height=dp(40),
            size_hint_y=None,
            font_size=dp(18),
            background_color=(1, 1, 1, 1),
            foreground_color=(0, 0, 0, 1)
        )
        self.form.add_widget(self.e_name)

        # Job Entry Status
        self.form.add_widget(Label(
            text='Job Entry Status',
            font_size=dp(20),
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        self.e_entry = Spinner(
            text='Select',
            values=('Active', 'Probation', 'Intern'),
            height=dp(40),
            size_hint_y=None,
            font_size=dp(18),
            background_color=(0.1, 0.5, 0.6, 1),
            color=(1, 1, 1, 1)
        )
        self.form.add_widget(self.e_entry)

        # Job Exit Status
        self.form.add_widget(Label(
            text='Job Exit Status',
            font_size=dp(20),
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        self.e_exit = Spinner(
            text='Select',
            values=('Active', 'Resigned', 'Terminated', 'Retired'),
            height=dp(40),
            size_hint_y=None,
            font_size=dp(18),
            background_color=(0.1, 0.5, 0.6, 1),
            color=(1, 1, 1, 1)
        )
        self.form.add_widget(self.e_exit)

        # Employee Post
        self.form.add_widget(Label(
            text='Employee Post',
            font_size=dp(20),
            color=(0.2, 0.2, 0.2, 1),
            size_hint_y=None,
            height=dp(40)
        ))
        self.e_post = Spinner(
            text='Select',
            values=('Developer', 'Manager', 'Analyst', 'Designer', 'HR', 'Other'),
            height=dp(40),
            size_hint_y=None,
            font_size=dp(18),
            background_color=(0.1, 0.5, 0.6, 1),
            color=(1, 1, 1, 1)
        )
        self.form.add_widget(self.e_post)

        self.add_widget(self.form)

        # Submit Button
        self.submit_btn = RoundedButton(
            text='Submit',
            button_color=(0.2, 0.6, 0.2, 1),
            color=(1, 1, 1, 1),
            font_size=dp(20)
        )
        self.submit_btn.bind(on_press=self.click_me)
        self.add_widget(self.submit_btn)

        # Result Label
        self.result = Label(
            text='',
            font_size=dp(16),
            color=(0.1, 0.5, 0.6, 1),
            size_hint_y=None,
            height=dp(100),
            halign='left',
            valign='top'
        )
        self.result.bind(size=self.result.setter('text_size'))
        self.add_widget(self.result)

    def click_me(self, instance):
        name = self.e_name.text.strip()
        entry = self.e_entry.text
        exit_status = self.e_exit.text
        post = self.e_post.text

        if not name or entry == 'Select' or exit_status == 'Select' or post == 'Select':
            self.show_popup("All fields are required!")
            return

        self.result.text = f"✔️ Name: {name}\n✔️ Entry Status: {entry}\n✔️ Exit Status: {exit_status}\n✔️ Post: {post}"

        import csv
        with open("employee_data.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, entry, exit_status, post])

        self.e_name.text = ''
        self.e_entry.text = 'Select'
        self.e_exit.text = 'Select'
        self.e_post.text = 'Select'

    def show_popup(self, message):
        popup = Popup(
            title='Input Error',
            content=Label(
                text=message,
                font_size=dp(16),
                color=(0.2, 0.2, 0.2, 1)
            ),
            size_hint=(None, None),
            size=(dp(300), dp(200)),
            title_size=dp(20),
            title_color=(0.1, 0.5, 0.6, 1)
        )
        popup.open()

class EmployeeFormScreen(Screen):
    def __init__(self, **kwargs):
        super(EmployeeFormScreen, self).__init__(**kwargs)
        self.add_widget(EmployeeFormLayout())

# Main App
class CompanyApp(App):
    def build(self):
        sm = ScreenManager()

        # Pass the ScreenManager to LoginScreen
        login_screen = LoginScreen(screen_manager=sm, name='login')
        employee_form_screen = EmployeeFormScreen(name='employee_form')

        sm.add_widget(login_screen)
        sm.add_widget(employee_form_screen)

        return sm

if __name__ == '__main__':
    CompanyApp().run()