import json
from urllib import request
from player import Player


class PlayerReader:
    def __init__(self, url):
        self._url = url

    def get_players(self):
        players_file = request.urlopen(self._url)
        data = json.load(players_file)

        players = []

        for item in data:
            player = Player(
                item["name"],
                item["team"],
                item["goals"],
                item["assists"]
            )
            players.append(player)

        return players