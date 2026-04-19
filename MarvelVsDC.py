import pandas as pd
import json
from sleeper_wrapper import League
from copy import deepcopy

########################################################################################################################
#                                                Marvel vs DC                                                          #
########################################################################################################################


if __name__ == '__main__':
    #Generate Standings
    PodList = []
    ColumnList = ["Team Name", "Wins", "Losses", "Points For", "Username", "UserID", "Username", "Pod", "PodID"]
    PodNames = ["Poison Ivy", "Bane", "Lex Luthor", "The Joker", "Batman", "Zatanna", "Green Lantern", "Green Arrow", "Doctor Strange", "Rocket Raccoon", "Captain America", "Iron Man", "Thanos", "Magneto", "Loki", "Dark Phoenix"]
    OverallStandings = []

    PoisonIvyPod = League("829926920081776640")
    PoisonIvyPod.get_league()

    BanePod = League("829926179552235520")
    BanePod.get_league()

    LexLuthorPod = League("829925564264603648")
    LexLuthorPod.get_league()

    TheJokerPod = League("829924669267230720")
    TheJokerPod.get_league()

    BatmanPod = League("829923750949556224")
    BatmanPod.get_league()

    ZatannaPod = League("829922975233994752")
    ZatannaPod.get_league()

    GreenLanternPod = League("829922032841003008")
    GreenLanternPod.get_league()

    GreenArrowPod = League("829921099256045568")
    GreenArrowPod.get_league()

    DoctorStrangePod = League("829919731963256832")
    DoctorStrangePod.get_league()

    RocketRaccoonPod = League("829919058857168896")
    RocketRaccoonPod.get_league()

    CaptainAmericaPod = League("829917409736491008")
    CaptainAmericaPod.get_league()

    IronManPod = League("829915439206363136")
    IronManPod.get_league()

    ThanosPod = League("829912914319233024")
    ThanosPod.get_league()

    MagnetoPod = League("829911375944978432")
    MagnetoPod.get_league()

    LokiPod = League("829902949487607808")
    LokiPod.get_league()

    DarkPhoenixPod = League("829894675669315584")
    DarkPhoenixPod.get_league()

    PodList.append(PoisonIvyPod)
    PodList.append(BanePod)
    PodList.append(LexLuthorPod)
    PodList.append(TheJokerPod)
    PodList.append(BatmanPod)
    PodList.append(ZatannaPod)
    PodList.append(GreenLanternPod)
    PodList.append(GreenArrowPod)
    PodList.append(DoctorStrangePod)
    PodList.append(RocketRaccoonPod)
    PodList.append(CaptainAmericaPod)
    PodList.append(IronManPod)
    PodList.append(ThanosPod)
    PodList.append(MagnetoPod)
    PodList.append(LokiPod)
    PodList.append(DarkPhoenixPod)

    # PodCount = 0
    # for Pod in PodList:
    #     UserDataList = []
    #     PodStandings = []
    #     PodStandingsTuple = Pod.get_standings(Pod.get_rosters(), Pod.get_users())
    #
    #     y = 0
    #     for x in PodStandingsTuple:
    #         PodStandings.append(list(PodStandingsTuple[y]))
    #         y += 1
    #
    #     users = Pod.get_users()
    #     #print Comma delimited user info - display name, user id, team name, league id
    #     #print(users[0].get('display_name') + "," + users[0].get('user_id') + "," +  users[0].get('metadata').get('team_name') + ",PoisonIvyPod," +  users[0].get('league_id'))
    #     for user in users:
    #         userDataListUser = []
    #         userDataListUser.append(user.get('display_name'))
    #         userDataListUser.append(user.get('user_id'))
    #         if(user.get('metadata').get('team_name') != None):
    #             userDataListUser.append(user.get('metadata').get('team_name'))
    #         else:
    #             userDataListUser.append(user.get('display_name'))
    #         userDataListUser.append(PodNames[PodCount])
    #         userDataListUser.append(user.get('league_id'))
    #         UserDataList.append(userDataListUser)
    #
    #
    #     for team in PodStandings:
    #         for user in UserDataList:
    #             if(team[0] == user[2]):
    #                 for y in user:
    #                     team.append(y)
    #                 break
    #
    #     PodCount += 1
    #     for UserData in PodStandings:
    #         OverallStandings.append(UserData)
    #
    # OverallStandings.sort(key=lambda x: (-int(x[1]), -int(x[2]), -float(x[3])))
    #
    # pd.DataFrame(data=OverallStandings, columns=ColumnList).to_excel('MarvelVsDCStandings.xlsx')
    #
    #
    #
    # # #Make Bracket
    # # Bracket = []
    # #
    # # for BracketCount in range(0, 64):
    # #     Matchup = []
    # #     EndCount = 127 - BracketCount
    # #
    # #     Matchup.append(OverallStandings[BracketCount])
    # #     Matchup.append(OverallStandings[EndCount])
    # #     Bracket.append(Matchup)
    # #
    # # pd.DataFrame(data=Bracket).to_excel("Bracket.xlsx")
    #
    # #Save Weekly Standings to compare bracket wins and guillo pts 11-17
    # with open('Week15Standings.txt', 'w') as f:
    #     f.write(json.dumps(OverallStandings))
    #
    # # with open('Bracket.txt', 'w') as B:
    # #      B.write(json.dumps(Bracket))
    #
    #
    #
    #
    #
    # # #Make next round of bracket
    # # with open('Week14Standings.txt', 'r') as W9:
    # #     Week9Standings = json.loads(W9.read())
    # #
    # # with open('Week15Standings.txt', 'r') as W10:
    # #     Week10Standings = json.loads(W10.read())
    # #
    # # with open('NewBracket.txt', 'r') as B:
    # #     LoadedBracket = json.loads(B.read())
    # #
    # # NewBracket = []
    # # ManualReview = ['Manual Review']
    # #
    # # for match in LoadedBracket:
    # #     NewMatchup = []
    # #     for standing in Week10Standings :
    # #             if(standing[5] == match[0][5] and standing[8] == match[0][8]) :
    # #                 Player1NewPoints = standing[3]
    # #                 Player1OldPoints = match[0][3]
    # #             if (standing[5] == match[1][5] and standing[8] == match[1][8]):
    # #                 Player2NewPoints = standing[3]
    # #                 Player2OldPoints = match[1][3]
    # #
    # #     if(float(Player1NewPoints) - float(Player1OldPoints) > float(Player2NewPoints) - float(Player2OldPoints)) :
    # #         match[0][3] = Player1NewPoints
    # #         NewMatchup.append(match[0])
    # #     elif(float(Player1NewPoints) - float(Player1OldPoints) < float(Player2NewPoints) - float(Player2OldPoints)) :
    # #         match[1][3] = Player2NewPoints
    # #         NewMatchup.append(match[1])
    # #     else :
    # #         NewMatchup.append(ManualReview)
    # #
    # #
    # #     NewBracket.append(NewMatchup[0])
    # #
    # # pd.DataFrame(data=NewBracket).to_excel("Test.xlsx")
    # #
    # # # Make New Pairings Bracket
    # # ThisWeeksBracket = []
    # #
    # # for BracketCount in range(0, 2):
    # #     Matchup = []
    # #     EndCount = 3 - BracketCount
    # #
    # #     Matchup.append(NewBracket[BracketCount])
    # #     Matchup.append(NewBracket[EndCount])
    # #     ThisWeeksBracket.append(Matchup)
    # #
    # # pd.DataFrame(data=ThisWeeksBracket).to_excel("NewBracket.xlsx")
    # #
    # # with open('NewBracket.txt', 'w') as f:
    # #     f.write(json.dumps(ThisWeeksBracket))
    #
    #
    #
    #
    # #Guillo Tracking Week 11
    #
    # #Week 10
    # with open('Week10Standings.txt', 'r') as W9:
    #     Week9Standings = json.loads(W9.read())
    #
    # #Current Week
    # with open('Week15Standings.txt', 'r') as W10:
    #     Week10Standings = json.loads(W10.read())
    #
    # # #Current Bracket
    # # with open('NewBracket.txt', 'r') as B:
    # #     CurrentBracket = json.loads(B.read())
    #
    #
    # NewGuillo = []
    # NewestGuillo = []
    #
    # for standing9 in Week9Standings:
    #     NewMatchup = []
    #     for standing in Week10Standings :
    #             if(standing9[5] == standing[5] and standing9[8] == standing[8]) :
    #                 standing.append(float(standing[3])-float(standing9[3]))
    #                 NewGuillo.append(standing)
    #
    # #Last Week Guillo Top X
    # with open('TopXGuilloStandings.txt', 'r') as W9:
    #     TopXLastWeek = json.loads(W9.read())
    #
    # for player in TopXLastWeek:
    #     for playernew in NewGuillo:
    #         if (player[5] == playernew[5] and player[8] == playernew[8]):
    #             # playernew.append(1)
    #             NewestGuillo.append(playernew)
    #
    # # for record in NewestGuillo:
    # #     if(record[10] != 1):
    # #         record.remove()
    #
    # NewestGuillo.sort(key=lambda x: (-int(x[9])))
    #
    # with open('GuilloStandings.txt', 'w') as G:
    #     G.write(json.dumps(NewestGuillo))
    #
    # pd.DataFrame(data=NewestGuillo).to_excel("GuilloStandings.xlsx")
    #
    #
    # TopX = NewestGuillo[0:40]
    #
    # with open('TopXGuilloStandings.txt', 'w') as G:
    #     G.write(json.dumps(TopX))
    #
    # pd.DataFrame(data=TopX).to_excel("TopXGuilloStandings.xlsx")








    # # Winstreak Calc
    # MUS = ZatannaPod.get_matchups(14)
    # managers = ZatannaPod.get_scoreboards(ZatannaPod.get_rosters(), ZatannaPod.get_matchups(14), ZatannaPod.get_users(),'std', 14)
    # rosters = ZatannaPod.get_rosters()
    # users = ZatannaPod.get_users()
    #
    # print(managers)
    # print(" ")
    # print(MUS)
    # print(" ")
    # print(rosters)
    # print(" ")
    # print(users)
    # print(" ")
    #
    # for p in users:
    #     print(p)
    #
    # print(" ")
    #
    # for mu in MUS:
    #     print(mu)
    #
    # print(" ")
    #
    # MappedRosters = ZatannaPod.map_rosterid_to_ownerid(ZatannaPod.get_rosters())
    #
    # print(MappedRosters)
    # print(MappedRosters[2])








    #NON-STANDINGS CODE
    # CURRENTWEEK = 15
    # MUS = ZatannaPod.get_matchups(CURRENTWEEK)
    # managers = ZatannaPod.get_scoreboards(ZatannaPod.get_rosters(), ZatannaPod.get_matchups(CURRENTWEEK), ZatannaPod.get_users(),'std', CURRENTWEEK)
    # rosters = ZatannaPod.get_rosters()
    # users = ZatannaPod.get_users()
    #
    # print(ZatannaPod)
    #
    # print(" ")
    #
    # for mu in MUS:
    #     print(mu)
    #
    # print(" ")
    # MappedRosters = ZatannaPod.map_rosterid_to_ownerid(ZatannaPod.get_rosters())


    ##############NEW GUILLOTINE CODE - PLAYOFFS DONT UPDATE STANDINGS####################

    #CURRENTWEEK = 11

    AllPodScoresByWeek = []
    GUILLOTINE = []

    for CURRENTWEEK in range(11, 17):

        WeeklyScores = []
        for pod in PodList:
            PodUsers = pod.get_users()
            PodID = PodUsers[0].get('league_id')
            MappedRosters = pod.map_rosterid_to_ownerid(pod.get_rosters())
            PodMatchups = pod.get_matchups(CURRENTWEEK)
            RosterID = 1

            for roster in MappedRosters:
                TeamScore = []
                if(roster == RosterID):
                    TeamScore.append(RosterID)
                    TeamScore.append(MappedRosters[roster])
                    TeamScore.append(PodID)
                    TeamScore.append(PodMatchups[RosterID-1].get('points'))
                    WeeklyScores.append(TeamScore)
                    GUILLOTINE.append(deepcopy(TeamScore))
                RosterID += 1
        AllPodScoresByWeek.append(WeeklyScores)

    # GUILLOTINE.append(deepcopy(AllPodScoresByWeek[0]))

    for score in GUILLOTINE:
        score[3] = 0.0

    for WeekOfScores in AllPodScoresByWeek:
        for score in WeekOfScores:
            for team in GUILLOTINE:
                if(score[1] == team[1] and score[2] == team[2]):
                    team[3] += score[3]

    # for guilloscore in GUILLOTINE:
    #         print(guilloscore)

    #Last Week Guillo Top X
    with open('LiveTopXGuilloStandings.txt', 'r') as W9:
        TopXLastWeek = json.loads(W9.read())

    for player in TopXLastWeek:
        for playernew in GUILLOTINE:
            if (player[5] == playernew[1] and player[8] == playernew[2]):
                player[9] = playernew[3]

    # for rec in TopXLastWeek:
    #     if(rec[5] == '389124383437783040' and rec[8] == '829919731963256832'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '576248885461848064' and rec[8] == '829925564264603648'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '473792884416442368' and rec[8] == '829926179552235520'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '708539658442723328' and rec[8] == '829922032841003008'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '358119901564841984' and rec[8] == '829915439206363136'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '562261614093455360' and rec[8] == '829894675669315584'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '326268306698797056' and rec[8] == '829919731963256832'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '621373820493701120' and rec[8] == '829926920081776640'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '813876103432249344' and rec[8] == '829894675669315584'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)
    #     if(rec[5] == '736644550755508224' and rec[8] == '829922975233994752'):
    #         print(rec)
    #         TopXLastWeek.remove(rec)


    TopXLastWeek.sort(key=lambda x: (-int(x[9])))

    with open('LiveGuilloStandings.txt', 'w') as G:
        G.write(json.dumps(TopXLastWeek))

    pd.DataFrame(data=TopXLastWeek).to_excel("LiveGuilloStandings.xlsx")

    LiveTopX = TopXLastWeek[0:20]

    with open('LiveTopXGuilloStandings.txt', 'w') as G:
        G.write(json.dumps(LiveTopX))

    pd.DataFrame(data=LiveTopX).to_excel("LiveTopXGuilloStandings.xlsx")





















# ########################################################################################################################
# #                                                ULTIMATE SHOWDOWN                                                     #
# ########################################################################################################################
# #Generate Standings
#     PodList = []
#     ColumnList = ["Team Name", "Wins", "Losses", "Points For", "Username", "UserID", "Username", "Pod", "PodID"]
#     PodNames = ["My Hero Academia", "Avatar The Last Airbender", "Harry Potter", "Pokemon", "Hunter X Hunter", "Super Mario", "Transformers", "Star Wars"]
#     OverallStandings = []
#
#     MyHeroPod = League("821193718567653376")
#     MyHeroPod.get_league()
#
#     AvatarPod = League("821192930613100544")
#     AvatarPod.get_league()
#
#     HarryPotterPod = League("821192413660979200")
#     HarryPotterPod.get_league()
#
#     PokemonPod = League("821191278086725632")
#     PokemonPod.get_league()
#
#     HXHPod = League("820163050526056448")
#     HXHPod.get_league()
#
#     MarioPod = League("819805467021791232")
#     MarioPod.get_league()
#
#     TransformersPod = League("819103778769862656")
#     TransformersPod.get_league()
#
#     StarWarsPod = League("817787777864294400")
#     StarWarsPod.get_league()
#
#
#     PodList.append(MyHeroPod)
#     PodList.append(AvatarPod)
#     PodList.append(HarryPotterPod)
#     PodList.append(PokemonPod)
#     PodList.append(HXHPod)
#     PodList.append(MarioPod)
#     PodList.append(TransformersPod)
#     PodList.append(StarWarsPod)
#
#
#     PodCount = 0
#     for Pod in PodList:
#         UserDataList = []
#         PodStandings = []
#         PodStandingsTuple = Pod.get_standings(Pod.get_rosters(), Pod.get_users())
#
#         y = 0
#         for x in PodStandingsTuple:
#             PodStandings.append(list(PodStandingsTuple[y]))
#             y += 1
#
#         users = Pod.get_users()
#         #print Comma delimited user info - display name, user id, team name, league id
#         #print(users[0].get('display_name') + "," + users[0].get('user_id') + "," +  users[0].get('metadata').get('team_name') + ",MyHeroPod," +  users[0].get('league_id'))
#         for user in users:
#             userDataListUser = []
#             userDataListUser.append(user.get('display_name'))
#             userDataListUser.append(user.get('user_id'))
#             if(user.get('metadata').get('team_name') != None):
#                 userDataListUser.append(user.get('metadata').get('team_name'))
#             else:
#                 userDataListUser.append(user.get('display_name'))
#             userDataListUser.append(PodNames[PodCount])
#             userDataListUser.append(user.get('league_id'))
#             UserDataList.append(userDataListUser)
#
#
#         for team in PodStandings:
#             for user in UserDataList:
#                 if(team[0] == user[2]):
#                     for y in user:
#                         team.append(y)
#                     break
#
#         PodCount += 1
#         for UserData in PodStandings:
#             OverallStandings.append(UserData)
#
#     OverallStandings.sort(key=lambda x: (-int(x[1]), -int(x[2]), -float(x[3])))
#
#     pd.DataFrame(data=OverallStandings, columns=ColumnList).to_excel('UltimateShowdownStandings.xlsx')
#
#
#
#
#
#     #Save Weekly Standings to compare bracket wins and guillo pts 11-17
#     with open('USWeek13Standings.txt', 'w') as f:
#         f.write(json.dumps(OverallStandings))





