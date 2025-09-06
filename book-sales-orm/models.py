import json

import sqlalchemy as sq
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Sale(Base):
    __tablename__ = 'sale'

    id = sq.Column(sq.Integer, primary_key=True)
    price = sq.Column(sq.DECIMAL(8, 2), nullable=False)
    date_sale = sq.Column(sq.DATE, nullable=False)
    id_stock = sq.Column(sq.Integer, sq.ForeignKey("stock.id"), nullable=False)
    count = sq.Column(sq.Integer, nullable=False)

    stock = relationship("Stock", back_populates="sale")

    def __str__(self):
        return f"Sale {self.id}: ({self.price}, {self.date_sale}, {self.id_stock}, {self.count})"


class Stock(Base):
    __tablename__ = 'stock'

    id = sq.Column(sq.Integer, primary_key=True)
    id_book = sq.Column(sq.Integer, sq.ForeignKey('book.id'), nullable=False)
    id_shop = sq.Column(sq.Integer, sq.ForeignKey('shop.id'), nullable=False)
    count = sq.Column(sq.Integer, nullable=False)

    book = relationship("Book", back_populates="stock")
    shop = relationship("Shop", back_populates="stock")
    sale = relationship("Sale", back_populates="stock")

    def __str__(self):
        return f"Stock {self.id}: ({self.id_book}, {self.id_shop}, {self.count})"


class Book(Base):
    __tablename__ = 'book'

    id = sq.Column(sq.Integer, primary_key=True)
    title = sq.Column(sq.String(length=40), nullable=False)
    id_publisher = sq.Column(sq.Integer, sq.ForeignKey('publisher.id'), nullable=False)

    publisher = relationship("Publisher", back_populates="book")
    stock = relationship("Stock", back_populates="book")

    def __str__(self):
        return f"Book {self.id}: ({self.title}, {self.id_publisher})"


class Shop(Base):
    __tablename__ = 'shop'

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=40), nullable=False)

    stock = relationship("Stock", back_populates="shop")

    def __str__(self):
        return f"Shop {self.id}: {self.name}"


class Publisher(Base):
    __tablename__ = 'publisher'

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=40), nullable=False)

    book = relationship("Book", back_populates="publisher")

    def __str__(self):
        return f"Publisher {self.id}: {self.name}"


def create_tables(engine):
    '''Create table'''
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

def add_data(engine, session, filename: str):
    '''Add data to table from json file'''
    with open(filename, 'r') as f:
        data = json.load(f)

    for r in data:
        model = r['model']
        pk = r['pk']
        fields = r['fields']

        if model == 'publisher':
            name = fields['name']
            publisher = Publisher(id = pk,
                                  name = name)
            session.add(publisher)

        elif model == 'book':
            title = fields['title']
            id_publisher = fields['id_publisher']

            book = Book(id=pk,
                        title=title,
                        id_publisher=id_publisher)
            session.add(book)

        elif model == 'shop':
            name = fields['name']

            shop = Shop(name=name,
                        id=pk)
            session.add(shop)

        elif model == 'stock':
            id_shop = fields['id_shop']
            id_book = fields['id_book']
            count = fields['count']

            stock = Stock(id=pk,
                          id_shop=id_shop,
                          id_book=id_book,
                          count=count)
            session.add(stock)

        elif model == "sale":
            price = fields['price']
            date_sale = fields['date_sale']
            count = fields['count']
            id_stock = fields['id_stock']

            sale = Sale(id=pk,
                        price=price,
                        date_sale=date_sale,
                        count=count,
                        id_stock=id_stock)
            session.add(sale)

    session.commit()

def get_publisher_info(engine, session, publisher_id=None, publisher_name=None):
    '''Get book position by publisher_name or publisher_id'''
    q = (
        session.query(Book.title, Shop.name, Sale.price, Sale.date_sale)
        .select_from(Book)
        .join(Book.publisher)
        .join(Book.stock)
        .join(Stock.shop)
        .join(Stock.sale)
        .filter(Book.id_publisher == publisher_id if publisher_id
                else Publisher.name == publisher_name)
        .all()
    )
    resp = ""
    for row in q:
        resp += f"{row[0]} | {row[1]}  | {row[2]} | {row[3]}\n"

    return resp