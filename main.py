
# add shop too and in the show we will have like food guns sword and soo on


shop_food = ['apple','pie', 'steak','golden carrot', 'fish','potion']
shop_tools = ['stick','iron sword', 'gun','metal pipe', 'fish sword','shield',]
invertory = []


class Shopfood:
    def __init__(self):
        self.items = {
            "apple": 5,
            "pie": 25,
            "steak": 50,
            "golden carrot" : 115,
            "fish" : 45,
            "potion": 250
        }

    def buy(self, player , item_name):

        if item_name in self.items:
            price = self.items[item_name]

            if player.money >= price:
                player.money -= price
                player.add_item(item_name)

                print(f'u bought {item_name}')
                print(f'money left: {player.money}')

            else:
                print('not enough money')

        else:
            print('item not found')

    def show_shop(self):
        print('=== SHOP ===')

        for item, price in self.items.items():
            print(f'{item} - {price} coins')


class  Player:
    def __init__(self, name , hp ): # אני צריכה לעשות כזה כאילו פרופרטי כזה לHP ושם done!!
        self.name = name
        self.hp = hp
        self.level = 0
        self.invet = []
        self.money = 100


# חיים/hp, heath
    @property
    def hp(self):
        return self.__hp

    @hp.setter
    def hp(self, new_hp):
        self.__hp = new_hp

#       שם/name
    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, new_name):
        self.__name = new_name

# in inventory we have add item and remove item , show the inventoy etc... soo i need like to show it here in python umm ye good luck for me
    def add_item(self, item):
        self.invet.append(item)
        print(f'{item} was added to inventory')

# i think i need to check if i have item מסוים in the inventory so then i can remove it from the list u k
    def remove_item(self, item):
        if item in self.invet:
            self.invet.remove(item)
            print(f'{item} was removed to inventory')
        else:
            print(f'{item} in not in the inventory ')


    def show_intet(self):
        if len(self.invet) == 0:
            print('inventory is empty')

        else:
            print('INVENTROY:')
            for item in self.invet:
                print('--', item)

        # print(self.invet) #כן כן אני יודעת שאני גאונה
        # pass #idk how too show it like idk what to do

    def get_money(self, other_player):

        damage = 25

        other_player.hp -= damage

        print(f'{self.name} attacked {other_player.name}')
        print(f'{other_player.name} hp : {other_player.hp}')

        if other_player.hp <= 0:

            reward = 50

            self.money += reward

            print(f'{other_player.name} died')
            print(f'{self.name} got {reward} coins')
            print(f' money now: {self.money}')

class Healer(Player):

    def heal(self):

        heal_price = 50

        if self.money >= heal_price:

            self.money -= heal_price
            self.hp += 50

            print(f'{self.name} healed +50 hp')
            print(f'money left: {self.money}')
            print(f'hp now: {self.hp}')



        else:
            print('not enough money')


    def heal_other(self, other_player):

        other_player.hp += 25

        print(f'{other_player.name} got healed')




class Tank(Player):
    def __init__(self, name, hp, damegee):  # אני צריכה לעשות כזה כאילו פרופרטי כזה לHP ושם done!!
        super().__init__(name, hp)
        self.damegee = 12
        self.hp = 250

    # @property
    # def damegee(self):
    #     return self.__damegee
    #
    # @damegee.setter
    # def damegee(self, new_damgee):
    #     self.__damegee = new_damegee


    def attaked(self,other_player):



        other_player.hp -= self.damegee

        print(f' tank attacked {other_player.name}')
        print(f'{other_player.name} hp : {other_player.hp}')

        if self.hp <= 0:

            reward = 150

            other_player.money += reward

            print(f' tank died')
            print(f'{other_player.name} got {reward} coins')
            print(f' money now: {other_player.money}')

player1 = Player('cake', 100)
player2 = Healer('loshka', 50)
tankk = Tank('b-1200', 250, 12)

tankk.attaked(player1)
player1.get_money(tankk)



# player1.get_money(player2)
# # print(player2.hp)
# print(player1.money)











