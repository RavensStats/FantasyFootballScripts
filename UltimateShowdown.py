import pandas as pd
import json
from sleeper_wrapper import League

if __name__ == '__main__':
    #Generate Standings
    PodList = []
    ColumnList = ["Team Name", "Wins", "Losses", "Points For", "Username", "UserID", "Username", "Pod", "PodID"]
    PodNames = ["My Hero Academia", "Avatar The Last Airbender", "Harry Potter", "Pokemon", "Hunter X Hunter", "Super Mario", "Transformers", "Star Wars"]
    OverallStandings = []

    MyHeroPod = League("821193718567653376")
    MyHeroPod.get_league()

    AvatarPod = League("821192930613100544")
    AvatarPod.get_league()

    HarryPotterPod = League("821192413660979200")
    HarryPotterPod.get_league()

    PokemonPod = League("821191278086725632")
    PokemonPod.get_league()

    HXHPod = League("820163050526056448")
    HXHPod.get_league()

    MarioPod = League("819805467021791232")
    MarioPod.get_league()

    TransformersPod = League("819103778769862656")
    TransformersPod.get_league()

    StarWarsPod = League("817787777864294400")
    StarWarsPod.get_league()


    PodList.append(MyHeroPod)
    PodList.append(AvatarPod)
    PodList.append(HarryPotterPod)
    PodList.append(PokemonPod)
    PodList.append(HXHPod)
    PodList.append(MarioPod)
    PodList.append(TransformersPod)
    PodList.append(StarWarsPod)


    PodCount = 0
    for Pod in PodList:
        UserDataList = []
        PodStandings = []
        PodStandingsTuple = Pod.get_standings(Pod.get_rosters(), Pod.get_users())

        y = 0
        for x in PodStandingsTuple:
            PodStandings.append(list(PodStandingsTuple[y]))
            y += 1

        users = Pod.get_users()
        #print Comma delimited user info - display name, user id, team name, league id
        #print(users[0].get('display_name') + "," + users[0].get('user_id') + "," +  users[0].get('metadata').get('team_name') + ",MyHeroPod," +  users[0].get('league_id'))
        for user in users:
            userDataListUser = []
            userDataListUser.append(user.get('display_name'))
            userDataListUser.append(user.get('user_id'))
            if(user.get('metadata').get('team_name') != None):
                userDataListUser.append(user.get('metadata').get('team_name'))
            else:
                userDataListUser.append(user.get('display_name'))
            userDataListUser.append(PodNames[PodCount])
            userDataListUser.append(user.get('league_id'))
            UserDataList.append(userDataListUser)


        for team in PodStandings:
            for user in UserDataList:
                if(team[0] == user[2]):
                    for y in user:
                        team.append(y)
                    break

        PodCount += 1
        for UserData in PodStandings:
            OverallStandings.append(UserData)

    OverallStandings.sort(key=lambda x: (-int(x[1]), -int(x[2]), -float(x[3])))

    pd.DataFrame(data=OverallStandings, columns=ColumnList).to_excel('UltimateShowdownStandings.xlsx')





    #Save Weekly Standings to compare bracket wins and guillo pts 11-17
    with open('Week13Standings.txt', 'w') as f:
        f.write(json.dumps(OverallStandings))
















