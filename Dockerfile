FROM php:8.3-apache

RUN docker-php-ext-install pdo pdo_mysql

WORKDIR /var/www/html

COPY index.html .
COPY style.css .
COPY app.js .
COPY api.php .
COPY assets ./assets

EXPOSE 80
