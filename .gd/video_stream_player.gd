extends VideoStreamPlayer


func _ready() -> void:
	stream_position = 0.0
	paused = true
	loop = false
	volume_db = 0
	speed_scale = 1


func _process(delta: float) -> void:
	pass


func _on_loop_toggled(toggled_on: bool) -> void:
	if toggled_on:
		paused = false
		loop = true
	else:
		loop = false


func _on_pause_pressed() -> void:
	paused = true


func _on_play_pressed() -> void:
	paused = false


func _on_replay_pressed() -> void:
	stream_position = 0.0
	play()


func _on_mute_toggled(toggled_on: bool) -> void:
	if toggled_on:
		volume_db = -80
	else:
		volume_db = 0


func _on_easter_egg_toggled(toggled_on: bool) -> void:
	if toggled_on:
		speed_scale = 4
		loop = true
		volume_db = 24
		paused = false
	else:
		speed_scale = 1
