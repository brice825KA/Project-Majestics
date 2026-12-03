#! /usr/bin/bash

ls .venv
RETURN=$(echo $?)

if ((RETURN != 0)); then
    #Configure Virtual environnment
    python3 -m venv .venv
fi

pip list | grep fastapi
RETURN=$(echo $?)

if ((RETURN != 0)); then
    #install Fast Api and uvicorn
    python3 -m pip install fastapi
    pip install uvicorn
fi

cp main.py ApiMajestics
chmod +x ApiMajestics