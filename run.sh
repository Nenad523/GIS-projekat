docker compose up -d
source venv/bin/activate
python app.py

# Zatim otvori http://localhost:5000 za aplikaciju, a http://localhost:5050 za pgAdmin. 
# Na kraju rada ugasi Flask sa CTRL+C, a bazu sa docker compose stop. 
# Podaci ostaju sačuvani i kad je ugasiš.