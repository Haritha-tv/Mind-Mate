import datetime
import time
FILE_NAME="mood_data.txt"
def add_mood():
    print("\n select your mood today:")
    print("1.Happy")
    print("2.Neutral")
    print("3.Stressed")
    print("4.Tired")
    choice=input("Enter your choice(1-4):")
    moods={
        "1":"Happy",
        "2":"Neutral",
        "3":"Stressed",
        "4":"Tired"   
          }
    if choice in moods:
       note=input("Write a short note(optional):")
       today=datetime.datetime.now().strftime("%d-%m-%y %H:%M")
       with open(FILE_NAME,"a")as file:
         file.write(f"{today}|{moods[choice]}|{note}\n")

       print("mood saved successfully!")
    else:
       print("invalid choice")
def study_suggestion():
   print("\n How are you feeling right now?")
   print("1.Happy")
   print("2.Neutral")
   print("3.Stressed")
   print("4.Tired")
   choice=input("enter your choice(1-4):")
   if choice=="1":
      print("\n Happy Mood Detected")
      print(".try deep study for 45 minutes")
      print(".Revise important topics")
      print(".take a short 10 min break")
   elif choice=="2":
        print("\n Neutral mood detected")
        print(".Study for 30 minutes")
        print(".Practise problems")
        print(".Take 5 min break")
   elif choice=="3":
      print("\n Stressed mood detected")
      print(".Try Pomodoro(25 min study+5min break)")
      print(".Take deep breath")
      print(".Avoid heavy topics")
   elif choice=="4":
      print("\n Tired mood detected")
      print(".Do light revision only")
      print(".Listen to calm music")
      print(".Rest well")
   else:
      print("invalid choice.")
def focus_timer():
         minutes=int(input("\n Enter focus time in minutes:"))
         print("Focus time  started... stay focused!")
         time.sleep(minutes*60)
         print("Time's up! Take a break")
def view_history():
            print("\n Mood History:\n")
            try:
               with open(FILE_NAME,"r")as file:
                  data=file.read()
               if data.strip()==" ":
                  print("No records found")
               else:
                  print(data)
            except FileNotFoundError:
              print("No mood data found yet.")
def main_menu():
   while True:
      print("\n======MindMate======")
      print("1.Add Todays Mood")
      print("2.Get Study Suggestion")
      print("3.Start Focus Timer")
      print("4.view mood History")
      print("5.Exit")
      choice=input ("Enter your choice(1-5):")
      if choice=="1":
         add_mood()
      elif choice=="2":
         study_suggestion()
      elif choice=="3":
         focus_timer()
      elif choice=="4":
         view_history()
      elif choice=="5":
         print("Thank you for using MindMate!")
         break
      else:
         print("invalid option.Try again.")
         
         
main_menu()
      



      
      
