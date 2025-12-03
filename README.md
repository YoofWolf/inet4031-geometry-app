# INET 4031 Geometry Application
### What does the Geometry Calculator Application Do?
A simple Geometry Calculator built with Python and Flask. Where it calculcate the following:
- ### Cylinder Volume
- ### Sphere Volume
Where the end user would enter the radius and height for the Cylinder volume. For the Sphere, the end user would enter the radius to calculate the volume.

### How are we doing this?
We are doing this using Docker cotainers. Where Docker would bundle everything that a app may need into a image. Instead of mannually install each time like python, Flask, PHP, Apache, etc.
What we did:
- Created a docker file
- Build the image on Ubuntu Docker VM using Microsoft Visual Studio
- Ran the container with a port 5000 (why 5000? to Avoid administrative priviliges)
- Access the application on web browers using the Docker VM IP address




