from flask import Flask, jsonify, request
import os
app = Flask(__name__)
DOCUMENTOS = [
  {"id":1,"titulo":"Procedimiento de archivo y versiones","categoria":"Administrativo","version":"v3.0","responsable":"Unidad Administrativa","actualizado":"2026-11-20","estado":"Vigente"},
  {"id":2,"titulo":"Instructivo de rendicion de gastos","categoria":"Finanzas","version":"v2.1","responsable":"Finanzas","actualizado":"2026-11-18","estado":"Vigente"},
  {"id":3,"titulo":"Protocolo de ingreso de personal","categoria":"Recursos Humanos","version":"v1.4","responsable":"RR.HH.","actualizado":"2026-11-15","estado":"Vigente"},
  {"id":4,"titulo":"Guia de respaldo de documentos","categoria":"Operaciones","version":"v2.0","responsable":"Operaciones","actualizado":"2026-11-22","estado":"Vigente"},
  {"id":5,"titulo":"Formato de solicitud de documentos","categoria":"Administrativo","version":"v1.2","responsable":"Unidad Administrativa","actualizado":"2026-11-10","estado":"En revision"},
]
@app.get("/health")
def health():
    return jsonify({"status":"ok","servicio":"api-documentos","version":"1.0"})
@app.get("/api/documentos")
def documentos():
    cat = request.args.get("categoria")
    datos = [d for d in DOCUMENTOS if not cat or d["categoria"]==cat]
    return jsonify({"total":len(datos),"categoria":cat or "Todas","documentos":datos})
if __name__=="__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("API_PORT","5000")))
