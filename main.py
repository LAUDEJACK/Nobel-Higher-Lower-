import os
from src.engine.game import GameEngine
from src.ui.cli import CLIController

def main():
    # Dynamic absolute path resolution for cross-platform compatibility
    base_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(base_dir, "data", "nobel_laureates.json")

    # Instantiate game engine and CLI interface
    engine = GameEngine(data_path=dataset_path)
    cli = CLIController(engine=engine)

    # Start the game loop
    cli.run()

if __name__ == "__main__":
    main()