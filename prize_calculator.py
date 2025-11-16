class PrizeCalculator:
    def __init__(self):
        # 大乐透奖级设置（需要根据实际规则调整）
        self.prize_rules = {
            (5, 2): 5000000,  # 一等奖：5+2
            (5, 1): 100000,   # 二等奖：5+1
            (5, 0): 10000,    # 三等奖：5+0
            (4, 2): 3000,     # 四等奖：4+2
            (4, 1): 200,      # 五等奖：4+1
            (3, 2): 200,      # 六等奖：3+2
            (4, 0): 100,      # 七等奖：4+0
            (3, 1): 15,       # 八等奖：3+1
            (2, 2): 15,       # 九等奖：2+2
            (3, 0): 5,        # 十等奖：3+0
            (2, 1): 5,        # 十一等奖：2+1
            (1, 2): 5,        # 十二等奖：1+2
            (0, 2): 5         # 十三等奖：0+2
        }
    
    def calculate_prize(self, user_numbers, draw_numbers):
        """计算单注号码中奖金额"""
        user_front = user_numbers.split()[:5]
        user_back = user_numbers.split()[5:]
        
        draw_front = draw_numbers['front']
        draw_back = draw_numbers['back']
        
        # 计算匹配数量
        front_match = len(set(user_front) & set(draw_front))
        back_match = len(set(user_back) & set(draw_back))
        
        # 返回对应奖金
        return self.prize_rules.get((front_match, back_match), 0)