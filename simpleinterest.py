#simpleinterest.py
#program to calculate simple interest
import sys
def calculate_simple_interest(principal,rate,time):
    """Calculate simple interest given principal,rate,and time."""
    return(principal*rate*time)/100

if __name__ == "__main__":
   print("=== Simple Interesr Calculater ===")
   try:
       if len(sys.argv) == 4:
    #case 1:Argument passed(for jenkins or CLI)
          p = float(sys.argv[1])
          r = float(sys.argv[2])
          t = float(sys.argv[3])
       else:
    #case 2:No arguments passed(for console use)
          p = float(input("Enter the principal amount:"))
          r = float(input("Enter the rate of interest(%):"))
          t = float(input("Enter the time(in year):"))
       print("=== Program parameter === ")
       print("Principal Amount:", p) 
       print("Rate of Interest:", r)
       print("Time in years:", t)
       interest = calculate_simple_interest(p, r, t)
       print(f"\nSimple Interest = {interest:.2f}")
   except ValueError:
       print("Invalid input! Please enter numeric values.")             
    