import MODULE_KDA as mkd

try:
	Kills = mkd.whole_number('Enter Kills: ')
	Deaths = mkd.whole_number('Enter Deaths: ')
	Assists = mkd.whole_number('Enter Assists: ')

	kda = mkd.calculation_kda(Kills, Deaths, Assists)
	print('KDA = ', round(kda, 2))
	print(mkd.rank_kda(kda))
except (ValueError, ZeroDivisionError) as e:
	print("Invalid input:", e)