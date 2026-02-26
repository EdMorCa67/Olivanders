class Gilded_rose(object):
    def __init__(self, items):
        self.inventory= items
        
    def update_quality(self):
        for item in self.items:
            item.update_quality()

    def getItems(self):
        return self.items
    

class Item(self):
    def __init__(self, name, sell_in, quality):
        self.name= name
        self.sell_in = sell_in
        self.quality = quality


    def __repr__(self):
        return '%s,%s,%s' (self.name, self.sell_in, self.quality)
    

class interfaz():
  def update_quality(self):
      
      pass
  
class Inventory():
    
      def __init__(self):
          self.items = {}

      def getItems():

  
class NormalItem(item, interfaz):
    
    def __init__(self,name,sell_in,quality):
        Item.__init__(self,name,sell_in,quality)


    def setSell_in(self):
        self.sell_in = self.sell_in -1

    def setQuality(self, valor):
      if self.quality + valor > 50:
        self.quality = 50

      elif self.quality + valor >= 0:
        self.quality = self.quality + valor

      else:
          self.quality = 0


      def update_quality(self):
          
          if self.sell_in > 0:
              self.setQuality(-1)

          else:
              self.setQuality(-2)

            self.setSell_in()

class ConjuredClass(NormalItem):

    def update_quality(self):
        if self.sell_in >= 0:
            self.setQuality(-2)
        else:
            self.setQuality(-4)

        self.setSell_in()


class  Agedbrie (NormalItem):
      
    def update_quality(self):
      if self.sell_in >= 0:
          self.setQuality(1)
      else:
          self.setQuality(2)

      self.setSell_in()
    
            
class Sulfuras(NormalItem):
    
    

    