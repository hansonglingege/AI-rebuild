#面向对象
class hero:
    def __init__(self):
        self.name = "亚索"
        self.age = 18
        self.gender = "男"
    def skill(self):
        self.q = "斩钢闪"
        self.w = "风之障壁"
        self.e = "踏前斩"
    def ultimate(self):
        self.r = "狂风绝息斩"
hero1 = hero()
print(f"英雄名称:{hero1.name}")
print(f"英雄年龄:{hero1.age}")
print(f"英雄性别:{hero1.gender}")
print("英雄技能：")
hero1.skill(hero1)
print(f"Q技能:{hero1.q}")
print(f"W技能:{hero1.w}")
print(f"E技能:{hero1.e}")
print("英雄大招：")
hero1.ultimate(hero1)
print(f"R技能:{hero1.r}")
hero2 = hero()
hero2.name = "剑姬"
hero2.age = 20
hero2.gender = "女"
print(f"英雄名称:{hero2.name}")
print(f"英雄年龄:{hero2.age}")
print(f"英雄性别:{hero2.gender}")
print("英雄技能：") 
hero2_skill = hero.skill(hero2)
hero2.q = "阿尔法突袭"
hero2.w = "反击风暴"
hero2.e = "无畏冲锋"
print(f"Q技能:{hero2.q}")
print(f"W技能:{hero2.w}")
print(f"E技能:{hero2.e}")
print("英雄大招：")
hero2_ultimate = hero.ultimate(hero2)
hero2.r = "华丽阿尔姿"
print(f"R技能:{hero2.r}")
