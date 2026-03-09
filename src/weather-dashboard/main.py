"""weather-dashboard - Flask web application.

Author: Pavan Kumar <pavankumarsompeta4@gmail.com>
License: MIT
"""

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route('/')
def home():
    """Home endpoint."""
    return jsonify({
        'message': 'Welcome to weather-dashboard!',
        'status': 'running'
    })


@app.route('/api/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy'}), 200


@app.route('/api/echo', methods=['POST'])
def echo():
    """Echo endpoint that returns the posted data."""
    try:
        data = request.get_json()
        return jsonify({
            'received': data,
            'message': 'Data echoed successfully'
        }), 200
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'Failed to process request'
        }), 400


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)