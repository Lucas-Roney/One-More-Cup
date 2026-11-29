from ui.text import draw_text


def draw_hud(surface, state):
    line = f"Day {state.day}    {state.clock.formatted()}    ${state.money}"
    draw_text(surface, line, (30, 20), 40)
