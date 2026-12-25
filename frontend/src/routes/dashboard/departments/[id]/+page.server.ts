import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { DepartmentResponse } from "#lib/types/departments/department_response.ts";

export const load: PageServerLoad = async ({ locals, fetch, params }) => {

    const user = locals.user;

    if (!user) { redirect(307, "/") }
    const access_token = locals.token;
    const current_id = params?.id;

    const response = await fetch(`${PUBLIC_BACKEND_API}/departments/${user.id}/department/${current_id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the adata");
    }

    const department: DepartmentResponse = await response.json();

    return { department }
}



export const actions: Actions = {
    updateDepartment: async ({ locals, fetch, params, request }) => {

        const user = locals.user;

        if (!user) { redirect(307, "/") }
        const access_token = locals.token;
        const current_id = params?.id;

        const data = await request.formData()

        const payload = Object.fromEntries(data);

        const response = await fetch(`${PUBLIC_BACKEND_API}/departments/${user.id}/update-department/${current_id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const problem = await response.json();
            return fail(response.status, { problem });
        }

        return { success: true }

    },

    deleteDepartment: async ({ locals, fetch, params }) => {
        const user = locals.user;

        if (!user) { redirect(307, "/") }
        const access_token = locals.token;
        const current_id = params?.id;


        const response = await fetch(`${PUBLIC_BACKEND_API}/departments/${user.id}/delete-department/${current_id}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },

        });

        if (!response.ok) {
            const problem = await response.json();
            return fail(response.status, { problem });
        }

        if (response.ok) {
            redirect(303, "/dashboard/school-management/departments");
        }

        return { success: true }
    }
}