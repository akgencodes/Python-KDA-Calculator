from fractions import Fraction

def whole_number(prompt):
    raw = input(prompt).strip()

    try:
        value = float(Fraction(raw))
    except ValueError:
        value = float(raw)

    if value.is_integer():
        number = int(value)

        if number < 0:
            raise ValueError('Value cannot be negative.')

        return number

    else:
        raise ValueError('Invalid input. Value must be a whole number.')

def calculation_kda(Kills, Deaths, Assists):
	if Deaths == 0:
		return Kills + Assists
	return (Kills + Assists) / Deaths

def rank_kda(kda):
	if kda >= 6:
		return('high elo')
	elif kda <= 4:
		return('low elo')
	else:
		return 'average'
