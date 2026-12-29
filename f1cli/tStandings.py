


def tStandings(getData, year):
    print()
    specURL = f"/{year}/constructorstandings"
    data = getData(specURL)

    arr = [
        "  Pos | Name              | Country    | Points",
        "  ---------------------------------------------"
    ]

    lists = data["StandingsTable"]["StandingsLists"]
    if not lists:
        print("No results yet")
        return
    standings = lists[0]["ConstructorStandings"]

    for team in standings:
        position = team["position"]
        name = team["Constructor"]["name"]
        country = team["Constructor"]["nationality"]
        points = team["points"]

        drLine = f"  {position:>3} | {name:<17} | {country:<10} | {points:>6}"
        arr.append(drLine)

    print("\n".join(arr))


    print()
