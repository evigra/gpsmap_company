/** @odoo-module **/

import { Component, xml } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { session } from "@web/session";

class ActiveCustomer extends Component {
    static template = xml`
        <li class="o_active_customer">
            <span class="d-flex align-items-center h-100 px-2 text-white">
                <i class="fa fa-building-o me-1"/> 
                <span t-esc="customerName"/>
            </span>
        </li>
    `;

    get customerName() {
        return session.company_active_name || "Sin cliente activo";
    }
}

registry.category("systray").add(
    "gpsmap_company.active_customer",
    {
        Component: ActiveCustomer,
    },
    {
        sequence: 1,
    }
);