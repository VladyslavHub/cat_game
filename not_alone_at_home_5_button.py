import random 
import tkinter as tk
 
 
class People: 
    def __init__(self, points, fatigue, season):         
        self.points=points 
        self.fatigue=fatigue 
        self.season=season 
        self.day=0 
        self.coupon=0 
        self.golden_CAT=0 
        self.fridge={"meat": 3,  
            "seafood": 0, 
            "tuna": 1,  
            "pabulum": 7,  
            "milk": 2,  
            "cream": 0} 
        self.fridge_price={'meat': 0.8,  
                "seafood": 1,  
                "tuna": 2.4,  
                "pabulum": 0.9,  
                "milk": 2,  
                "cream": 3} 
        self.citem=set(["ball", "jumper"]) 
 
    def __str__(self): 
        if self.season==1: 
            season_txt="winter" 
        elif self.season==2: 
            season_txt="spring" 
        elif self.season==3: 
            season_txt="summer" 
        elif self.season==4: 
            season_txt="autumn" 
        return f"points={round(self.points,2)}, fatigue={self.fatigue}, season={season_txt}"         
 
    def day_set(self): 
        self.points += 10
        self.day += 1
        if self.day>7: 
            self.day=1 
            self.season=self.season+1 
            if self.season>4: 
                self.season=1 
        luck=random.randint(1, 3)
        if self.fatigue >=1:  
            if luck ==1:
                txt1="You woke up at 6 a.m., hearing like cat scratches furniture"
            elif luck ==2:
                txt1="You woke up at 6 a.m. after cat's singing"
            else:
                txt1="You woke up at 6 a.m. after cat jumped on you"
        else:
            txt1="You woke up at 5 a.m. seeing cat's sleepy face"
        txt2="In 6.05 you decide to feed cat."
        txt = '\n'.join([txt1,txt2])
        #price today
        self.fridge_price['meat']=round(self.fridge_price['meat']+random.random(),2) 
        self.fridge_price["seafood"]=round(self.fridge_price["seafood"]+random.random(),2) 
        self.fridge_price["tuna"]=round(self.fridge_price["tuna"]+(random.random())*2.5,2) 
        self.fridge_price["pabulum"]=round(self.fridge_price["pabulum"]+random.random(),2) 
        self.fridge_price["milk"]=round(self.fridge_price["milk"]+(random.random())*2,2) 
        self.fridge_price["cream"]=round(self.fridge_price["cream"]+(random.random())*4,2) 
        return txt

 
    def point_set(self,point): 
        self.points = self.points + point 
 
    def fatigue_set(self, fat): 
        self.fatigue = self.fatigue + fat 
 
    def feeding(self, food, food_consumption): 
        if self.fridge.get(food)<food_consumption: 
            if self.fridge.get(food)==0: 
                self.points=self.points-4 
            else: 
                self.points=self.points-2 
                self.fridge[food]=0 
            mood_cat="angry" 
            txt="do you think that cat will not steal food\nin order to make game more realistic game\ndesiner propose to YOU not to eat food next 8 hours (that time may stack)"
            self.fatigue=self.fatigue+4 
        else: 
            self.fridge[food]=self.fridge[food]-food_consumption 
            self.points=self.points+1 
            mood_cat="happy"
            txt="cat likes you" 
            self.fatigue=self.fatigue+2         
        return mood_cat , txt
     
    def play(self, p): 
        mood="surprised" 
        if p=="play with cat":   
            self.points=self.points+3 
            self.fatigue =self.fatigue+1 
            mood="surprised"   
        if p=="continue working":   
            self.points=self.points-5 
            self.fatigue =self.fatigue+2
            mood="sad"        
        return mood     
   
    def market(self,food): 
        # self.market_price() 
        # print(self.fridge_price) 
        self.points=round(self.points-self.fridge_price[food],2) 
        self.fridge[food] +=1
        return True 
     
    def casino(self, c): 
        play_chance=0 
        txt=""
        if c=="small play for 2 points": 
            prize=random.randint(1,10) 
            if prize==1 or prize==2 or prize==3: 
                self.fridge["pabulum"]=self.fridge["pabulum"]+1 
                txt = "You recived a pabulum" 
            elif prize==4 or prize==5: 
                self.fridge["meat"]=self.fridge["meat"]+1 
                txt="You recived a meat" 
            elif prize==6: 
                self.fridge["cream"]=self.fridge["cream"]+1 
                txt="You recived a cream" 
            elif prize==7: 
                if "toy mouse" in self.citem: 
                    self.points=self.points+1.5 
                    txt="You already had this toy, so decided to exchange it for 1.5 points"
                else: 
                    self.citem.add("toy mouse") 
                    txt="You recived a toy mouse"
            elif prize==8: 
                if "toy fish" in self.citem: 
                    self.points=self.points+1.5 
                    txt="You already had this toy, so decided to exchange it for 1.5 points"
                else: 
                    self.citem.add("toy fish") 
                    txt="You recived a toy fish" 
            elif prize==9: 
                if "toy cat" in self.citem: 
                    self.points=self.points+1.5 
                    txt="You already had this toy, so decided to exchange it for 1.5 points"
                else: 
                    self.citem.add("toy cat") 
                    txt="You recived a toy cat" 
            elif prize==10: 
                self.coupon=self.coupon+1 
                txt="You recived coupon for free big play"
            self.points=self.points-2 
        if c=="big play for 10 points": 
            print("Miracle is about to be happen") 
            prize=random.randint(1,1000) 
            if prize==666: 
                txt="Miracle is about to be happen\nYou recived statue of a golden CAT\nYour luck suppressed the heavens" 
                if self.golden_CAT==0: 
                    play_chance=0.15 
                self.golden_CAT=self.golden_CAT+1 
                self.points=self.points+666666 
            else: 
                txt="Miracle is about to be happen\nYOU WON: 0.1 POINTS!!!"
                self.points=self.points-9.9 
                if self.coupon>0: 
                    self.coupon=self.coupon-1 
                    self.points=self.points+10 
        return play_chance ,txt
     
 
class Cats: 
    def __init__(self, name, nature, atack_chance, play_chance, food_consumption): 
        self.name=name 
        self.nature=nature 
        self.atack_chance=atack_chance 
        self.play_chance=play_chance 
        self.food_consumption=food_consumption 
        self.point_end_days=[]    
        self.mood ='happy'      
 
    def __str__(self): 
        return f'Hi, I am {self.name} and I am {self.nature} cat and I eat {self.food_consumption} packs at a time 😇' 
     
    def increase_atack_chance(self): 
        self.atack_chance=self.atack_chance+0.05 
 
    def decrease_atack_chance(self): 
        self.atack_chance=self.atack_chance-0.05 
 
    def mood_set(self, mood): 
        self.mood = mood 
 
    def describe_mood(self): 
        happy_cat = """now I am happy  
        /\_/\   
        ( ^_^ )   
        (  >  )~    
        """ 
        sad_cat = """now I am sad  
        /\_/\   
        ( T_T )   
        (  >  )~    
        """ 
        angry_cat = """now I am angry  
        /\_/\   
        ( >_< )   
        (  >  )~    
        """ 
        surprised_cat = """now I am surprised 
        /\_/\   
        ( 😮 )   
        (  >  )~    
        """ 
        if self.mood=='happy': 
            return happy_cat
        elif self.mood=='sad': 
            return sad_cat
        elif self.mood=='angry': 
            return angry_cat
        elif self.mood=='surprised': 
            return surprised_cat
     
    def attention(self, p): 
        if p=="play with cat": 
            txt = "You played with cat till cat was satisfied"
            self.mood='happy'  
            point = 3     
            fatigue=0                  
            if self.atack_chance>0.2: 
                self.decrease_atack_chance() 
        elif p=="push out cat and close doors":
            txt = "Unexpected situation" 
            point = -3   
            self.mood='surprised'
            fatigue=2 
            if self.atack_chance>0.2: 
                self.increase_atack_chance() 
        else: #"ignor him"
            point = -1
            txt = "After 10 min cat launced atack on your furniture"
            self.mood='sad'     
            fatigue=3 
        return txt, point, fatigue
    
    def ends_of_day(self, points): 
        self.point_end_days.append(points) 
        if len (self.point_end_days)>=2 and self.point_end_days[-1]<=0 and self.point_end_days[-2]<=0: 
            print(f"{self.name} is angry and run away with your documents on flat") 
            return 'bad' 
        return 'good' 
     
 

############################ window
class GameApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1000x700')
        self.root.title("Not Alone At Home - Cat Simulator")        
        self.buttons_list=[]
        #основне поле для відображення інфо
        self.text = tk.Text(root,font=("Arial", 12), bg="white", wrap=tk.WORD, height=20, width=80)
        self.text.place(x=20,y=20)          
        # Initialize game state 
        self.setup_game()

    def append_text(self, msg):
        self.text.insert(tk.END, msg + "\n")
        self.text.see(tk.END)

    def clear_buttons(self):
        for btn in self.buttons_list:
            btn.destroy()
        self.buttons_list.clear()

    def setup_game(self):
        txt="""game: Not Alone At home\n
        simulator where you have a cat or cat have you...\n
        each day you recive 10 points, one season lasts 7 days\n
        you have to feed cat 2 times\n
        you have 1 attempt each day cat's mythical box\n
        if you have less than 0 points by the end of 2 days in row, \n cat will find out about your bad reputation and run away with your documents from the apartment\n\n
        """
        self.append_text(txt)
        self.me = People(points=0, fatigue=0, season=1)
        self.append_text("-" * 100)
        self.append_text("choose cat's character:")
      
        x_pos=20
        characters =["belligerent nature","playfull nature","kind gourmand nature","strategic balance","random"]
        for elem in characters:
            btn = tk.Button(self.root, text=elem, font=("Arial", 12), bg="light blue",
                            command=lambda f=elem: self.setup_set(f,characters))
            btn.place(x=x_pos, y=400)
            self.buttons_list.append(btn)
            x_pos += 170


    def setup_set(self,choice,characters):
        self.clear_buttons()
        if choice == "random":
            choice = random.choice(characters[:-1])
            self.append_text(f"your random choose: {choice}")
        else:
            self.append_text(f"your choose: {choice}")
        cat_character = choice
        if cat_character=="belligerent nature":
            cat_atack_chance=0.5
            cat_play_chance=0.2
            food_consumption =1
        elif cat_character=="playfull nature":
            cat_atack_chance=0.1
            cat_play_chance=0.7
            food_consumption = 1
        elif cat_character=="kind gourmand nature":
            cat_atack_chance=0
            cat_play_chance=0.5
            food_consumption=2
        elif cat_character=="strategic balance":
            cat_atack_chance=0.1
            cat_play_chance=0.35
            food_consumption=1
        cat_name ="Cherchill"
        self.people = People(points=0, fatigue=0, season=1)
        self.cat = Cats(cat_name, cat_character, cat_atack_chance, cat_play_chance, food_consumption)
        self.new_day()

    def new_day(self):
        self.clear_buttons()
        txt=self.people.day_set()
        #start day
        self.append_text(f"\n---------------------------- day {self.people.day} -----------------------------")
        self.append_text(str(self.people))
        self.append_text(str(self.cat))
        self.append_text(self.cat.describe_mood())
        #fedding        
        self.feeding_get(txt,'morning')


    def feeding_get(self,txt, part_day):  
        self.clear_buttons()
        self.append_text("-" * 100)        
        self.append_text(txt)
        self.append_text(f"fridge: {self.people.fridge}")
        self.append_text("Select the food to feed the cat:")
        x_pos=20
        lst_btn =["meat", "seafood", "tuna", "pabulum", "milk", "cream", "random"]
        for elem in lst_btn:
            btn = tk.Button(self.root, text=elem, font=("Arial", 12), bg="light blue",
                            command=lambda f=elem: self.feeding_set(f, part_day))
            btn.place(x=x_pos, y=400)
            self.buttons_list.append(btn)
            x_pos += 100

    def feeding_set(self, food, part_day):
        self.clear_buttons()
        if food == "random":
            food = random.choice(list(self.people.fridge.keys()))
            self.append_text(f"your random choose: {food}")
        else:
            self.append_text(f"your choose: {food}")
        mood, txt = self.people.feeding(food, self.cat.food_consumption)
        self.cat.mood_set(mood)
        self.append_text(f"fridge: {self.people.fridge}")
        self.append_text(txt)
        self.append_text(str(self.people))
        self.append_text(self.cat.describe_mood())
        if part_day=="morning":
            self.market_get() 
        else:
            self.attention_get()  


    def market_get(self):  
        self.clear_buttons()
        total_items = sum(self.people.fridge.values()) 
        if total_items<=15 or random.random()<=0.25: 
            self.append_text("-" * 100) 
            total_items = sum(self.people.fridge.values())
            self.append_text(f"You decided to go to market\nTotal items in fridge: {total_items}"  )
            self.append_text(f"fridge: {self.people.fridge}")
            self.append_text("After you picked items for yourself you saw prices on food for cat" )
            self.append_text(f"market price: {self.people.fridge_price}")
            self.append_text(str(self.people))
            self.append_text("choose food OR skip market")
            x_pos=20
            lst_btn =["meat", "seafood", "tuna", "pabulum", "milk", "cream", "skip market"]
            for elem in lst_btn:
                btn = tk.Button(self.root, text=elem, font=("Arial", 12), bg="light blue",
                                command=lambda f=elem: self.market_set(f))
                btn.place(x=x_pos, y=400)
                self.buttons_list.append(btn)
                x_pos += 100
        else:
            self.play_get()


    def market_set(self, food):
        self.clear_buttons()
        self.append_text(f"your choose: {food}")
        if food == "skip market":
            self.play_get()
        else:
            self.people.market(food)
            self.append_text(f"fridge: {self.people.fridge}")
            self.append_text(str(self.people))
            self.play_get()        
         

    def play_get(self):
        self.clear_buttons()
        if random.random()<self.cat.play_chance: 
            self.append_text("-" * 100) 
            self.append_text('meow interrupted you, while you was working')
            self.append_text("choose: 1 play with cat, 2 continue working") 
            x_pos=20
            lst_btn =["play with cat", "continue working"]
            for elem in lst_btn:
                btn = tk.Button(self.root, text=elem, font=("Arial", 12), bg="light blue",
                                command=lambda f=elem: self.play_set(f))
                btn.place(x=x_pos, y=400)
                self.buttons_list.append(btn)
                x_pos += 130
        else:
            self.feeding_get('next feeding','evening')#########

    def play_set(self, f):
        self.clear_buttons()
        self.append_text(f"your choose: {f}")
        cat_mood = self.people.play(f)
        self.cat.mood_set(cat_mood)
        self.append_text(str(self.people))
        self.append_text(self.cat.describe_mood())
        self.casino_get()

    def casino_get(self):
        self.clear_buttons()
        if self.people.golden_CAT<1 and random.random()<=0.85: 
            self.append_text("-" * 100) 
            self.append_text("Recive a mythical price in cat's mythical box")
            self.append_text("choose: 1 for play with price 2 points, 2 big play for 10 points, 3 exit") 
            if self.people.coupon>0: 
                self.append_text(f"You have {self.people.coupon} coupons for a free big play") 
            x_pos=20
            lst_btn =["small play for 2 points", "big play for 10 points", "don't play"]
            for elem in lst_btn:
                btn = tk.Button(self.root, text=elem, font=("Arial", 12), bg="light blue",
                                command=lambda f=elem: self.casino_set(f))
                btn.place(x=x_pos, y=400)
                self.buttons_list.append(btn)
                x_pos += 170
        else:
            self.feeding_get('next feeding','evening')
    
    def casino_set(self, f):
        self.clear_buttons()
        self.append_text(f"your choose: {f}")
        play_chance,txt = self.people.casino(f)
        self.cat.play_chance += play_chance
        self.append_text(str(self.people))
        self.append_text(txt)
        self.feeding_get('next feeding','evening')


    def attention_get(self):
        if self.cat.mood !='happy' and random.random()>self.cat.atack_chance: 
            self.append_text("-" * 100)   
            self.append_text("After 5 min cat launched atack on you")                 
            self.append_text("1 play with cat, 2 push out cat and close doors") 
            x_pos=20
            lst_btn =["play with cat", "push out cat and close door", "ignor him"]
            for elem in lst_btn:
                btn = tk.Button(self.root, text=elem, font=("Arial", 12), bg="light blue",
                                command=lambda f=elem: self.attention_set(f))
                btn.place(x=x_pos, y=400)
                self.buttons_list.append(btn)
                x_pos += 210
        else:
            self.new_day_get()

    def attention_set(self, f):
        self.clear_buttons()
        self.append_text(f"your choose: {f}")
        txt, point, fatigue = self.cat.attention(f)
        self.people.points += point
        self.people.fatigue += fatigue
        self.append_text(str(self.people))
        self.append_text(self.cat.describe_mood())
        self.append_text(txt)
        self.new_day_get()                

    def new_day_get(self):
        self.clear_buttons() 
        self.append_text("-" * 100) 
        self.append_text('the day is over, choose: to start a new day  or other number to exit the game')
        x_pos=20
        lst_btn =["start new day", "exit game"]
        for elem in lst_btn:
            btn = tk.Button(self.root, text=elem, font=("Arial", 12), bg="light blue",
                            command=lambda f=elem: self.new_day_set(f))
            btn.place(x=x_pos, y=400)
            self.buttons_list.append(btn)
            x_pos += 130

    def new_day_set(self, f):
        self.cat.ends_of_day(self.people.points)
        self.clear_buttons()
        self.append_text("-" * 100) 
        self.append_text(f"your choose: {f}")
        if f=="start new day":        
            self.new_day()
        else: #"exit game"
            self.append_text(str(self.people))
            self.append_text(self.cat.describe_mood())
            result_days = self.cat.ends_of_day(self.people.points)
            if result_days == 'bad': 
                self.append_text("You lost the game and cat and flat 😟") 
            elif self.cat.mood == 'happy':
                self.append_text("You are the best cat's friend in the world 🎉")
            else:
                self.append_text("You need to be more careful with your cat's feelings ❤️")

         
        
    



################################################### call
root = tk.Tk()
app = GameApp(root)
root.mainloop()



