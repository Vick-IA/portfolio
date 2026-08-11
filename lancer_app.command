#!/bin/bash
# Lance le portfolio : active l'environnement virtuel, initialise la base
# et le mot de passe admin si besoin, puis démarre le serveur local et
# ouvre le navigateur automatiquement.
cd "$(dirname "$0")"

if [ ! -d "venv" ]; then
    echo "Première installation : création de l'environnement..."
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip -q
    pip install -r requirements.txt -q
else
    source venv/bin/activate
fi

export FLASK_APP=run.py

if [ ! -d "migrations" ]; then
    flask db init
    flask db migrate -m "Initial"
fi
flask db upgrade

if [ ! -f "instance/admin_password.txt" ]; then
    echo ""
    echo "Aucun mot de passe admin défini — configurons-le maintenant."
    python3 creer_mot_de_passe_admin.py
fi

echo "Démarrage de l'application..."
( sleep 2 && open "http://127.0.0.1:5002" ) &

python3 run.py
