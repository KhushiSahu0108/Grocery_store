# dao = data access object
from connection import get_sql_connection

def get_all_products(connection) -> list[dict[str, str]]:
    """ Prints entire products data set along with units dataset"""

    mycursor = connection.cursor()

    query = ("SELECT products.product_id, products.product_name, products.uom_id, products.price_per_unit, uom.uom_name "
            "FROM products INNER JOIN uom ON products.uom_id = uom.uom_id;")

    mycursor.execute(query)

    responses = []
    for (product_id, product_name, uom_id, price_per_unit, uom_name) in mycursor:
        responses.append({
            'product_id' : product_id,
            'product_name' : product_name,
            'uom_id' : uom_id,
            'price_per_unit' : price_per_unit,
            'uom_name' : uom_name
        })

    return responses

def insert_new_product(connection, product: dict[str, str]):
    dataset = get_all_products(connection)

    if not any(queries.get('product_name') == product['product_name'] for queries in dataset):
        cursor = connection.cursor()

        query = ("INSERT INTO products"
                " (product_name, uom_id, price_per_unit)"
                " VALUES (%s, %s, %s);")
        
        data = (product['product_name'], product['uom_id'], product['price_per_unit'])
        cursor.execute(query, data)
        connection.commit()

        return cursor.lastrowid

def delete_product(connection, product_id):
    cursor = connection.cursor()
    query = ("DELETE FROM products WHERE product_id=" + str(product_id))
    cursor.execute(query)
    connection.commit()

def main():
    connection = get_sql_connection()

    print(insert_new_product(connection, {
        'product_name' : 'potato',
        'uom_id' : '1',
        'price_per_unit' : '10'
    }))

    delete_product(connection, 14);

    print(get_all_products(connection))

if __name__ == "__main__":
    main()