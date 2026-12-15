def on_button_pressed_b():
    for index in range(4):
        basic.show_icon(IconNames.HAPPY)
        basic.pause(500)
input.on_button_pressed(Button.B, on_button_pressed_b)
