class ElectricityBill:
    def CalculateBill(self,Unit):
        self.Unit=Unit
        BillAmount=Unit*5
        print("The Electric BillAmount",BillAmount)
#Child class
class DomesticBill(ElectricityBill):
    def CalculateBill(self,Unit):
        self.Unit=Unit
        if Unit<=100:
            BillAmount=self.Unit*5
            print("The Domestic Bill Amount is", BillAmount)
        else:
            BillAmount=(100*5+((self.Unit-100)*3)) 
            print("The Domestic Bill Amount is",BillAmount )

#child class 2
class CommericalBill(ElectricityBill):
    def CalculateBill(self,Unit):
        self.Unit=Unit
        BillAmount=self.Unit*8
        tax=BillAmount*0.10
        print("The Commerical Bill Amount is ",BillAmount+tax)
ObjDomesticBill=DomesticBill()
ObjCommericalBill=CommericalBill()
ObjElectricityBill=ElectricityBill()


ObjElectricityBill.CalculateBill(150)
ObjDomesticBill.CalculateBill(150)
ObjCommericalBill.CalculateBill(30)
        
    
