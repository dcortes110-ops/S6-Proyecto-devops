# S6 Catalogo de Documentos (DevOps local)

Que resuelve: una sola version vigente por documento en http://localhost:8080

## Requisitos
Git, GitHub, VS Code, Docker Desktop con Compose, navegador.

## Instalacion
```
git clone <TU-REPO>
cd s6-proyecto-devops
cp .env.example .env
```
## Ejecucion
```
docker compose config
docker compose up -d --build
docker compose ps
```
Abrir http://localhost:8080

## Pruebas
```
curl http://localhost:8080/api/health
curl http://localhost:8080/api/documentos
docker compose logs frontend api
```
## Detencion
```
docker compose down
```
## Seguridad
Solo .env.example ficticio en el repo. .env real excluido por .gitignore.
