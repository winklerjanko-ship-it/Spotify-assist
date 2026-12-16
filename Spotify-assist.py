print("Welcome to the Beatsearch")
import subprocess
import time
import pyautogui
import pyperclip


x_spotify = 1570 # spotify icon x koordinate
y_spotify = 265  # spotify icon y koordinate


x_Bibliotheksuche_ = 35           # Playlist Suche x koordinate
y_Bibliotheksuche_ = 180          # Playlist Suche y koordinate
x_Bibliotheksuche_löschen = 187   # Playlist Suche löschen x koordinate
y_Bibliotheksuche_löschen = 190   # Playlist Suche löschen y koordinate

x_Bibliotheksuche_abspielen = 49  #playlist abspielen x koordinate
y_Bibliotheksuche_abspielen = 238 #playlist abspielen y koordinate

x_Playlistöffnen = 115  # Playlist öffnen x koordinate
y_Playlistöffnen = 225  # Playlist öffnen y koordinate

x_suche = 780            # Songsuche x koordinate
y_suche = 30             # Songsuche y koordinate 
x_suche_löschen = 950    # Songsuche löschen x koordinate
y_suche_löschen = 30     # Songsuche löschen y koordinate

x_suche_abspielen = 1168 # song abspielen x koordinate
y_suche_abspielen = 175  # song abspielen y koordinate

x_suche_songeinstellungen = 1080 #song einstellungen x koordinate
y_suche_songeinstellungen = 173  #song einstellungen y koodinate

x_inPlaylistsuche = 940  # In Playlist Suche x koordinate
y_inPlaylistsuche = 380  # In Playlist Suche y koordinate

x_inLieblingssongsuche = 1035  # In Lieblingssongs Suche x koordinate
y_inLieblingssongsuche = 380  # In Lieblingssongs Suche y koordinate


x_inPlaylistsuche_abspielen = 348  # In Playlist Suche x koordinate
y_inPlaylistsuche_abspielen = 555  # In Playlist Suche y koordinate

x_inPlaylist_songeinstellungen = 1193 # In playlist song einstellungen x koordinate
y_inPlaylist_songeinstellungen = 553  # In playlist song einstellungen y koordinate




   

def spotify_bibliothek(playlist1):
    pyperclip.copy(playlist1)
    pyautogui.click(x_spotify, y_spotify)
    pyautogui.sleep(2)
    pyautogui.click(x_Bibliotheksuche_löschen, y_Bibliotheksuche_löschen)
    pyautogui.click(x_Bibliotheksuche_, y_Bibliotheksuche_)
    pyautogui.sleep(1)
    pyautogui.hotkey("ctrl", "v")
    pyautogui.sleep(2)
#hilfe von ki

def spotify_playlist_exactsong(playlist1, playlistsong1):
    spotify_bibliothek(playlist1)
    pyautogui.click(x_Playlistöffnen, y_Playlistöffnen)
    pyautogui.sleep(2)
    pyperclip.copy(playlistsong1)

def spotify_search(Song1):
     pyperclip.copy(Song1)
     pyautogui.click(x_spotify, y_spotify)
     pyautogui.sleep(2)
     pyautogui.click(x_suche_löschen, y_suche_löschen)
     pyautogui.sleep(1)
     pyautogui.click(x_suche, y_suche)
     pyautogui.hotkey("ctrl", "v")
     pyautogui.press("enter")
     pyautogui.sleep(5)


def spotify_is_running():
    result = subprocess.run(
        ["tasklist", "/FI", "IMAGENAME eq Spotify.exe"],
        capture_output=True,
        check=True,
    )
    return b"Spotify.exe" in result.stdout



if not spotify_is_running():
    print("Spotify is not running. Opening Spotify...")
    subprocess.Popen([
        "explorer.exe",
        r"shell:AppsFolder\SpotifyAB.SpotifyMusic_zpdnekdrzrea0!Spotify",
    ])
    for _ in range(20):
        if spotify_is_running():
            pyautogui.sleep(3)
            pyautogui.click(x_spotify, y_spotify)
            pyautogui.sleep(27)
            break
        time.sleep(3)
    else:
        raise RuntimeError("Spotify did not start. Please open Spotify and try again.")
#hilfe von ki

while True:
    Answere1 = input("what du you want to youse bibliothek or search: ")
    if Answere1 == "bibliothek":
       playlist1 = input("What playlist you want to hear: ")
       Playlist2 = input("Do you want to her a special song from the playlist (y/n): ")
       if Playlist2 == "n":
          spotify_bibliothek(playlist1)
          pyautogui.click(x_Bibliotheksuche_abspielen, y_Bibliotheksuche_abspielen)
          break

     
       elif Playlist2 == "y":
            playlistsong1 = input("Which song do you want to hear: ")
            playlist_waitingqueue = input("Do you want to add the song to the queue (y/n): ")
            if playlist_waitingqueue == "n":
                if playlist1.strip().casefold() in ("lieblingssongs", "liked songs"):
                   spotify_playlist_exactsong(playlist1, playlistsong1)
                   pyautogui.click(x_inLieblingssongsuche, y_inLieblingssongsuche)
                   pyautogui.hotkey("ctrl", "v")
                   pyautogui.sleep(2)
                   pyautogui.click(x_inPlaylistsuche_abspielen, y_inPlaylistsuche_abspielen)
                   break

                else:
                    spotify_playlist_exactsong(playlist1, playlistsong1)
                    pyautogui.sleep(2)
                    pyautogui.click(x_inPlaylistsuche, y_inPlaylistsuche)
                    pyautogui.click(x_inPlaylistsuche, y_inPlaylistsuche)
                    pyautogui.hotkey("ctrl", "v")
                    pyautogui.sleep(2)
                    pyautogui.click(x_inPlaylistsuche_abspielen, y_inPlaylistsuche_abspielen)
                    break

            elif playlist_waitingqueue == "y":
                if playlist1.strip().casefold() in ("lieblingssongs", "liked songs"):
                   spotify_playlist_exactsong(playlist1, playlistsong1)
                   pyautogui.click(x_inLieblingssongsuche, y_inLieblingssongsuche)
                   pyautogui.hotkey("ctrl", "v")
                   pyautogui.sleep(2)
                   pyautogui.click(x_inPlaylist_songeinstellungen, y_inPlaylist_songeinstellungen)
                   pyautogui.sleep(2)
                   pyautogui.press("q")
                   break

                else:
                    spotify_playlist_exactsong(playlist1, playlistsong1)
                    pyautogui.sleep(2)
                    pyautogui.click(x_inPlaylistsuche, y_inPlaylistsuche)
                    pyautogui.click(x_inPlaylistsuche, y_inPlaylistsuche)
                    pyautogui.hotkey("ctrl", "v")
                    pyautogui.sleep(2)
                    pyautogui.click(x_inPlaylist_songeinstellungen, y_inPlaylist_songeinstellungen)
                    pyautogui.sleep(2)
                    pyautogui.press("q")
                    break


       else:
            print("Invalid input. Please enter 'y' or 'n'.")



    elif Answere1 == "search":
        search_type = input("do you want to search for a song or a playlist or an artist: ")
        if search_type == "song":
           Song1 = input("Which song do you want to hear: ")
           Search_warteschlange = input("Do you want to add the song to the queue (y/n): ")
           if Search_warteschlange == "n":
              spotify_search(Song1)
              pyautogui.click(x_suche_abspielen, y_suche_abspielen)
              break
        
           elif Search_warteschlange == "y":
               spotify_search(Song1)
               pyautogui.click(x_suche_songeinstellungen, y_suche_songeinstellungen)
               pyautogui.sleep(2)
               pyautogui.press("q")
               break

           else:
                print("invalid input.please enter 'y' or 'n'.")


        elif search_type == "playlist" or search_type == "artist":
             playlist1 = input("What do you want to hear: ")
             spotify_search(playlist1)
             pyautogui.click(x_suche_abspielen, y_suche_abspielen)
             break


        else:
            print("Invalid input. Please enter 'song', 'playlist', or 'artist'.")
            
    else:
        print("Invalid input. Please enter 'bibliothek' or 'search'.")
