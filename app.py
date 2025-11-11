from flask import Flask, jsonify
import platform
import psutil
import os

APP = Flask(__name__)

# Informações fixas da equipe
xintegrantes = "Ana Navarro"  # coloque os nomes completos dos integrantes aqui

@APP.route("/info")
def xinfo():
    return jsonify({
        "integrantes": xintegrantes
    })

@APP.route("/metricas")
def xmetricas():
    # Obtém informações do sistema
    xpid = os.getpid()
    xcpu = psutil.cpu_percent()
    xmemoria = psutil.virtual_memory().used / 1024 ** 2  # MB
    xso = platform.platform()

    return jsonify({
        "pid": xpid,
        "uso_cpv": xcpu,
        "memoria_mb": round(xmemoria, 2),
        "sistema_operacional": xso
    })

if __name__ == "__main__":
    APP.run(host="0.0.0.0", port=5000)
