from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_builder import QueryBuilder
from pathlib import Path

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")

LOG_FILE = Path(__file__).parent.parent / "mcp.log"


def log(message):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        print(message, file=file)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    log(f"top_scorers: {how_many}")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players of a team using its abbreviation, e.g. NYR."""
    log(f"team_players: {team}")
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(team: str = "", min_goals: int = 0,
                  min_assists: int = 0) -> list[str]:
    """Find players by team abbreviation, minimum goals and minimum assists."""
    log(f"query_players: {team}, {min_goals}, {min_assists}")

    query = QueryBuilder()

    if team:
        query = query.plays_in(team)

    query = query.has_at_least(min_goals, "goals")
    query = query.has_at_least(min_assists, "assists")

    return [str(player) for player in stats.matches(query.build())]

if __name__ == "__main__":
    mcp.run()