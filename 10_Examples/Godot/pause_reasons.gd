extends Node
var reasons: Dictionary = {}
func _ready() -> void:
    process_mode = Node.PROCESS_MODE_ALWAYS
func set_reason(reason: StringName, active: bool) -> void:
    if active:
        reasons[reason] = true
    else:
        reasons.erase(reason)
    get_tree().paused = not reasons.is_empty()
