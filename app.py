from flask import Flask, render_template, request, jsonify
from tictactoe import blank, check_winner, board_is_full, get_computer_move

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/move', methods=['POST'])
def api_move():
    data = request.json or {}
    board = data.get('board', [blank] * 9)
    player = data.get('player', 'X')
    difficulty = data.get('difficulty', 'unbeatable')
    
    computer = 'O' if player == 'X' else 'X'
    
    # Check if player won or draw before computer moves
    if check_winner(board, player):
        return jsonify({'board': board, 'status': 'win', 'message': '🎉 Incredible! You won!'})
    if board_is_full(board):
        return jsonify({'board': board, 'status': 'draw', 'message': "It's a draw!"})
        
    # Computer move
    ai_spot = get_computer_move(board, difficulty, computer, player)
    if ai_spot != -1:
        board[ai_spot] = computer
        
    # Check status after computer move
    if check_winner(board, computer):
        return jsonify({'board': board, 'status': 'loss', 'message': '🤖 Computer wins! Better luck next time.', 'ai_move': ai_spot})
    if board_is_full(board):
        return jsonify({'board': board, 'status': 'draw', 'message': "It's a draw!", 'ai_move': ai_spot})
        
    return jsonify({'board': board, 'status': 'ongoing', 'ai_move': ai_spot})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
