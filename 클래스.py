class Weekpay:
    name="홍길동"
    age = 13

    def output(self): #self라는 매개변수는 객체 자신의 주소값을 전달한다. 
                      #다른 언어에서는 this라고 부르고 자동으로 붙지만 파이썬은 반드시
                      #내가 기술해야 한다 
        print(self.name, self.age)

w1 = Weekpay() #객체 또는 인스턴스 
w1.output()
