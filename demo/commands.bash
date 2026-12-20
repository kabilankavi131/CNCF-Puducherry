Build the image : 

docker build -f Dockerfile.small -t flask-app:normal .

Run the container :

docker run -d --name flask-normal -p 8001:8000 flask-app:normal 

Check the image size :

docker images flask-app 

Inside the container, check the installed packages :

docker exec -it flask-normal sh