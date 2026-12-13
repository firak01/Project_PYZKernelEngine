# -*- coding: utf-8 -*-

'''
Created on 22.11.2026

@author: Fritz Lindhauer
'''

class HelloTryout_ClassWithConstructorGreetingPYZ:  
    sGreeting=''
    sName=''
          
    def __init__(self, sGreetingIn=''):
      if sGreetingIn!='':
        self.sGreeting=sGreetingIn
      else:
        self.sGreeting='Hallo'
        
      self.sName='n.n.'
    
    def compute(self, sName):
        return "Tryout: " + self.sGreeting + " " + sName
    
    def getName(self):
        return self.sName
        
    
# Code zum Test am Schluss, nur wenn diese Klasse direkt gestartet wird
if __name__ == "__main__":
    #Instanziere die Klasse mit dem passenden Namen
    hallo = HelloTryout_ClassWithConstructorGreetingPYZ('N´Abend')
    erg01 = hallo.compute('Welt')
    print(erg01) 
    
   
    
    