**Vazifa: Department va Employee boshqaruv tizimi**

FastAPI, SQLAlchemy va Pydantic yordamida sodda REST API yarating.

Loyihada 2 ta jadval bo'lishi kerak:

**Department**

* id  
* name

**Employee**

* id  
* full\_name  
* position  
* salary  
* department\_id

Department va Employee o'rtasida **One-to-Many (1:N)** bog'lanish bo'lishi kerak.

Bitta Department tarkibida bir nechta Employee bo'lishi mumkin. Har bir Employee esa faqat bitta Department ga tegishli bo'ladi.

Misol:

IT Department

* Ali  
* Vali  
* Hasan

HR Department

* John  
* Jane

**SQLAlchemy talablari**

* Department va Employee modellari yarating.  
* Foreign Key dan foydalaning.  
* Relationship larni to'g'ri sozlang.

**Pydantic talablari**

Har bir model uchun alohida schema lar yarating:

* Create schema  
* Update schema  
* Response schema

**Department API**

Quyidagi apilarni yarating:

* Department yaratish  
* Barcha departmentlarni olish  
* Bitta departmentni ID bo'yicha olish  
* Department ma'lumotlarini yangilash  
* Departmentni o'chirish

**Employee API**

Quyidagi apiarni yarating:

* Employee yaratish  
* Barcha employee larni olish  
* Bitta employee ni ID bo'yicha olish  
* Employee ma'lumotlarini yangilash  
* Employee ni o'chirish

**Qo'shimcha talab**

Department ma'lumotlarini olish endpointida shu departmentga tegishli employee lar ham qaytishi kerak.

Misol:

{  
 "id": 1,  
 "name": "IT",  
 "employees": \[  
   {  
     "id": 1,  
     "full\_name": "Ali Valiyev",  
     "position": "Backend Developer",  
     "salary": 1500  
   },  
   {  
     "id": 2,  
     "full\_name": "Hasan Hasanov",  
     "position": "Frontend Developer",  
     "salary": 1400  
   }  
 \]  
}  
