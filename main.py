import argparse

from entities.track import Track
from environment import CarTrackEnv
from game import Game
from q_learning import QLearning
from training import train


def main():
    parser = argparse.ArgumentParser(
        description="Run a car driving simulation as a game or with RL"
    )
    parser.add_argument("mode", choices=["game", "RL"], help="Manual or simulation")
    parser.add_argument("-t", "--track", type=int, default=1, help="Track number")
    parser.add_argument(
        "-e",
        "--episodes",
        type=int,
        default=500,
        help="Number of episodes for training",
    )
    parser.add_argument(
        "-s",
        "--steps",
        type=int,
        default=10000,
        help="Number of steps per episode",
    )
    parser.add_argument(
        "-a",
        "--alpha",
        type=float,
        default=0.5,
        help="The learning rate (alpha) for updating state/action values",
    )
    parser.add_argument(
        "-g",
        "--gamma",
        type=float,
        default=1.00,
        help="The discount factor (gamma)",
    )
    parser.add_argument(
        "-p",
        "--epsilon",
        type=float,
        default=0.1,
        help="Initial epsilon for epsilon greedy policies (might decay over time)",
    )

    args = parser.parse_args()

    track = Track(f"data/tracks/{args.track}.json", (1280, 720))

    env = CarTrackEnv(track)

    if args.mode == "game":
        game = Game(env)
        game.run()
    else:
        # Bring us home Connor
        agent = QLearning(args.alpha, args.gamma, args.epsilon)
        train(env, args.episodes, args.steps, agent)

        # run_agent(agent) This would render the trained agent in the game. I can figure out how to do this


if __name__ == "__main__":
    main()
