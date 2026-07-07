#!/usr/bin/env bash
set -o errexit

# 1. تثبيت المكتبات
pip install -r requirements.txt

# 2. تجميع ملفات الستاتيك (CSS/JS) لـ Django REST Framework
python manage.py collectstatic --no-input

# 3. عمل الهجرات لقاعدة البيانات على السيرفر
python manage.py migrate