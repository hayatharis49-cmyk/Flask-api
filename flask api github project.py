# Flask API
# A REST API built with Flask
# that serves product data and
# superstore sales analytics
# powered by Pandas




from flask import Flask, jsonify, request
import pandas as pd

# create the Flask application
app = Flask(__name__)

# load superstore dataset once when the app starts
df = pd.read_csv("superstore_data.csv")

products = [
    {"id": 1, "name": "Laptop", "price": 999},
    {"id": 2, "name": "Phone", "price": 699},
    {"id": 3, "name": "Tablet", "price": 499},
    {"id": 4, "name": "wire", "price": 599},
    {"id": 5, "name": "mouse", "price": 799}
]



# these routes provide basic information about the API
@app.route("/")
def home():
    # welcome message for anyone visiting the root URL
    return jsonify({"message": "welcome to the world"})


@app.route("/about")
def about():
    # returns developer info and skills
    return jsonify({"name":"jhon",
                    "skills":  ["Python", "SQL", "Power BI", "Excel"],
                    "github link": "your link"})


@app.route("/<name>")

# returns a personalized greeting using the name from the URL
    # example: /jhon → {"welcome": "jhon"}
def greet(name):
    return jsonify({"welcome":name})




#  CRUD 
# full Create Read Update Delete for products

@app.route("/products",methods=["GET"])
def get_products():
      # returns all products in the list
    global products
    return jsonify({"5 products":products})

@app.route("/products/<int:id>",methods=["GET"])
def one_product(id):
    # returns a single product by id
    # returns 404 if product doesnt exist
    product=next((p for p in products if p["id"]== id),None)
    if not product:
        return jsonify({"error":"id not found"}),404
    return jsonify({"product":product})

@app.route("/products",methods=["POST"])
def add_product():
    # adds a new product to the list
    global products
    data=request.get_json()
    if not data:
        return jsonify({"error":"need json file"}),400
    products.append(data)
    return jsonify({"message":"product added successfully",
                    "product": products}),201


@app.route("/products/<int:id>",methods=["DELETE"])
def delete_product(id):
      # deletes a product by id using list comprehension
    # returns 404 if product doesnt exist
    global products

    product=next((p for p in products if p["id"]==id),None)
    if not product:
        return jsonify({"error":"id not found"}),404
    products=[p for p in products if p["id"]!= id]
    return jsonify({"message": f"product {id} deleted successfully"})

# Flask with pandas
@app.route("/sales/summary",methods=["GET"])
def get_sales_summary():
    # returns high level sales overview
    # total revenue is calculated from unit_price * quantity
    # avg_order is the mean revenue per order
    return jsonify({"total_revenue": float((df["unit_price"]*df["quantity"]).sum()),
                    "orders":int(df["order_id"].count()),
                    "avg_order":round(float(df["revenue"].mean()),2)})
@app.route("/sales",methods=["GET"])
def get_sales_product():
    # returns total revenue grouped by product
    # reset_index() converts groupby result back to DataFrame
    # to_dict() converts it to JSON friendly format
    sales_by_product= df.groupby("product")["revenue"].sum().reset_index()
    result=sales_by_product.to_dict(orient="records")
    return jsonify(result)

@app.route("/sales/",methods=["GET"])
def top_sales():
    # revenue broken down by both product and region

    top_performing_by_product_region=df.groupby(["product","region"])["revenue"].sum().reset_index()
    result=top_performing_by_product_region.to_dict(orient="records")
    return jsonify(result)


#  Error handlers 

@app.errorhandler(404)
def notfound_error(error):
    # triggered when a route doesnt exist
    return jsonify({"error":"file not found"}),404

@app.errorhandler(500)
def server_error(error):
     # triggered when something crashes inside a route
    return jsonify({"error":"internal server error"}),500

@app.route("/crash")
def crash():
     # test route to manually trigger a 500 error
    x= 1/0 
    return jsonify({"x":x})

if __name__ == "__main__":
    # debug=True enables auto-reload and detailed errors
    # not debug=True in production
    app.run(debug=True)