"""Model entitas aplikasi distribusi dan pengiriman barang."""
from dataclasses import dataclass

@dataclass
class Package:
    package_id: str
    description: str
    weight: float
    destination: str
    status: str
    customer_id: str

@dataclass
class Customer:
    customer_id: str
    name: str
    contact: str

@dataclass
class Courier:
    courier_id: str
    name: str
    service_area: str

@dataclass
class Shipment:
    shipment_id: str
    package_id: str
    courier_id: str
    date: str
    status: str

@dataclass
class Location:
    """Entitas wilayah yang menjadi simpul Graph."""
    location_id: str
    name: str

@dataclass
class HistoryEvent:
    timestamp: str
    status: str
    note: str
