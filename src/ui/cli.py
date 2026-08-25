import os
from src.engine.game import GameEngine
from src.models.laureate import Laureate

class CLIController:
    def __init__(self, engine: GameEngine):
        self.engine = engine

    def clear_screen(self) -> None:
        """Clears the terminal screen for a clean experience."""
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def display_header() -> None:
        print("=" * 60)
        print("   NOBEL & ACADEMIC AWARDS HIGHER-LOWER GAME (CLI VERSION)   ")
        print("=" * 60)

    def run(self) -> None:
        playing = True

        while playing:
            self.engine.reset()
            self.clear_screen()
            self.display_header()

            candidate_a, candidate_b = self.engine.get_initial_pair()

            while not self.engine.is_over:
                print(f"\nCurrent Score: {self.engine.score}")
                print("-" * 60)
                print(f"Compare A: {candidate_a.name}")
                print(f"VS")
                print(f"Compare B: {candidate_b.name}")
                print("-" * 60)

                choice = input(
                    f"Does {candidate_b.name} have [H]igher, [L]ower, or [E]qual major academic awards compared to {candidate_a.name}? "
                ).strip().lower()

                while choice not in ['h', 'l', 'e']:
                    choice = input("Invalid input. Please enter 'H' (Higher), 'L' (Lower), or 'E' (Equal): ").strip().lower()

                is_correct = self.engine.check_answer(candidate_a, candidate_b, choice)

                self.clear_screen()
                self.display_header()

                if is_correct:
                    print("\n[CORRECT ANSWER! 🎉]")
                    print(candidate_b.get_prizes_summary())
                    # Candidate B becomes the new Candidate A (classic Higher-Lower mechanic)
                    candidate_a = candidate_b
                    candidate_b = self.engine.get_next_challenger(candidate_a)
                else:
                    print("\n[GAME OVER! ❌]")
                    print(f"\nDetails for {candidate_a.name}:")
                    print(candidate_a.get_prizes_summary())
                    print(f"\nDetails for {candidate_b.name}:")
                    print(candidate_b.get_prizes_summary())
                    print(f"\nFinal Score: {self.engine.score}")

            # Ask user if they want to play again
            play_again = input("\nDo you want to play again? [Y/N]: ").strip().lower()
            while play_again not in ['y', 'n']:
                play_again = input("Invalid input. Please enter 'Y' for Yes or 'N' for No: ").strip().lower()

            if play_again != 'y':
                playing = False
                print("\nThanks for playing! Goodbye!")