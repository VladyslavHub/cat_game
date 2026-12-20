# Not Alone At Home - Cat Simulator

A small turn-based desktop game written in Python with Tkinter. You live with a cat named Cherchill. Feed him, play with him, shop for his food and try your luck with his "mythical box" while keeping your points above zero, or he will run away with your documents.

## Requirements

- Python 3.8 or newer
- Tkinter (included with most Python installations; on some Linux distros install `python3-tk`)

No third-party packages are needed.

## Running the Game

```bash
python cat_game.py
```

Replace `cat_game.py` with the name of your script. A 1000x700 window opens and the game is played entirely with buttons.

## How to Play

1. **Choose the cat's character.** This sets how aggressive, playful and hungry he is:

   | Character | Attack chance | Play chance | Food per feeding |
   |---|---|---|---|
   | belligerent nature | 0.5 | 0.2 | 1 |
   | playfull nature | 0.1 | 0.7 | 1 |
   | kind gourmand nature | 0 | 0.5 | 2 |
   | strategic balance | 0.1 | 0.35 | 1 |
   | random | one of the above | | |

2. **Each day** you receive 10 points. A season lasts 7 days (winter, spring, summer, autumn, then it repeats).
3. **A day consists of these events:**
   - **Morning feeding:** pick a food from the fridge. If there is not enough of it, the cat gets angry, you lose points and gain fatigue.
   - **Market** (if the fridge has 15 items or fewer, or with a 25% chance): buy one kind of food at the day's price, or skip.
   - **Cat interruption** (depends on the cat's play chance): play with the cat (+3 points) or keep working (-5 points).
   - **Mythical box** (once a day, until you win the golden cat): small or big play (see below).
   - **Evening feeding.**
   - **Cat attack** (if the cat is not happy): play with him, push him out and close the door, or ignore him.
4. At the end of the day, start a new one or exit the game.

## Food and Prices

Fridge items: meat, seafood, tuna, pabulum, milk, cream. Market prices rise randomly every day, so buy when it is cheap. Choosing "random" feeds the cat a random item, even one you do not have.

## Mythical Box (Casino)

- **Small play (2 points):** random prize: pabulum, meat, cream, a toy (mouse, fish or cat; duplicates are exchanged for 1.5 points), or a coupon for a free big play.
- **Big play (10 points):** a 1-in-1000 chance to win a golden CAT statue (+666666 points). Otherwise you win only 0.1 points, and a coupon refunds 10 points.
- Winning the golden CAT removes the mythical box from future days.

## Winning and Losing

- If your points are 0 or below at the end of **two days in a row**, the cat runs away with your documents and you lose the game.
- When you exit, the game rates how you did, based on the cat's final mood:
  - Happy: "You are the best cat's friend in the world"
  - Otherwise: "You need to be more careful with your cat's feelings"

## Code Structure

| Class | Responsibility |
|---|---|
| `People` | Player state: points, fatigue, season/day, fridge, market prices, coupons, toys; feeding, market, play and casino logic |
| `Cats` | Cat state: character, attack/play chances, mood (shown as ASCII art), reaction to your attention, run-away check |
| `GameApp` | Tkinter UI: text log, dynamic buttons and the flow between game stages |

## Known Notes

- The run-away check (`ends_of_day`) is recorded every day, but its result is only displayed when you choose to exit.
- The text of the coupon hint in the mythical box only appears when you have more than one coupon.

## Author

Student project.
