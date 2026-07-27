class father:
    def f_f(self):
        print("good hair")

class mother:
    def m_f(self):
        print("beautiful eyes")
class grandfather:
     def g_f(self):
          print("facial symmetry")

class son(father,mother,grandfather):
        pass

s=son()
s.f_f()
s.m_f()
s.g_f()