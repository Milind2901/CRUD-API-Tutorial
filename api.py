# Creating an API that enables to perfrom CRUD (Create,Read,Update,Delete) operations on a database 

from flask import Flask , jsonify , request  
# Jsonify converts to JSON format and Request helps us make http requests ( GET POST PUT DELETE )
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)            # initialises the web app and web app is called app , flask is main class 


# Creating Database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel.db"  # sets up database connection 

db = SQLAlchemy(app)              # defines db as  database handler and manager for the app 

class Destination(db.Model):      # making a database 
    
    # Creating Database Columns 
    
    id = db.Column(db.Integer,primary_key = True)   # id is a columnn which is integer and primary key for databse  
    destination = db.Column(db.String(50),nullable = False ) # string type - 50 characters long , can't be empty 
    country = db.Column(db.String(50),nullable = False )   # String type , acn't be empty 
    rating = db.Column(db.Float ,nullable = False )
    
    # Convert Data into JSON format 
    
    def to_dict(self):      # Converting model data to dictionary format for JSON 
        return{
            "id" : self.id,
            "destination" : self.destination,
            "country":self.country,
            "rating":self.rating 
        }
        
with app.app_context():       # Context manager to set up the db file makes flask app active 
    db.create_all()            # sets up the classes inherited from db.model and creates db schema 
    
# Creating Routes 


# https:/www.uri/ ( just an example of home uri)

@app.route("/")                   # homepage url , runs function home -> returns JSON 
def home():
    return jsonify({"messsage":"Welcome! to the travel API"})

# https:/www.uri/destinations  (getting destinations)

# Getting data from the Database ( data is received in JSON format )
@app.route("/destinations",methods=["GET"])     # building the API URI to get the destinations stored in database
def get_destinations():
    destinations = Destination.query.all()  #returns all the rows in database 
    return jsonify([destination.to_dict() for destination in destinations])
  
# https:/www.uri/destinations/2 ( getting a specific destination)

@app.route("/destinations/<int:destination_id>",methods=["GET"])   # get exact destination using destination_id
def get_destination(destination_id):
    destination = Destination.query.get(destination_id)     # Query and get the desired destination using specific destination id 
    if destination:
        return jsonify(destination.to_dict())    # if destionation is there send it in JSON format 
    else:
        return jsonify({"error":"Destination not found !"}),404   # if destination not found return this messagea and error code 
    
# POST 

# Sending data to the database ( data is sent in JSON format and then parsed to be extracted from JSON)


@app.route("/destinations",methods=["POST"]) 
def add_destinations():
    data = request.get_json()      # getting JSON format data  
    
    # Creating a new object mapping values from JSON data to the fields of new instance of Destination object created to push data to database 
    new_destination = Destination(destination = data["destination"],     # id will get formed automatically 
                                  country = data["country"],
                                  rating = data["rating"])
    
    db.session.add(new_destination) #taking the database tapping into current session and adding the object 
    db.session.commit()             # commiting session back to the database 
    
    return jsonify(new_destination.to_dict()),201 # returning the JSON of data added and a succes code message 

# PUT -> update 

@app.route("/destinations/<int:destination_id>",methods=["PUT"])  # update destination data by id 
def update_destinations(destination_id):
    
    data = request.get_json()   # get the JSON data to parse it 
    
    destination = Destination.query.get(destination_id)  # querying destination_id data from Destinantion db model    

    if destination:
        # tapping into the destination property of destination object and setting the destination property as the JSON we got from client 
        destination.destination = data.get("destination",destination.destination)  # data.get("key",default value) - fetches value according to the key and updates the property of data from db 
        destination.country = data.get("country",destination.country)
        destination.rating = data.get("rating",destination.rating)
        
        db.session.commit()    
    
        return jsonify(destination.to_dict())
    
    else:
        return jsonify({"error":"Destination not found !"}),404
    
    
# DELETE 

@app.route("/destinations/<int:destination_id>",methods=["DELETE"])
def delete_destination(destination_id):
    destination = Destination.query.get(destination_id)
    if destination:
        db.session.delete(destination)       # tap inot the current db session and detelte the queried destination id 
        db.session.commit()                     # commit the changes to the current session 
        
        return jsonify({"message":"Destination was deleted"})
    
    else :
        return jsonify({"error":"Destination not found !"}),404
    
    
    
  
    
if __name__ == "__main__":         # this tells that files are native not imported from somewhere
    app.run(debug=True)            # runs and refreshes the app again and again 