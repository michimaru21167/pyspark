FROM node:18-bullseye

WORKDIR /app

RUN apt-get update && apt-get install -y \
    netcat \
    curl \
    iputils-ping \
    dnsutils \
    && rm -rf /var/lib/apt/lists/*

COPY package*.json ./

# ★ここが重要
ENV NODE_ENV=development

# devDependencies含める
RUN npm install --include=dev

COPY . .

EXPOSE 3000

CMD ["npm", "run", "dev"]
