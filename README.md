# APIPRESUI

For the [APIPRESUI project (Analyse Participative et Interdisciplinaire d’un chat de Prévention du Suicide)](https://anr.fr/Projet-ANR-23-SSRP-0004), coordinated by Gudrun Ledegen, a large corpus of chats was gathered. 
To make it usable and accessible, we created a script taking files in docx and returning files in csv with the same information, working using mainly regex.

The input goes into the `DATA` folder, the output in generated in the `CSV` folder. 

# CSV files

They are named after the input files, changing only the extension.
The output files contain five columns: 
* `Speaker`, str. either "Chat-accueil", which is the person answering the chat ; "Appelant", the caller ; or "Metadata"
* `Text`, str. For "Chat-accueil" and "Appelant", it's the message the person is sending. For "Metadata", it's "[Time-the-message-above-was-send] -> [Time-the-message-above-was-answered]", to represent the pause between messages. 
* `Begin`, int, timecode of begining of annotation on ELAN software. Always starts at 0.
* `Duree`, int, duration of annotation for ELAN software. Is calculated with the timecodes displayed in the docx file, in miliseconds, where the time of the answer is substracted to the time of the message in place. 
* `Caracteres_Par_Seconde`, float, number of caracters written per second between the message on the same line and the next one. 

 In case something happens when the script is running, the error and the file's name are written in log.txt.
 
 # How To use
 
 After installing python and cd in the right folder, you can pip install the requirements `pip install -r requirements.txt`, and launch the script `python Apipresui.py`. Feel free to adapt to your own corpuses, the code is free to use and adapt.
 