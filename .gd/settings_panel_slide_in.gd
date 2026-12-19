extends AnimationPlayer



func _ready() -> void:
	pass


func _on_open_settings_pressed() -> void:
	play("slide_in")

func _on_close_pressed() -> void:
	play_backwards("slide_in")
