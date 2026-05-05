from getkey import getkey

from sys import argv
#OK
def parse_game(game_file_path: str) ->dict:
    """A function who reads the game file and and return
     dictionnary with the principale  information."""
    with open(game_file_path, 'r', encoding='utf-8') as file:
        dico = {}
        list_file = file.read().split('\n')
        car = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        height_game = 0
        for elem in list_file:
            if '|' in elem:
                height_game += 1
        dico['height'] = height_game
        width_game = len(list_file[1])-2
        dico['width'] = width_game
        dico['cars'] = []
        for elem2 in range(len(list_file)):
            for elem3 in range(len(list_file[elem2])):
                if (list_file[elem2][elem3] in car) and (list_file[elem2][elem3] == list_file[elem2][elem3+1]):
                    counter = 0
                    try:
                        for i  in range (dico['width']+2):
                            if list_file[elem2][elem3+i] == list_file[elem2][elem3]:
                                counter += 1
                    except:
                        test = [list_file[elem2][elem3],(elem3-1,elem2-1),'h',counter]
                        dico['cars'] += [test]
                        car.remove(list_file[elem2][elem3])
                elif (list_file[elem2][elem3] in car) and (list_file[elem2][elem3] == list_file[elem2+1][elem3]):
                    counter = 0
                    try:
                        for i in range(dico['height'] + 2):
                            if list_file[elem2+i][elem3] == list_file[elem2][elem3]:
                                counter += 1
                    except:
                        test = [list_file[elem2][elem3],(elem3 - 1, elem2 - 1), 'v', counter]
                        dico['cars'] += [test]
                        car.remove(list_file[elem2][elem3])
        cars = sorted(dico['cars'], key =lambda x: x[0])
        dico['cars'] = []
        for elem4 in cars:
            dico['cars'] += [[elem4[1],elem4[2],elem4[3]]]
        for elem5 in list_file:
            if elem5.isnumeric():
                dico['max_moves'] = int(elem5)
    return dico

#Mettre les indices pour les couleur
def get_game_str(game: dict, current_move_number: int) -> str:
    """A fonction who converts the dictionnary into string who is composed
    with the grid and the currennt move of the player"""
    matrix = []
    res = ''
    matrix += [['+']+['-']*game['width']+['+']]
    for i in range(game['height']):
        matrix += [['|']+['.']*game['width']+['|']]
    matrix += [['+'] + ['-'] * game['width'] + ['+']]
    count = 0
    count2 = 0
    for elem in game['cars']:
        x,y = elem[0][0],elem[0][1]
        if elem[1] == 'h':
            for elem1 in range(elem[2]):
                if count == 0:
                    matrix[y+1][x+1+elem1],matrix[y+1][game['width']+1] = f"\u001b[47m{chr(count+ord('A'))}\u001b[0m",'.'
                else:
                    matrix[y  + 1][x + 1+elem1] = f"\u001b[4{count2%7}m{chr(count+ord('A'))}\u001b[0m"
        else:
            for elem1 in range(elem[2]):
                matrix[y+elem1+1][x+1] = f"\u001b[4{count2%7}m{chr(count+ord('A'))}\u001b[0m"
        if count !=  6:
            count += 1
            count2 += 1
        elif count2 == 6:
            count += 1
            count2 = 1
    for elem2 in range(len(matrix)):
        for elem3 in range(len(matrix[elem2])):
            res += matrix[elem2][elem3]+' '
        res += '\n'
    res += str(current_move_number)+'/'
    res += str(game['max_moves'])
    return res

#OK
def verification_cars_border(game: dict, car_index: int, direction: str)->tuple:
    """"A function who checks if it's possible to do  the next move next to the border"""
    res = True
    if game['cars'][car_index][0][1] == 0 and direction == 'UP' and game['cars'][car_index][1] == 'v':
        res = False
        (x, y) = game['cars'][car_index][0]
        y = 0
        game['cars'][car_index][0] = (x, y)
    elif game['cars'][car_index][0][0] == 0 and direction == 'LEFT' and game['cars'][car_index][1] == 'h':
        res = False
        (x, y) = game['cars'][car_index][0]
        x = 0
        game['cars'][car_index][0] = (x, y)
    elif (game['cars'][car_index][0][0]+game['cars'][car_index][2]) == game['width'] and direction == 'RIGHT' and game['cars'][car_index][1] == 'h':
        res = False
        (x, y) = game['cars'][car_index][0]
        x = game['width']-game['cars'][car_index][2]
        game['cars'][car_index][0] = (x, y)
        if (game['cars'][0][0][0]+game['cars'][0][2]) == game['width']:
            res = True
    elif (game['cars'][car_index][0][1]+game['cars'][car_index][2]) == game['width'] and direction == 'DOWN' and game['cars'][car_index][1] == 'v':
        res = False
        (x, y) = game['cars'][car_index][0]
        y = game['width']-game['cars'][car_index][2]
        game['cars'][car_index][0] = (x, y)
    else:
        x, y = game['cars'][car_index][0][0], game['cars'][car_index][0][1]
    return (res,x,y)

#OK
def verification_between_cars_horizontal(game: dict, car_index: int, direction: str)->tuple:
    """A function who checks if it's possible to do  the next move next beetween cars
     especially for horizontal car"""
    res = True
    x,y = game['cars'][car_index][0][0],game['cars'][car_index][0][1]
    length = game['cars'][car_index][2]
    for elem in game['cars']:
        (x1,y1) = elem[0]
        ver_hor = elem[1]
        length1 = elem[2]
        #Look if it's possible to go to the right for cars who are horizontal
        #OK
        if direction == 'RIGHT' and game['cars'][car_index][1] == 'h' and x+length == x1 and y == y1 and ver_hor == 'h':
            res = False
        #OK
        elif direction == 'RIGHT' and game['cars'][car_index][1] == 'h' and x+length == x1 and y >= y1 and y < y1+length1  and ver_hor == 'v':
            res = False
        #OK
        elif direction == 'LEFT' and game['cars'][car_index][1] == 'h' and  x == x1+length1 and y == y1 and ver_hor == 'h':
            res = False
        #OK
        elif direction == 'LEFT' and game['cars'][car_index][1] == 'h' and x1+1 == x and y1+length1 > y and y1 <= y and ver_hor == 'v':
            res = False
        else:
            x, y = game['cars'][car_index][0][0], game['cars'][car_index][0][1]
    return (res,x,y)

#OK
def verification_between_cars_vertical(game: dict, car_index: int, direction: str)->tuple:
    """A function who checks if it's possible to do  the next move next beetween cars,
    especially for vertical car"""
    res = True
    x, y = game['cars'][car_index][0][0], game['cars'][car_index][0][1]
    length = game['cars'][car_index][2]
    for elem in game['cars']:
        (x1, y1) = elem[0]
        ver_hor = elem[1]
        length1 = elem[2]
        #
        if direction == 'DOWN' and game['cars'][car_index][1] == 'v'and y + length == y1 and x == x1  and ver_hor == 'v':
            res = False
        #
        elif direction == 'DOWN' and game['cars'][car_index][1] == 'v'and x < x1 + length1 and x >= x1 and y+length == y1 and ver_hor == 'h':
            res = False
        #
        elif direction == 'UP' and game['cars'][car_index][1] == 'v'and y == y1+length1 and x == x1  and ver_hor == 'v':
            res = False
        #OK
        elif direction == 'UP' and game['cars'][car_index][1] == 'v' and x < x1 + length1 and x >= x1 and y == y1+1 and ver_hor == 'h':
            res = False
        else:
            x, y = game['cars'][car_index][0][0], game['cars'][car_index][0][1]
    return (res,x,y)

#OK
def move_car(game: dict, car_index: int, direction: str) ->bool:
    """A function who allows the movement of the car, based on all the function verification"""
    res = False
    (x,y) = game['cars'][car_index][0]
    match direction:
        case 'RIGHT':
            if game['cars'][car_index][1] == 'h':
                res = verification_between_cars_horizontal(game,car_index,direction)[0] and verification_cars_border(game, car_index, direction)[0]
                x = verification_between_cars_horizontal(game,car_index,direction)[1] if res == False else (x:= x+1)
        case 'LEFT':
            if game['cars'][car_index][1] == 'h':
                res = verification_between_cars_horizontal(game, car_index, direction)[0] and verification_cars_border(game, car_index, direction)[0]
                x = verification_between_cars_horizontal(game, car_index, direction)[1] if res == False else (x := x - 1)
        case 'UP':
            if game['cars'][car_index][1] == 'v':
                res = verification_cars_border(game, car_index, direction)[0] and verification_between_cars_vertical(game, car_index, direction)[0]
                y = verification_cars_border(game,car_index,direction)[2]  if res == False else (y:= y-1)
        case 'DOWN':
            if game['cars'][car_index][1] == 'v':
                res = verification_cars_border(game, car_index, direction)[0] and verification_between_cars_vertical(game, car_index, direction)[0]
                y = verification_cars_border(game, car_index, direction)[2] if res == False else (y:= y+1)
    game['cars'][car_index][0] = (x,y)
    return res

#OK
def is_win(game:dict)->bool:
    """A function who checks if the player finishes the game"""
    res = False
    x = game['cars'][0][0][0]
    length =game['cars'][0][2]
    sortie = game['width']
    if x+length == sortie:
        res = True
    return res

#OK
def play_game(game:dict)->int:
    """A function who allows to play the game by using information from
    the other functions"""
    stop_game,choice2_car = True, None
    current_move_number = 0
    while stop_game:
        try:
            if int(current_move_number) == 0:
                 print(get_game_str(game, current_move_number))
                 print()
                 print()
            direction_cars = None
            choice_cars = getkey()
            if is_win(game):
                res = 0
                stop_game = False
            if str(choice_cars) == 'ESCAPE':
                res = 2
                stop_game = False
            elif str(choice_cars) == 'LEFT' or str(choice_cars) == 'RIGHT' or str(choice_cars) == 'UP' or str(
                    choice_cars) == 'DOWN':
                raise IOError
            elif len(choice_cars) == 1:
                raise KeyboardInterrupt
            if str(choice_cars) != 'ESCAPE':
                direction_cars = getkey()
                if direction_cars == 'ESCAPE':
                    res = 2
                    stop_game = False
            """if int(current_move_number) == game['max_moves']:
                res = 1
                stop_game = False
                validation = move_car(game, (ord(choice_cars.lower()) - (ord('a'))), direction_cars)
                if validation == False:
                    current_move_number -=1
            if stop_game == True:
                current_move_number += 1
                validation = move_car(game, (ord(choice_cars.lower()) - (ord('a'))), direction_cars)
                if validation == False:
                    current_move_number -= 1
                choice2_car = choice_cars
                if is_win(game):
                    res = 0
                    stop_game = False"""
        except IOError:
            if choice2_car != None:
                current_move_number += 1
                validation = move_car(game, (ord(choice2_car.lower()) - (ord('a'))), choice_cars)
                if validation == False:
                    current_move_number -= 1
                print(get_game_str(game, current_move_number))
                print()
                print()
            if is_win(game):
                res = 0
                stop_game = False
            if  current_move_number == game['max_moves']:
                res = 1
                stop_game = False
            if str(choice_cars) == 'ESCAPE':
                res = 2
                stop_game = False
            if len(choice_cars) == 1:
                choice2_car = choice_cars
        except KeyboardInterrupt:
            if len(choice_cars) == 1:
                if is_win(game):
                    res = 0
                    stop_game = False
                choice2_car = choice_cars
        finally:
            if int(current_move_number) == game['max_moves']:
                res = 1
                stop_game = False
            if stop_game == False and res == 2:
                print('====' * game['width'])
                print(get_game_str(game, current_move_number))
            if stop_game == False and res != None and res != 2:
                print('====' * game['width'])
    return res

def main():
    test = argv[1]
    game = parse_game(test)
    print(game)
    test = play_game(game)
    if test == 1:
        print('----' * game['width'])
        print("GAME OVER: You can't move")
    elif test == 0:
        print('----' * game['width'])
        print('GOOD JOB \nYou did it')
        print('See you in the next game ^^')
    elif test == 2:
        print('----' * game['width'])
        print('So you give up hein')
        print("Nice try ^^'")
    return None

if __name__ == "__main__":
    main()