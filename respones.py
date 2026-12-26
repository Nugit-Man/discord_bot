from random import choice, randint
import os
import math
from objects import Person
from objects import kingCrimson
import glicko
import ai

def get_place(array,id):
    """
    Is given an array and an ID and finds where the ID is in the array, returns a -1 if it is not found
    """
    for i in range(len(array)):
        if (array[i].id == id):
            return i
    return -1

def get_array():
    """
    gets the array and returns it
    """
    fin = open("accounts.txt","r")
    array = []

    while True:
        text = fin.readline()
        if(text == ""): break
        array.append(Person(text.split(",")))
    fin.close()
    return array

def save_array(array):
    """
    Saves the array to the file
    """
    fout = open("accounts.txt","w")
    for i in range(len(array)):
        fout.write(array[i].tostr()+"\n")

def is_registered(id):
    """
    Checks is a person is registered and returns a boolean
    """
    array = get_array()
    for i in range(len(array)):
        if (array[i].id == id):
            return True
    return False

def register(id,name):
    """
    Makes sure that the username being registered is valid before registering
    """
    for i in range(len(name)):
        if("1234567890qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM ".find(name[i]) == -1):
            return "This username is not valid, no special characters are allowed"
    fout = open("accounts.txt","a")
    fout.write(Person.blank(id,name)+"\n")
    return "You have registered sucsessfully"

def drinks(id):
    array = get_array()
    place = get_place(array,id)
    if (place == -1):
        return "You are not registered"
    array[place].beer_count += 1
    save_array(array)
    return f"You drank a beer! You have drank {array[place].beer_count} beers"

def beef_dip(message,id):
    """
    everything to do with the beef dip command
    """
    array = get_array()
    place = get_place(array,id)


    if(message == "count"):
        count = array[place].beef_dip_count
        return f"You have had {count} beef dips"
    elif(message == "rank"):
            count = array[place].beef_dip_rank
            return f"You are a rank {count} beef dipper"
    elif(message == "have"):
        if(array[place].beef_dip_rank == 5):
            array[place].beef_dip_count += 1
            save_array(array)
            return "You have beef dipped"
        else:
            return "Only a tier 5 beef dipper can do this"
    elif(message.startswith("<@")):
        if(array[place].beef_dip_rank != 5):
            return "Only a tier 5 beef dipper can do this"
        #Add a beef dip for everyone who ate a beef dip together
        unregistered = 0
        registered = 0

        for i in range(message.count("@")):
            find = int(message.split("@") [i+1].split(">")[0])
            spot = get_place(array,find)
            if(spot != -1):
                registered += 1
                array[spot].beef_dip_count += 1
            else: unregistered += 1
        save_array(array)

        if(unregistered != 0):
            return f"Added a beef dip to {registered} users. {unregistered} are not registered"
        else:
            return f"{registered} people beef dipped"
    elif(message.startswith("rankup <@")):
        if(array[place].beef_dip_rank != 5):
            return "Only a tier 5 beef dipper can do this"
        message = message.split("@")[1].split(">")
        place = get_place(array,int(message))
        array[place].beef_dip_rank += 1
        if(array[place].beef_dip_rank == 6):
            array[place].beef_dip_rank = 5
        return f"{array[place].name} has sucsessfully ranked up to rank {array[place].beef_dip_rank}"
    elif(message == "help"):
        return """`count` show how many times you beef dipped
`rank` see your beef dip rank
`have` up your beef dip counter by 1
`<ping someone> <ping someone>` up those peoples beef dip counter by 1
`rankup <ping someone> ranks up the pinged person`
`help` see this message"""
    else:
        return "Please use a sub-command or do `help` for a list of sub commands"

def add_hourly():
    """
    Adds 1 to the current hourly value
    """
    fin = open("global.txt","r")
    list = []

    #Read from the file
    while True:
        text = fin.readline().strip()
        if (text == ""):
            break
        list.append(text)
    fin.close()

    #Make the change
    change = list[0]
    change = change.split(":")
    change[0] = change[0]+":"
    change[1] = str(int(change[1]) + 1)
    list[0] = change[0]+change[1]

    #Put it all back into the file
    fout = open("global.txt","w")
    for i in range(len(list)):
        fout.write(list[i]+"\n")
    fout.close()

def hourly():
    """
    Pulls the current hourly value
    """
    fin = open("global.txt","r")
    text = fin.readline()
    text = text.split(":") [1]
    fin.close()
    return int(text)

def add_hourly():
    """
    Adds 1 to the current hourly value
    """
    fin = open("global.txt","r")
    list = []

    #Read from the file
    while True:
        text = fin.readline().strip()
        if (text == ""):
            break
        list.append(text)
    fin.close()

    #Make the change
    change = list[0]
    change = change.split(":")
    change[0] = change[0]+":"
    change[1] = str(int(change[1]) + 1)
    list[0] = change[0]+change[1]

    #Put it all back into the file
    fout = open("global.txt","w")
    for i in range(len(list)):
        fout.write(list[i]+"\n")
    fout.close()

def reset_hourly():
    """
    Resets the hourly value in global to 0
    """
    fin = open("global.txt","r")
    list = []

    #Read from the file
    while True:
        text = fin.readline().strip()
        if (text == ""):
            break
        list.append(text)
    fin.close()

    #Make the change
    change = list[0]
    list[0] = change [:12] +"0"

    #Put it all back into the file
    fout = open("global.txt","w")
    for i in range(len(list)):
        fout.write(list[i]+"\n")
    fout.close()

def money(message,id):
    """
    Dealing with the money command, getting the bonus and seeing your streak
    """
    array = get_array()
    place = get_place(array,id)

    #Check if the hourly bonus is ready
    if(hourly() != 0):
        bonus = hourly() + array[place].money_streak + 2
        reset_hourly()
        array[place].money_streak += 1
        for i in range(len(array)):
            if(array[i].id != id):
                array[i].money_streak = 0

        array[place].money += bonus
        save_array(array)

        return f"You got the ${bonus} bonus"
    elif(message == "streak"):
        return f"You currently have a {array[place].money_streak} streak"
    elif(message == "amount"):
        return f"You have ${array[place].money}"
    elif(message == "help"):
        return """`streak` see your current money streak
`amount` view your current balence
(top of every hour) get the hourly bonus
`help` see this message"""



    return "Please add a sub command or use `help` for a list of sub commands"

def leaderboard(type):
    """
    Gets a leaderboard for the given type
    """
    if(type == "money"):
        key = "money"
    elif(type == "beer"):
        key = "beer_count"
    elif(type == "beefdip" or type == "beef"):
        key = "beef_dip_count"
    else:
        return "not a valid leaderboard, valid leaderboards are:\nmoney, beer, beef dip"
    array = get_array()
    text = ""
    for i in range(min(10,len(array))):
        low = -1
        by = ""
        spot = -1
        for j in range(len(array)):
            check = getattr(array[j],key)
            if(check>low):
                low = check
                by = array[j].name
                spot = j
        text += f"{i+1}: {low} by {by}\n"
        array.pop(spot)
    return text

def quote_add(text):
    """
    Adds a quote to the database if the person is found
    """
    quote = text.split("-")[0].strip()
    by = text.split("-")[1].strip()
    fin = open("quotes.txt","r")
    while True:
        text = fin.readline().strip()
        if (text == ""):
            fin.close()
            return "User not found, do `COMMAND NOT MADE YET` to see who you can quote"
        if (text == by):
            fout = open("quotes\\"+by+".txt","a")
            fout.write(quote+"\n")
            fout.close()
            fin.close()
            return "Quote added sucsessully!"

def update_ratings():
    """updates the ratings for the given game
    
    Arguemnts:
        game: ID of game
        
    Returns:
        0: task sucsessful"""

    print(0)
    game_list = []
    fin = open("kingCrimson/matches.txt","r")
    while True:
        balls = fin.readline().strip()
        if(balls == ""): break
        game_list.append(balls)
    fin.close()
    print(1)
    player_list = []
    fin = open("kingCrimson/songs.txt","r")
    while True:
            balls = fin.readline().strip()
            if(balls == ""): break
            player_list.append(kingCrimson(balls.split("|")))
    fin.close()
    print(222)
    for i in range(len(game_list)):
        print(21)
        print(game_list[i].split(",")[0].strip())
        #pull the winer and lser of the current match
        winner = int(game_list[i].split(",")[0].strip())
        loser = int(game_list[i].split(",")[1].strip())
        print(3)
        #Calculate the two players gRD though could probably just do this for everyone elsewhere to prevent repeat
        player_list[winner].gRD = glicko.gRD(player_list[winner].RD)
        player_list[loser].gRD = glicko.gRD(player_list[loser].RD)
        print(4)
        #Pull Es values because we are going to be using them a few times
        Es_winner = glicko.Es(player_list[loser].gRD,player_list[winner].rating,player_list[loser].rating)
        Es_loser = glicko.Es(player_list[winner].gRD,player_list[loser].rating,player_list[winner].rating)
        print(5)
        #Add the values to d2 (not yet multiplied by q2)
        player_list[winner].d2sum += player_list[loser].gRD**2 * Es_loser * (1-Es_loser)
        player_list[loser].d2sum += player_list[winner].gRD**2 * Es_winner * (1-Es_winner)
        print(6)
        """#add the values to the scoresum (also here is where draws come into accout)
        if(game_list[i].tie == "True"):
            player_list[winner].scoresum += player_list[loser].gRD * (.5-Es_winner)
            player_list[loser].scoresum += player_list[winner].gRD * (.5-Es_loser)
            player_list[winner].ties += 1
            player_list[loser].ties += 1
        else:"""
        player_list[winner].scoresum += player_list[loser].gRD * (1-Es_winner)
        player_list[loser].scoresum += player_list[winner].gRD * (0-Es_loser)
        #player_list[winner].wins += 1
        #player_list[loser].loses += 1
        #indent up to here if docstring is removed
    print(7)
    #Update each players r and RD (Also make sure to skip users who didn't play to avoid division by 0)
    for i in range(len(player_list)):
        if(player_list[i].d2sum != 0):
            #first, multiply d2 by q2
            player_list[i].d2sum *= glicko.q()**2
            player_list[i].d2sum = (player_list[i].d2sum)**-1
            print(player_list[i].d2sum)
            #Update their rating
            player_list[i].rating += (glicko.q()*player_list[i].scoresum/((1/player_list[i].RD**2)+(1/player_list[i].d2sum)))
            #Finally, update their RD
            player_list[i].RD = math.sqrt(((1/player_list[i].RD**2)+(1/player_list[i].d2sum))**-1)
    print(8)
    #clear game log
    fout = open("kingCrimson/matches.txt","w")
    fout.close()
    print(9)
    fout = open("kingCrimson/songs.txt","w")
    for i in range(len(player_list)):
        fout.write(player_list[i].tostr() + "\n")
    fout.close()
    print(10)
    #Finally, randomize the songs
    num = []
    for i in range(10):
        num.append(randint(0,106))
    file = []
    fin = open("global.txt","r")
    while True:
        crap = fin.readline()
        if(crap == ""):
            break
        file.append(crap)
    fin.close()
    print(11)
    fout = open("global.txt","w")
    fout.write(str(file[0]))
    fout.write(str(file[1]))
    fout.write(f"King Crimson:{num[0]},{num[1]},{num[2]},{num[3]},{num[4]},{num[5]},{num[6]},{num[7]},{num[8]},{num[9]}\n")
    if(len(crap) > 3):
        for i in range (3,len(crap)):
            fout.write(file[i])
    fout.close()



    return 0

def shop():
    fin = open("shop.txt","r")
    response = "## Shop:\n"
    count = 1
    while True:
        text = fin.readline()
        if(text==""):
            break
        response += f"{count}. {text.split(',')[1].strip()} for ${text.split(',')[0]}\n"
        count += 1
    fin.close()

    return response

def buy(text, id):
    fin = open("shop.txt","r")
    adress = int(text.split(" ")[1].strip())

    for i in range(adress):
        item = fin.readline()

    #Make sure that the item is real
    if(item == ""):
        return "Not an item"

    array = get_array()
    place = get_place(array, id)

    price = int(item.split(",")[0])

    if(array[place].money < price):
        return "Not enough money to buy this"

    #Buy the item
    array[place].money -= price
    if(adress == 1):
        array[place].case_count += 1
    elif(adress == 2):
        array[place].cs2 += 1
    elif(adress == 3):
        array[place].card_packs += 1

    save_array(array)
    return f"You have bought {item.split(',')[1].strip()}"

def king_crimson(text):
    print(text)
    """Everything done with our king Crimson rankings"""
    #Get the song list, because it wil be useful for everything
    songs = []
    fin = open("kingCrimson/songs.txt","r")
    while True:
        balls = fin.readline()
        if(balls == ""): break
        songs.append(kingCrimson(balls.split("|")))
    fin.close()
    fin = open("global.txt","r")
    #skip to line 3, no need to make a for loop with how little I have to skip
    fin.readline()
    fin.readline()
    list = fin.readline()
    list = list.strip().split(":")[1].split(",")
    fin.close()

    if(text.startswith("matches")):
        #Shows todays matches
        
        match = "Todays Matches:\n"
        match += f"Match 1. (A):{songs[int(list[0])].name} vs (B):{songs[int(list[1])].name}\n"
        match += f"Match 2. (A):{songs[int(list[2])].name} vs (B):{songs[int(list[3])].name}\n"
        match += f"Match 3. (A):{songs[int(list[4])].name} vs (B):{songs[int(list[5])].name}\n"
        match += f"Match 4. (A):{songs[int(list[6])].name} vs (B):{songs[int(list[7])].name}\n"
        match += f"Match 5. (A):{songs[int(list[8])].name} vs (B):{songs[int(list[9])].name}"
        return match
    elif(text.startswith("rank")):

        #Allowing a person to say which song they like more
        ranking = text.split(" ")
        shift = (int(ranking[1])-1) *2
        if(ranking[2]=="a"):
            Winner = 0
            Loser = 1
        elif(ranking[2]=="b"):
            Winner = 1
            Loser = 0
        else: 
            return f"{ranking[2]} is Invalid"
        fout = open("kingCrimson/matches.txt","a")
        fout.write(f"{list[Winner+shift]},{list[Loser+shift]}\n")
        fout.close()
        return f"{songs[int(list[Winner+shift])].name} Beat {songs[int(list[Loser+shift])].name}"

    
    elif(text.startswith(",help")):
        return "`,kc matches` look at todays current matches\n`,kc rank <num> <A/B>` vote that in match <num> that <A/B> is better"
    elif(text.startswith("leaderboard")):
        fin = open("kingCrimson/songs.txt","r")
        songs = []
        while True:
            balls = fin.readline().strip()
            if(balls == ""): break
            songs.append(kingCrimson(balls.split("|")))
        fin.close()
        leaderboard = ""
        if(text == "leaderboard bottom"):
            for i in range(min(10,len(songs))):
                low = 10000.0
                by = ""
                spot = -1
                for j in range(len(songs)):
                    check = songs[j].rating
                    if(check<low):
                        low = check
                        by = songs[j].name
                        spot = j
                leaderboard += f"{i+1}: {by}\n"
                songs.pop(spot)
            return leaderboard
        else:
            for i in range(min(10,len(songs))):
                low = 0.0
                by = ""
                spot = -1
                for j in range(len(songs)):
                    check = songs[j].rating
                    if(check>low):
                        low = check
                        by = songs[j].name
                        spot = j
                leaderboard += f"{i+1}: {by}\n"
                songs.pop(spot)
            return leaderboard



    else:
        return "Not a valid command, do `,kc help` for a list of valid commands"

def help():

    """
    Time to make an actual help command I guess
    """
    return "Current Commands:\n```,ai\n,register\n,leaderboard\n,drink\n,beefdip\n,money\n,kc\n,shop\n,buy\n,inventory```"

def inventory(id):
    """
    Pulls someone's inventory and shows it to them
    """
    array = get_array()
    place = get_place(array,id)
    inv = "## General Items:\n"
    inv += f"Kfrat Cases: {array[place].case_count}\n"
    inv += f"CS2 Cases: {array[place].cs2}\n"
    inv += f"Card Packs: {array[place].card_packs}\n"
    inv += "## Case Items:\n"
    if(len(array[place].inventory) == 0):
        inv += "None\n"
    inv += "## Badges:\n"   
    if(len(array[place].badges) == 0):
        inv += "None\n"
    inv += "## Cards:\n"
    if(len(array[place].cards) == 0):
        inv += "None\n"

    return inv

#Response based on message sent
def get_response(user_input: str,username, nameID, channel):
    text = ""
    return_channel = channel
    lowered: str = user_input.lower()

    print(channel)

    #Check for kfrat ai
    if(ai.is_ai(channel) and (not lowered.startswith(","))):
        a,b = ai.main(user_input,channel)
        return a,b

    #Return a random string when the criteria are met, a little trolling
    elif ((lowered.find("what") != -1) & (len(lowered)>10) & (lowered.count(" ") > 4)) or(randint(1,1000) == 120):
        text = choice(["Ah shit, here we go again ...",
                      "Let's go, open up, it's time for parkour",
                      "What will the next act entail?",
                      "It's becuase this amuses me",
                      "How many times has it been now...",
                      "Now then, play it out for me",
                      "I am afraid I cannot allow you to proceed",
                      "And that's the real battle here",
                      "You shall face dispair",
                      "Let's just hear him out",
                      "You must yeild",
                      "That's what it's all about",
                      "Must this go on?",
                      "Sometimes, it is better to simply not",
                      "Once more",
                      "Keep it Comming",
                      "What statistical value does this have",
                      "Why must things have to go this way?",
                      "Wow that was really cool :thumbs_up:",
                      "I am not crazy!",
                      "I know he swapped those numbers!",
                      "And there's nothing more American than shooting a man in this Walmart of a world",
                      "Check the internet lately?",
                      "You're not cringe. You're just fucking racist",
                      "The value of a human life is negative",
                      "Your IQ is the room tempature of Alaska",
                      "I am Papa's special fucking boy!",
                      "I can see sounds",
                      "I can hear colours",
                      "I forgot how to shit",
                      "Oh Stewie, I'm so full off poo",
                      "GORP!",
                      "Fish",
                      "gay",
                      "Error 420: KYS",
                      "This is why we can't have nice things",
                      "Why must you be like this?",
                      "Why can't you just be normal?",
                      "Someone grab the popcorn",
                      "Everybody do the flop",
                      "Cookie's are pretty tasty",
                      "0.25 A presses",
                      'Well TJ """"""""""Henry"""""""""" Yoshi',
                      "You need to update your home to the death barrier",
                      "Is that a mother fucking mistake edition reference?",
                      "Is that a Jojo's refernce",
                      "Where it all began...",
                      "Let's go back to 1-1",
                      "Preheat the oven to 350",
                      "I'm hot stuff",
                      "May be slow, no need to rush you",
                      "This is the end of it all as we know it",
                      "Just Lean",
                      "How can this be?",
                      "What is truely your plan here?",
                      "I am Retep",
                      "I am evil Peter",
                      "merry christmas",
                      "||Haste||",
                      "When Village Done?",
                      "No changes were made",
                      "Everyone! Get in the car! We're leaving this town, NOW!",
                      "Hurmet!!!! Purple!!",
                      "Ah! What the?! This isn't the car!!!",
                      "Breads done",
                      "Yeah x is just a value of x"
                      ])
    
    elif (lowered.startswith(",kc ")):
        text = king_crimson(lowered[4:])

    #Join the ai shit
    elif(lowered == ",ai"):
        text = "Please do `,ai join` in your DM's with Kfrat to join the ai system"
    elif(lowered == ",ai join"):
        text = "MAKE SURE YOU ARE DM'ing Kfrat Nerd, do `,ai join confirm` to actually join"
    elif(lowered == ",ai join confirm"):
        fout = open("ai/channels.txt","a")
        fout.write(str(channel)+"\n")
        text = "You are now a kfrat AI user, please help fill out responses you get and feel free to make your own!"

    #help
    elif(lowered == ",help"):
        text= help()

    #Register
    elif(lowered.startswith(",register ")):
        if(is_registered(nameID)):
            text = "You are already registered nerd"
        else:
            text = register(nameID, user_input.split(" ")[1])

    #check the leaderboards
    elif(lowered.startswith(",leaderboard")):
        if(lowered.count(" ") > 0):
            text = leaderboard(lowered.split(" ") [1])
        else:
            text = "not a valid leaderboard, valid leaderboards are:\nmoney, beer, beef dip"

    #Add a drink
    elif(lowered.startswith(",drink")):
        if(not is_registered(nameID)):
            text = "You are not registered"
        else:
            text = drinks(nameID)
    
    #Shop and buy
    elif(lowered.startswith(",shop")):
        text = shop()
    elif(lowered.startswith(",buy")):
        text = buy(lowered,nameID)

    #Beef dip command
    elif(lowered.startswith(",beef dip")):
        if(not is_registered(nameID)):
                    text = "You are not registered"
        else:
            lowered = lowered [10:]
            text = beef_dip(lowered,nameID)
    elif(lowered.startswith(",beefdip")):
        if(not is_registered(nameID)):
                    text = "You are not registered"
        else:
            lowered = lowered [9:]
            text = beef_dip(lowered,nameID)

    #The money command
    elif(lowered.startswith(",money")):
        if(not is_registered(nameID)):
            text = "You are not registered"
        else:
            lowered = lowered [7:]
            text = money(lowered,nameID)

   #Error lines if the command is invalid
    elif lowered.startswith(","):
        text = choice([
            "not valid",
            "Trolled Idiot",
            "gay",
            ":banana:"
        ])
   
    return text, return_channel