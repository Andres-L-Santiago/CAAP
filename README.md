# CAAP

CAAP is a Python car-driving simulation and reinforcement-learning project. Drive
the car yourself in the Pygame window, or train an agent to follow a track using
tabular Q-learning or Q-value function approximation.

## Setup

The project requires Python 3.13 and uses [uv](https://docs.astral.sh/uv/) to
manage its environment and dependencies.

1. Install Python 3.13 and uv if they are not already installed.
2. Clone this repository and change into its directory.
3. Sync the project dependencies:

   ```sh
   uv sync
   ```

## Use

Start the manual driving game:

```sh
uv run main.py game
```

Steer with **WASD** or the **arrow keys**. Forward and backward control speed;
left and right steer. Close the game window to exit.

Train a tabular Q-learning agent and then watch it drive:

```sh
uv run main.py RL --model tabular
```

Train it with function approximator instead:

```sh
uv run main.py RL --model approximation
```

By default, the game uses track 1. Select another available track with
`--track NUMBER` (the repository includes tracks 1, 2, and 3). Training runs
before the game window opens unless a saved model is loaded. Save a newly
trained model with `--save FILE`:

```sh
uv run main.py RL --model tabular --save data/models/my-model.pkl
```

Load a saved model to skip training and watch it drive:

```sh
uv run main.py RL --model tabular --load data/models/tabular.pkl
```

Use the matching `--model` type for the saved model. The learning rate
(`--alpha`), discount factor (`--gamma`), and exploration rate (`--epsilon`)
can also be set from the command line. See all options with:

```sh
uv run main.py --help
```

Generate a circular or rectangular track JSON file with:

```sh
uv run tools/track_maker.py --track 5 --shape circle
```

Choose a track number that does not already exist, since the track maker writes
directly to `data/tracks/NUMBER.json`. It also supports `--width`, `--points`,
and `--size`; run `uv run tools/track_maker.py --help` to see their defaults
and details.

## Project structure

```text
.
├── data/
│   ├── models/             # Saved reinforcement-learning models (.pkl)
│   │   ├── approximation.pkl
│   │   └── tabular.pkl
│   └── tracks/             # Track layouts in JSON format
├── entities/               # Car, track, and drawing geometry
├── solvers/                # Tabular Q-learning and function approximation
├── tools/
│   └── track_maker.py      # Generate circular or rectangular tracks
├── constants.py            # Shared input definitions
├── environment.py          # Simulation state, actions, and rewards
├── game.py                 # Pygame visualization and manual controls
├── main.py                 # Command-line entry point
├── training.py             # Reinforcement-learning training loop
├── pyproject.toml           # Python requirements
└── uv.lock                  # Locked dependency versions
```

## AI disclosure

AI assistance was used during the development of this project, including work
on its code and documentation. The application does not use generative AI at
runtime; its driving agents use reinforcement-learning algorithms implemented
in this project.