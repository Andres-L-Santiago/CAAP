# CAAP

By Connor Hill (UIN: 327002182) and Andres Santiago (UIN: 131007537)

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

## Sample models

**Want to see the included agents drive without waiting for training? Start here.**
These sample models are ready to load:

Tabular Q-learning on the rectangle track:

```sh
uv run main.py RL --model tabular --load data/models/sample_tabular.pkl --track rectangle
```

Q-value approximation on the circle track:

```sh
uv run main.py RL --model approximation --load data/models/sample_approximation.pkl --track circle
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
uv run main.py RL --model tabular -e 5000 -a 0.5 -s 1000
```

Train it with function approximator instead (warning: it takes a long time):

```sh
uv run main.py RL --model approximation -e 1000 -a 0.03 -s 3000
```

By default, the game uses a rectangle track. Select another available track with
`--track NAME` (the repository includes tracks rectangle and circle). Training runs
before the game window opens unless a saved model is loaded. Save a newly
trained model with `--save FILE`:

```sh
uv run main.py RL --model tabular -e 5000 -a 0.5 -s 1000 --save data/models/my-model.pkl
```

Load one of your saved models to skip training and watch it drive:

```sh
uv run main.py RL --model tabular --load data/models/my-model.pkl
```

Use the matching `--model` type for the saved model. The learning rate
(`--alpha`), discount factor (`--gamma`), and exploration rate (`--epsilon`)
can also be set from the command line. See all options with:

```sh
uv run main.py --help
```

Generate a circular or rectangular track JSON file with:

```sh
uv run tools/track_maker.py --track small-circle --shape circle -r 100
```

Choose a track name that does not already exist, since the track maker writes
directly to `data/tracks/NAME.json`. It also supports `--width`, `--points`,
and `--size`; run `uv run tools/track_maker.py --help` to see their defaults
and details.

## Project structure

```text
.
├── data/
│   ├── models/              # Sample reinforcement-learning models
│   │   ├── sample_approximation.pkl
│   │   └── sample_tabular.pkl
│   └── tracks/              # Track layouts
│       ├── circle.json
│       └── rectangle.json
├── entities/
│   ├── car.py               # Car physics and movement
│   ├── rect.py              # Car drawing geometry
│   └── track.py             # Track geometry and progress
├── solvers/
│   ├── q_approximation.py   # Approximate Q-learning
│   └── q_learning.py        # Tabular Q-learning
├── tools/
│   └── track_maker.py       # Generate track JSON files
├── constants.py             # Shared input definitions
├── environment.py           # Simulation state, actions, and rewards
├── game.py                  # Pygame visualization and manual controls
├── main.py                  # Command-line entry point
├── training.py              # Reinforcement-learning training loop
├── README.md
```

## AI disclosure

AI assistance was used during the development of this project, including work
on its code and documentation. The application does not use generative AI at
runtime; its driving agents use reinforcement-learning algorithms implemented
in this project.
