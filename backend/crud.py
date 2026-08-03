from sqlalchemy.orm import Session
import models
import schemas


def create_product(db: Session, product: schemas.ProductCreate):
    new_product = models.Product(
        name=product.name,
        category=product.category,
        price=product.price,
        quantity=product.quantity,
        supplier=product.supplier
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product
def get_products(db: Session):
    return db.query(models.Product).all()
def get_product_by_id(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()
def update_product(db: Session, product_id: int, product: schemas.ProductCreate):

    db_product = db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

    if db_product is None:
        return None

    db_product.name = product.name
    db_product.category = product.category
    db_product.price = product.price
    db_product.quantity = product.quantity
    db_product.supplier = product.supplier

    db.commit()
    db.refresh(db_product)

    return db_product
def delete_product(db: Session, product_id: int):

    db_product = db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

    if db_product is None:
        return None

    db.delete(db_product)
    db.commit()

    return db_product