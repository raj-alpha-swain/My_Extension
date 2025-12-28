from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Store game history and scores
game_history = []
player_stats = {
    'X': {'wins': 0, 'losses': 0, 'draws': 0},
    'O': {'wins': 0, 'losses': 0, 'draws': 0}
}

@app.route('/')
def home():
    return jsonify({'message': 'Flask backend is running!'})

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'message': 'Server is running'})

@app.route('/api/game/save', methods=['POST'])
def save_game():
    try:
        data = request.get_json()
        winner = data.get('winner')
        moves = data.get('moves')
        
        game_record = {
            'id': len(game_history) + 1,
            'winner': winner,
            'moves': moves,
            'timestamp': datetime.now().isoformat()
        }
        game_history.append(game_record)
        
        # Update stats
        if winner == 'Draw':
            player_stats['X']['draws'] += 1
            player_stats['O']['draws'] += 1
        else:
            player_stats[winner]['wins'] += 1
            loser = 'O' if winner == 'X' else 'X'
            player_stats[loser]['losses'] += 1
        
        return jsonify({
            'success': True,
            'message': 'Game saved',
            'stats': player_stats
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400

@app.route('/api/stats', methods=['GET'])
def get_stats():
    return jsonify({
        'success': True,
        'stats': player_stats,
        'total_games': len(game_history)
    })

@app.route('/api/history', methods=['GET'])
def get_history():
    return jsonify({
        'success': True,
        'history': game_history[-10:]
    })

@app.route('/api/reset', methods=['POST'])
def reset_stats():
    global game_history, player_stats
    game_history = []
    player_stats = {
        'X': {'wins': 0, 'losses': 0, 'draws': 0},
        'O': {'wins': 0, 'losses': 0, 'draws': 0}
    }
    return jsonify({
        'success': True,
        'message': 'Stats reset'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)