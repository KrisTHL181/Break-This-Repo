extends Button


func _ready() -> void:
	pass 


func _process(delta: float) -> void:
	pass


var about_opened: bool = false


func _on_toggled(toggled_on: bool) -> void:
	if toggled_on:
		about_opened = true
	else:
		about_opened = false


func _on_close_pressed() -> void:
	button_pressed = false
