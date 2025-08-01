# Company_APP
This App includes a secure login screen and an employee registration form with a modern, user-friendly design.
Upon successful login, users can input employee name, status, and post, which is then validated and saved to a CSV file.
Styled buttons and responsive layout enhance the overall look and usability of the interface.
Some library use
`kivy.app.App`                                    |Main entry point to build and run your app.
`kivy.uix.gridlayout.GridLayout`                  | Grid-based layout to arrange widgets in rows and columns
`kivy.uix.boxlayout.BoxLayout`                    | Layout that arranges widgets horizontally or vertically.                    
`kivy.uix.label.Label`                            | Displays static or dynamic text.                                            
`kivy.uix.textinput.TextInput`                    | Allows user to type input (e.g. name, marks).                               
`kivy.uix.button.Button`                          | Triggers actions when clicked (e.g. submit, login).                         
`kivy.uix.spinner.Spinner`                        | Dropdown menu for selecting options like gender.                            
`kivy.uix.popup.Popup`                            | Displays popup messages like alerts or errors.                              
`kivy.uix.screenmanager.{Screen, ScreenManager}`  | Manages switching between multiple screens like login and form.             
`kivy.metrics.dp`                                 | Density-independent pixel unit for consistent sizing.                       
`kivy.properties.{StringProperty, ColorProperty}` | Makes UI elements reactive and bindable (used in dynamic updates).          
`kivy.uix.behaviors.ButtonBehavior`               | Adds clickable behavior to non-button widgets (like labels/images).         
`kivy.graphics.{Color, RoundedRectangle}`         | Used for custom drawing (e.g., rounded UI elements or colored backgrounds). 
