from .extensions import db # Import the database instance from extensions

# Association table linking service tickets and mechanics (many-to-many)
service_mechanic = db.Table('service_mechanic',
    # Service ticket ID, foreign key, required
    db.Column('service_ticket_id', db.Integer, db.ForeignKey('service_ticket.id'), nullable=False),
    # Mechanic ID, foreign key, required
    db.Column('mechanic_id', db.Integer, db.ForeignKey('mechanic.id'), nullable=False)
)

# Association table linking service tickets and inventory parts (many-to-many)
service_inventory = db.Table('service_inventory',
    # Service ticket ID, foreign key, required
    db.Column('service_ticket_id', db.Integer, db.ForeignKey('service_ticket.id'), nullable=False),
    # Inventory ID, foreign key, required
    db.Column('inventory_id', db.Integer, db.ForeignKey('inventory.id'), nullable=False)
)


# Customer model (table)
class Customer(db.Model):
    __tablename__ = 'customer'   
    
    id = db.Column(db.Integer, primary_key=True)   
    name = db.Column(db.String(100), nullable=False)   
    email = db.Column(db.String(100), unique=True, nullable=False)   
    password = db.Column(db.String(255), nullable=False)   
    address = db.Column(db.String(200), nullable=False)   
    phone = db.Column(db.String(20), nullable=False)   
    # Customer-to-service tickets relationship (one-to-many)
    service_tickets = db.relationship('ServiceTicket', backref='customer')

# Mechanic model (table)
class Mechanic(db.Model):
    __tablename__ = 'mechanic'   
    
    id = db.Column(db.Integer, primary_key=True)   
    name = db.Column(db.String(100), nullable=False)   
    email = db.Column(db.String(120), nullable=False)   
    password = db.Column(db.String(255), nullable=False)   
    address = db.Column(db.String(200), nullable=False)  
    phone = db.Column(db.String(20), nullable=False)   
    specialty = db.Column(db.String(100), nullable=False)   
    salary = db.Column(db.Float, nullable=False)   
    # Many-to-many relationship between mechanics and service tickets
    service_tickets = db.relationship('ServiceTicket', secondary=service_mechanic, back_populates='mechanics')

# ServiceTicket model (table)
class ServiceTicket(db.Model):
    __tablename__ = 'service_ticket'   
    
    id = db.Column(db.Integer, primary_key=True)   
    description = db.Column(db.String(255), nullable=False)  
    vin = db.Column(db.String(17), nullable=False)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'), nullable=False)   
    # Many-to-many: mechanics and service tickets
    mechanics = db.relationship('Mechanic', secondary=service_mechanic, back_populates='service_tickets')
    # Many-to-many: parts (inventory) and service tickets
    parts = db.relationship('Inventory', secondary=service_inventory, back_populates='tickets')

# Inventory model (table)
class Inventory(db.Model):
    __tablename__ = 'inventory'   
    
    id = db.Column(db.Integer, primary_key=True)   
    name = db.Column(db.String(100), nullable=False)   
    sku = db.Column(db.String(50), unique=True, nullable=False)   
    description = db.Column(db.String(255), nullable=True)   
    price = db.Column(db.Float, nullable=False)   
    # Many-to-many: parts linked to service tickets
    tickets = db.relationship('ServiceTicket', secondary=service_inventory, back_populates='parts')