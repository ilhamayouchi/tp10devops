FROM node:22-alpine
WORKDIR /app
COPY package.json .
RUN npm install --omit=dev --no-audit --no-fund
COPY server.js index.html ./
EXPOSE 80
CMD ["node", "server.js"]
