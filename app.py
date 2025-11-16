from flask import Flask, render_template, jsonify
from lottery_fetcher import LotteryFetcher
from prize_calculator import PrizeCalculator
from datetime import datetime
import json

app = Flask(__name__)

# 您的号码数据
USER_NUMBERS = {
    "第一串": [
        "08 15 22 28 32 03 10",
        "06 14 19 25 33 05 08",
        "09 16 21 27 31 02 11",
        "07 13 23 26 34 04 09",
        "10 17 20 29 30 01 12"
    ],
    "第二串": [
        "01 09 24 28 34 09 12",
        "03 11 17 23 32 04 11",
        "06 14 21 27 35 02 10",
        "02 12 19 26 33 01 08",
        "04 09 16 25 30 07 12"
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check')
def check_lottery():
    try:
        # 获取最新开奖号码
        fetcher = LotteryFetcher()
        latest_draw = fetcher.get_latest_draw()
        
        # 计算奖金
        calculator = PrizeCalculator()
        results = {}
        
        for group_name, numbers in USER_NUMBERS.items():
            group_results = []
            for number_set in numbers:
                prize = calculator.calculate_prize(number_set, latest_draw['numbers'])
                group_results.append({
                    'numbers': number_set,
                    'prize': prize
                })
            results[group_name] = group_results
        
        return jsonify({
            'draw_info': latest_draw,
            'results': results,
            'total_prize': sum(
                sum(r['prize'] for r in group_results)
                for group_results in results.values()
            )
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)