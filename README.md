# The Last Signal

This is a basic prototype of "The Last Signal," a survival and exploration game built with Pygame.

## How to Run

1.  **Navigate to the game directory:**
    ```bash
    cd the_last_signal
    ```
2.  **Activate the virtual environment:**
    ```bash
    source venv/bin/activate
    ```
3.  **Run the game:**
    ```bash
    python main.py
    ```

## Gameplay

*   **Movement:** Use the `ARROW` keys or `WASD` to move your player.
*   **Objective:** Collect green squares (resources) to replenish your oxygen. Avoid red squares (enemies) which will deplete your health.
*   **Survival:** Your oxygen will constantly deplete. If either your health or oxygen reaches zero, it's game over.

## Current Features (Prototype)

*   Object-oriented design for Player, Resource, and Enemy.
*   External configuration for game constants (`config.py`).
*   Player movement
*   Oxygen and health stats
*   Resource collection (replenishes oxygen)
*   Basic enemy interaction (damages health)
*   Game over condition

## Future Enhancements (Planned)

*   Procedural world generation with distinct biomes
*   Advanced crafting system
*   More diverse enemy behaviors
*   UI improvements
*   Sound effects and music
*   Win condition (reaching the signal source)


