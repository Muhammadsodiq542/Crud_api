# Mahsulotlar CRUD API

## O'rnatish
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env      # va parolni to'ldiring

## Bazalar
    CREATE DATABASE shop_db;
    CREATE DATABASE shop_test_db;   -- faqat testlar uchun

## Ishga tushirish
    uvicorn app.main:app --reload

## Testlar
    pytest
