FROM node:18-alpine
WORKDIR /app

# Manually install express so the app can run
RUN npm install express

COPY app.js .
EXPOSE 3000
CMD ["node", "app.js"]