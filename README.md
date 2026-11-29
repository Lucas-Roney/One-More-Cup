# One More Cup

A relaxed diner game: start tiny, learn each job, hire help, expand.

## Run
    pip install -r requirements.txt
    python main.py

## Controls (placeholder)
- Menu: N new game, C continue, ESC quit
- Apartment: arrows/WASD move, ENTER go to work, Z sleep (saves)
- Diner: arrows/WASD move, 1 coffee, 2 waffle, 3 sandwich, H go home

## Design rules
- Progress matters more than perfection.
- Station timers run in real time, so tasks can overlap.
- The day clock only moves when something is completed (order, build, training).
- JSON in `data/` is content. Anything that changes goes in `GameState`.
