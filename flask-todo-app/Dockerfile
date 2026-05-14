# Step 1: Use Python base image
FROM python:3.9-slim

# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Install Flask directly
RUN pip install flask

# Step 4: Copy the app.py file into the container
COPY app.py .

# Step 5: Expose the port Flask runs on
EXPOSE 5000

# Step 6: Command to run the application
CMD ["python", "app.py"]