# INET 4031 Geometry Application
### What does the Geometry Calculator Application Do?
A simple Geometry Calculator built with Python and Flask. It calculates the following:
- ### Cylinder Volume
- ### Sphere Volume
For the Cylinder, the end user would enter the radius and height to calculate the volume; for the Sphere, the end user would enter the radius to calculate the volume.

### How are we doing this?
We are doing this using Docker containers, which bundle everything an app may need into an image, rather than manually installing Python, Flask, PHP, Apache, etc., each time.
What we did:
- Created a Docker file
- Build the image on Ubuntu Docker VM using Microsoft Visual Studio
- Ran the container with a port 5000 (why 5000? to avoid administrative privileges)
- Access the application on web browsers using the Docker VM IP address






