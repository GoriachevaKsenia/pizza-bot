FROM python:3.13-alpine
WORKDIR /app
COPY bot/ bot/
ENV DB_PATH=/data/bot.db
VOLUME /data
CMD ["python", "-u", "-m", "bot"]
