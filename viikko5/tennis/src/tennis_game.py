class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_score(self):
        min_score_to_win = 4

        if self.player1_score == self.player2_score:
            return self.get_tied_score()

        if self.player1_score >= min_score_to_win or self.player2_score >= min_score_to_win:
            return self.get_advantage_or_win_score()
        
        return self.get_normal_score()
    
    def get_tied_score(self):
        if self.player1_score == 0:
            return "Love-All"
        elif self.player1_score == 1:
            return "Fifteen-All"
        elif self.player1_score == 2:
            return "Thirty-All"
        else:
            return "Deuce"
        
    def get_advantage_or_win_score(self):
        score_difference = self.player1_score - self.player2_score
        if score_difference == 1:
            return "Advantage player1"
        elif score_difference == -1:
            return "Advantage player2"
        elif score_difference >= 2:
            return "Win for player1"
        else:
            return "Win for player2"
        
    def get_normal_score(self):
        score = ""
        present_score = 0
    
        for i in range(1, 3):
            if i == 1:
                present_score = self.player1_score
            else:
                score = score + "-"
                present_score = self.player2_score

            if present_score == 0:
                score = score + "Love"
            elif present_score == 1:
                score = score + "Fifteen"
            elif present_score == 2:
                score = score + "Thirty"
            elif present_score == 3:
                score = score + "Forty"

        return score