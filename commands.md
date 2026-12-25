# Build the image :

    docker build -f Dockerfile.normal -t flask-app-normal .

# Run the container :

    docker run --name flask-normal -p 8081:8000 flask-app-normal

# Check the image size :

    docker images flask-app

# Inside the container, check the installed packages :

    docker exec -it flask-normal sh
