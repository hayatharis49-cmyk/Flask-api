---Flask Sales API--- 

A REST API built with Python and Flask that serves product data
and sales analytics from a superstore dataset.

---About---

This is my fourth Python project built while learning Python.
It combines Flask for building APIs with Pandas for data analytics,
serving real insights through clean REST endpoints.

---API Endpoints---

---General---
 Method  Endpoint   Description 
 GET       (/)      Welcome message 
 GET     (/about)   Developer info and skills 
 GET     (/<name>)  Personalized greeting by name 

---Products---
Method     Endpoint             Description 

 GET      (/products)           Get all products 
 GET     (/products/<id>)       Get one product 
 POST    (/products)            Add new product 
DELETE   (/products/<id>)       Delete a product 

---Sales Analytics---
 Method    Endpoint            Description 

 GET    (/sales/summary)      Total revenue, orders, avg order 
 GET    (/sales)              Revenue by product 
 GET    (/sales/breakdown)    Revenue by product and region 

---Testing---
 Method       Endpoint         Description 

 GET          (/crash)        Triggers 500 error for testing 

---What I learned building this---

- Building REST APIs with Flask
- HTTP methods GET, POST, DELETE
- Returning JSON responses with jsonify()
- URL parameters and query parameters
- Global error handlers for 404 and 500
- Connecting Pandas data analysis with Flask
- CRUD operations 
- Status codes 200, 201, 400, 404, 500

---How to run---

1. Install dependencies
2. pip install flask pandas
3. run the app 
4. Open browser or Postman

---How to test POST request---

Use Postman or curl:
curl -X POST http://127.0.0.1:5000/products \
     -H "Content-Type: application/json" \
     -d '{"id": 6, "name": "Headphones", "price": 299}


---Technologies used---

- Python 3
- Flask
- Pandas
- REST API design

---Author---

Haris — [GitHub](https://github.com/hayatharis49-cmyk)



