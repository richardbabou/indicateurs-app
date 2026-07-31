# Définition du nom de l'image Docker
IMAGE_NAME := "indicateur-app"
PORT:= "8501"

# Commande par défaut (affiche l'aide)
default:
    @just --list

# Construire l'image Docker 
 build:
     docker build -t {{IMAGE_NAME}} .

# Lancer le conteneur Docker en local
run:
    docker run -p {{PORT}}:8501 --name {{IMAGE_NAME}}-container --run {{IMAGE_NAME}}

# Stopper le conteneur s'il tourne
stop:
    -docker stop {{IMAGE_NAME}}-container

# Nettoyer les images inutilisées
clean:
    docker system prune -f


