    cursor = connection.cursor()

        query = ("INSERT INTO products"
                " (product_name, uom_id, price_per_unit)"
                " VALUES (%s, %s, %s);")
        
        data = (product['product_name'], product['uom_id'], product['price_per_unit'])
        cursor.execute(query, data)
        connection.commit()

        return cursor.lastrowid