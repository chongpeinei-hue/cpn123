from sqlalchemy import create_engine, Column, Integer, String, Numeric, ForeignKey, Table, func
from sqlalchemy.orm import sessionmaker, declarative_base, relationship


# 1 - python translating to sql
# Ensure you have 'psycopg2' installed: pip install psycopg2
engine = create_engine('postgresql+psycopg2://postgres:qwe@localhost:5432/EcommerceDB', echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# 2 - Data delivery language

# M:N junction table
machine_mechanics = Table(
    'machine_mechanics', Base.metadata,
    Column('equipment_id', Integer, ForeignKey('heavy_equipment.equipment_id'), primary_key=True),
    Column('mechanic_id', Integer, ForeignKey('mechanics.mechanic_id'), primary_key=True),
)

class HeavyEquipment(Base):
    __tablename__ = 'heavy_equipment'
    equipment_id = Column(Integer, primary_key=True)
    machine_name = Column(String(100), nullable=False)
    machine_type = Column(String(50))
    # 1:N relationship
    maintenance_records = relationship("MaintenanceLog", back_populates="machine")
    # M:N relationship
    mechanics = relationship("Mechanic", secondary=machine_mechanics, back_populates="machines")

class Mechanic(Base):
    __tablename__ = 'mechanics'
    mechanic_id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    # M:N relationship
    machines = relationship("HeavyEquipment", secondary=machine_mechanics, back_populates="mechanics")

class MaintenanceLog(Base):
    __tablename__ = 'maintenance_logs'
    log_id = Column(Integer, primary_key=True)
    description = Column(String(200), nullable=False)
    cost = Column(Numeric(10, 2))
    equipment_id = Column(Integer, ForeignKey('heavy_equipment.equipment_id'))
    # Back-reference
    machine = relationship("HeavyEquipment", back_populates="maintenance_records")

## destroy all old tables
Base.metadata.drop_all(engine)

# create
Base.metadata.create_all(engine)

# 3 - DML
db = SessionLocal()

if db.query(HeavyEquipment).count() == 0:
    print("\n --- Inserting new Data --- ")

    # Parents
    excavator = HeavyEquipment(machine_name="CAT-320", machine_type="Excavator")
    bulldozer = HeavyEquipment(machine_name="Komatsu-D39", machine_type="Bulldozer")

    # Children
    log_1 = MaintenanceLog(description="Replaced hydraulic hose", cost=1500.00, machine=excavator)
    log_2 = MaintenanceLog(description="Routine oil change", cost=450.00, machine=excavator)
    log_3 = MaintenanceLog(description="Track adjustment", cost=800.00, machine=bulldozer)

    # M:N mechanics entities
    mutu = Mechanic(name="Mutu")
    ah_chong = Mechanic(name="Ah Chong")

    excavator.mechanics.extend([mutu, ah_chong]) # both work on it
    bulldozer.mechanics.append(mutu)           # only mutu

    db.add_all([excavator, bulldozer, log_1, log_2, log_3, mutu, ah_chong])
    db.commit()
    print("Data uploaded to PostgreSQL")

# 4 - DQL
print("\n--- INNER JOIN Results ---")
# Join HeavyEquipment and MaintenanceLog
results = db.query(HeavyEquipment.machine_name, MaintenanceLog.description, MaintenanceLog.cost).join(MaintenanceLog).all()
for name, desc, cost in results:
    print(f"{name:<15}|{desc:<25}| RM{cost}")

print("\n--- Machines with zero logs ---")
# IS NULL / OUTER JOIN
missing_log = db.query(HeavyEquipment.machine_name).outerjoin(MaintenanceLog).filter(MaintenanceLog.log_id.is_(None)).all()
for machine in missing_log:
    print(f"-{machine[0]} has zero logs.")

print("\n--- M:N Relationships ---")
# M:N querying
all_machines = db.query(HeavyEquipment).all()
for machine in all_machines:
    mechanic_names = [m.name for m in machine.mechanics]
    print(f"Machine: {machine.machine_name :<15} | Assigned Mechanics: {', '.join(mechanic_names)}")

print("\n--- Aggregations (SUM) ---")
# SUM cost per machine
total_costs = db.query(
    HeavyEquipment.machine_name,
    func.sum(MaintenanceLog.cost).label('total')
).join(MaintenanceLog).group_by(HeavyEquipment.machine_name).all()

for machine_name, total in total_costs:
    print(f"{machine_name} Total Maintenance Cost: RM {total:,.2f}")

print("\n--- Subqueries (Query inside Query) ---")
print("Find specific repairs that cost MORE than the average repair.\n")

# avg_repair_cost = db.query(func.avg(MaintenanceLog.cost)).scalar_subquery() # For SA 1.4+
# Using simpler scalar() approach compatible with wider versions:
avg_repair_cost_val = db.query(func.avg(MaintenanceLog.cost)).scalar()

expensive_logs = db.query(
    HeavyEquipment.machine_name,
    MaintenanceLog.description,
    MaintenanceLog.cost
).join(MaintenanceLog).filter(
    MaintenanceLog.cost > avg_repair_cost_val
).all()

for name, desc, cost in expensive_logs:
    print(f"EXPENSIVE REPAIR DETECTED: {name} - {desc} (RM {cost:,.2f})")

db.close()

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, Integer, String, Numeric, ForeignKey, Table, func
from sqlalchemy.orm import sessionmaker, declarative_base, relationship
#Load environment variable from .env file:
load_dotenv()

#PostgreSQL connection details:
db_user = os.getenv("DB_USER")
db_pass =  os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")

# Database URL:

DATABASE_URL = f"postgresql+psychog2://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}"

engine = create_engine('postgresql+psycopg2://postgres:qwe@localhost:5432/EcommerceDB', echo=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

#API 

print("\n-- Connecting to fake API")
weather_api_key = os.getenv("Sarawak_WEATHER_API")

#safety check 
if not weather_api_key:
    print("Error, the key is missing")
else:
    masked_key = f"{weather_api_key[:10]}...{weather_api_key[-4:]}"
    print(f"Its unlocked.API key{masked_key}")
