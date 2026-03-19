from pydantic import BaseModel


class Location(BaseModel):
    address: str
    country: str
    latitude: float
    longitude: float

class Availability(BaseModel):
    day_range: str
    time_range: list

class Items(BaseModel):
    item_name: str
    item_img: str
    price: float
    description: str

class Menu(BaseModel):
    category: str
    items: list[Items]

class Product(BaseModel):
    restaurant_name: str
    phone_number: str
    product_category: list[str]
    img: str
    location: Location
    currency: str
    delivery_time: str
    rating: NoneType
    availability: list[Availability]
    deliverable_distance: str
    menu: list[Menu]