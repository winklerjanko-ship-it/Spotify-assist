print("Welcome to the Beatsearch")
import pyautogui
import pyperclip

x_spotify = 1572 # spotify icon x koordinate
y_spotify = 270  # spotify icon y koordinate



x_Bibliotheksuche_ = 40           # Playlist Suche x koordinate
y_Bibliotheksuche_ = 185          # Playlist Suche y koordinate
x_Bibliotheksuche_löschen = 187   # Playlist Suche löschen x koordinate
y_Bibliotheksuche_löschen = 190   # Playlist Suche löschen y koordinate

x_Bibliotheksuche_abspielen = 49  #playlist abspielen x koordinate
y_Bibliotheksuche_abspielen = 238 #playlist abspielen y koordinate


x_suche = 780            # Songsuche x koordinate
y_suche = 30             # Songsuche y koordinate 
x_suche_löschen = 950    # Songsuche löschen x koordinate
y_suche_löschen = 30     # Songsuche löschen y koordinate

x_suche_abspielen = 1168 # song abspielen x koordinate
y_suche_abspielen = 175  # song abspielen y koordinate


while True:
    Answere1 = input("what du you want to youse bibliothek or search: ")
    if Answere1 == "bibliothek":
        playlist1 = input("What playlist you want to hear: ")
        pyperclip.copy(playlist1)
        pyautogui.click(x_spotify, y_spotify)
        pyautogui.sleep(20)
        pyautogui.click(x_Bibliotheksuche_löschen, y_Bibliotheksuche_löschen)
        pyautogui.click(x_Bibliotheksuche_, y_Bibliotheksuche_)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.sleep(2)
        pyautogui.click(x_Bibliotheksuche_abspielen, y_Bibliotheksuche_abspielen)




    elif Answere1 == "search":
        Song1 = input("What do you want to hear: ")
        pyperclip.copy(Song1)
        pyautogui.click(x_spotify, y_spotify)
        pyautogui.sleep(20)
        pyautogui.click(x_suche_löschen, y_suche_löschen)
        pyautogui.click(x_suche, y_suche)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("enter")
        pyautogui.sleep(2)
        pyautogui.click(x_suche_abspielen, y_suche_abspielen)
    else:
       print("Invalid input. Please enter 'bibliothek' or 'search'.")
