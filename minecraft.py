def tall_tower():
    # Exterior
    builder.mark()
    builder.move(FORWARD, tower_size - 1)
    builder.move(RIGHT, tower_size - 1)
    builder.move(UP, tower_height - 1)
    builder.fill(wall_material)

    # Hollow interior
    builder.move(DOWN, tower_height - 1)
    builder.move(LEFT, tower_size - 2)
    builder.move(BACK, tower_size - 2)
    builder.move(UP, 1)
    builder.mark()
    builder.move(FORWARD, tower_size - 3)
    builder.move(RIGHT, tower_size - 3)
    builder.move(UP, tower_height - 3)
    builder.fill(AIR)

def build_castle():
    # Turn 1 - front left
    builder.teleport_to(pos(0, 0, 0))
    tall_tower()

    # Turn 2 - front right
    builder.teleport_to(pos(0, 0, 0))
    builder.move(RIGHT, castle_width - tower_size)
    tall_tower()

    # Turn 3 - back right
    builder.teleport_to(pos(0, 0, 0))
    builder.move(RIGHT, castle_width - tower_size)
    builder.move(FORWARD, castle_width - tower_size)
    tall_tower()

    # Turn 4 - back left
    builder.teleport_to(pos(0, 0, 0))
    builder.move(FORWARD, castle_width - tower_size)
    tall_tower()

# Run when player types "castle"
player.on_chat("castle", build_castle)