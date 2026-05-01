FROM node:18-bullseye

WORKDIR /app

RUN apt-get update && apt-get install -y \
    netcat \
    curl \
    iputils-ping \
    dnsutils \
    && rm -rf /var/lib/apt/lists/*

# =========================
# LANGUAGE
# =========================
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV JAVA_TOOL_OPTIONS="-Dfile.encoding=UTF-8"
ENV PYTHONIOENCODING=utf-8

COPY package*.json ./

# ★ここが重要
ENV NODE_ENV=development

# devDependencies含める
RUN npm install --include=dev

COPY . .

EXPOSE 3000

CMD ["npm", "run", "dev"]
