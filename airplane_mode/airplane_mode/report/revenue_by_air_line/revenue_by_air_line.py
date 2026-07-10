import frappe
from frappe.utils import flt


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

    airlines = frappe.get_all("Airline", fields=["name"], order_by="name")

    for airline in airlines:
        revenue = 0

        airplanes = frappe.get_all(
            "Airplane",
            filters={"airline": airline.name},
            fields=["name"]
        )

        for airplane in airplanes:

            tickets = frappe.get_all(
                "Airplane Ticket",
                filters={
                    "flight": airplane.name,
                    "docstatus": 1
                },
                fields=["total_amount"]
            )

            revenue += sum(
                flt(ticket.total_amount) for ticket in tickets
            )

        data.append({
            "airline": airline.name,
            "revenue": revenue
        })

    return data

def get_chart(data):
    chart_rows = [row for row in data if flt(row.get("revenue") or 0) > 0]
    if not chart_rows:
        chart_rows = data

    return {
        "data": {
            "labels": [row["airline"] for row in chart_rows],
            "datasets": [
                {
                    "name": "Revenue",
                    "values": [flt(row.get("revenue") or 0) for row in chart_rows],
                }
            ],
        },
        "type": "donut",
    }


def get_report_summary(data):
    total_revenue = sum(flt(d.get("revenue") or 0) for d in data)

    return [
        {
            "label": "Total Revenue",
            "value": total_revenue,
            "indicator": "Green",
            "datatype": "Currency",
        }
    ]