frappe.ui.form.on("Airplane Ticket", {
    refresh: function(frm) {
        // Don't show on unsaved documents
        if (frm.is_new()) {
            return;
        }

        frm.add_custom_button(__("Assign Seat"), function () {
            let d = new frappe.ui.Dialog({
                title: __("Assign Seat"),
                fields: [
                    {
                        label: __("Seat"),
                        fieldname: "seat",
                        fieldtype: "Data",
                        reqd: 1
                    }
                ],
                primary_action_label: __("Assign"),
                primary_action(values) {
                    frm.set_value("seat", values.seat);
                    frm.save();
                    d.hide();
                }
            });

            d.show();
        });
    }
});