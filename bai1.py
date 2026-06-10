# code đã sửa
player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def display_kda_ranking(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        player_name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(f"{player_name}: KDA = {kda}")

        except ZeroDivisionError:
            print(f"{player_name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{player_name}: Lỗi dữ liệu không hợp lệ!")
            continue

display_kda_ranking(player_stats)