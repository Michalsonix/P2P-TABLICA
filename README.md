# P2P-TABLICA
tablica wiadomości z lokalnej sieci która działa bez centralnego serwera tylko po protokole P2P

tablica umożliwia rozmowy na publicznym czacie w sieci lokalnej
pozwala to na prosty czat między komputerami w sieci lokalnej

Aby poprawnie uruchomić tablice wymagany przynajmniej python w wersji 3.10 oraz biblioteki podane w  #requirements.txt
zaleca sie nie używanie oprogramowania które dodaje interfejsy sieciowe jako sieci wirtualne np radminVPN,Hamahi,Tailscale, może to zakłócić działanie programu

każda osoba identyfikuje sie komputerem czyli:
nazwa komputera@prywatny adres IP komputea

wiadomości są przechowywane na każdym z komputerów ponieważ protokół P2P jest skomplikowany jesli chodzi o przechowywanie wiadomości oraz ich wysyłanie, przez co zaleca sie nie rozmawiać na ważne tematy oraz wrażliwe dane!!

po uruchomieniu tablicy wystarczy wpisać localhost w przeglądarce lub 127.0.0.1:80 aby uruchomić panel do pisania wiadomości na tablicy

wiadomośći są wysyłane poprzez czysty tekst, bez hashowania, szyfrowania SSL/HTTPS i itp, nie zaleca sie używania tablicy do wrażliwych danych

ten program nie będzie już przezemnie rozwijany ponieważ protokół P2P jest strasznie toporny oraz nie przyszłościowy!
