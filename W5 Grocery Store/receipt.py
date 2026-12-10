# Enhancement: The receipt includes a return date 30 days after purchase at 9:00 pm.
import csv
import datetime


def read_dictionary(filename, key_column_index):
    s_dictionary = {}

    with open(filename, 'rt') as csvfile:
        csvreader = csv.reader(csvfile, delimiter=",")
        next(csvreader)

        for row in csvreader:
            key_value = row[key_column_index]
            s_dictionary[key_value] = row

    return s_dictionary


def main():
    try:
        PRODUCT_NUM_INDEX = 0
        products_dict = read_dictionary("products.csv", PRODUCT_NUM_INDEX)

        total_items = 0
        subtotal = 0

        with open("request.csv", "rt") as request_file:
            request_reader = csv.reader(request_file)
            next(request_reader)

            print("Inkom Emporium")
            print()

            for row in request_reader:
                product_number = row[0]
                product_info = products_dict[product_number]

                quantity = int(row[1])
                product_name = product_info[1]
                price = float(product_info[2])

                product_total = quantity * price

                print(f"{product_name}: {quantity} @ {price:.2f}")

                total_items += quantity
                subtotal += product_total

            purchase_date = datetime.datetime.now()
            return_date = purchase_date + datetime.timedelta(days=30)
            return_date = return_date.replace(hour=21, minute=0, second=0)

            sales_tax = subtotal * 0.06
            total = subtotal + sales_tax

            print()
            print(f"Number of Items: {total_items}")
            print(f"Subtotal: {subtotal:.2f}")
            print(f"Sales Tax: {sales_tax:.2f}")
            print(f"Total: {total:.2f}")
            print()
            print("Thank you for shopping at Inkom Emporium!")
            print(datetime.datetime.now().strftime("%a %b %d %H:%M:%S %Y"))
            print(f"Return by: {return_date.strftime('%B %d, %Y %I:%M %p')}")

    except FileNotFoundError as error:
        print("Error: missing file")
        print(error)

    except PermissionError as error:
        print("Error: permission denied")
        print(error)

    except KeyError as error:
        print("Error: unknown product ID")
        print(error)


if __name__ == "__main__":
    main()