from flask import Flask, jsonify
import platform
import psutil
import os

APP = Flask(__name__)

# Informações da equipe
xintegrantes = "Anna Bosquilia Navarro e Victor Augusto Esmaniotto"

@APP.route("/")
def xhome():
    return "Servidor Flask ativo! Acesse /info ou /metricas."

@APP.route("/info")
def xinfo():
    return jsonify({
        "integrantes": xintegrantes
    })

@APP.route("/metricas")
def xmetricas():
    # Coleta das informações do sistema
    xpid = os.getpid()
    xcpv = psutil.cpu_percent()
    xmemoria = psutil.virtual_memory().used / 1024 ** 2  # MB
    xso = platform.platform()

    return jsonify({
        "nome": xintegrantes,
        "pid": xpid,
        "memoria_mb": round(xmemoria, 2),
        "uso_cpv": xcpv,
        "sistema_operacional": xso
    })

if __name__ == "__main__":
    APP.run(host="0.0.0.0", port=5000)
