import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data()
    chart = get_chart(data)
    report_summary = get_report_summary(data)

    return columns, data, None, chart, report_summary


def get_columns():
    return [
        {
            "label": "Airline",
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 250,
        },
        {
            "label": "Revenue",
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": 150,
        },
    ]


def get_data():
    data = []

    # Get all airlines (including those with no revenue)
    airlines = frappe.get_all("Airline", fields=["name"])

    for airline in airlines:
        revenue = 0

        # Get airplanes belonging to this airline
        airplanes = frappe.get_all(
            "Airplane",
            filters={"airline": airline.name},
            fields=["name"]
        )

        for airplane in airplanes:
            # Get flights for this airplane
            flights = frappe.get_all(
                "Airplane Flight",
                filters={"airplane": airplane.name},
                fields=["name"]
            )

            for flight in flights:
                # Get submitted tickets for this flight
                tickets = frappe.get_all(
                    "Airplane Ticket",
                    filters={
                        "flight": flight.name,
                        "docstatus": 1
                    },
                    fields=["total_amount"]
                )

                revenue += sum(ticket.total_amount for ticket in tickets)
                frappe.logger().info(f"Airline: {airline.name}, Airplane: {airplane.name}, Flight: {flight.name}, Revenue: {revenue}")

        data.append({
            "airline": airline.name,
            "revenue": revenue
        })

    return data


def get_chart(data):
    return {
        "data": {
            "labels": [d["airline"] for d in data],
            "datasets": [
                {
                    "values": [d["revenue"] for d in data]
                }
            ]
        },
        "type": "donut"
    }


def get_report_summary(data):
    total_revenue = sum(d["revenue"] for d in data)

    return [
        {
            "label": "Total Revenue",
            "value": total_revenue,
            "indicator": "Green",
            "datatype": "Currency"
        }
    ]