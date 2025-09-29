# game_logic.py

score = {
    'wins': 0,
    'losses': 0,
    'ties': 0
}

def get_result(player_move, bot_move):
    if player_move == bot_move:
        score['ties'] += 1
        return "It's a tie!"
    elif (player_move == 'rock' and bot_move == 'scissors') or \
         (player_move == 'paper' and bot_move == 'rock') or \
         (player_move == 'scissors' and bot_move == 'paper'):
        score['wins'] += 1
        return "You win!"
    else:
        score['losses'] += 1
        return "Bot wins!"
