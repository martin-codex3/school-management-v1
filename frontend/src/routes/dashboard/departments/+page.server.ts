import type { PageServerLoad } from "./$types";
import { PRIVATE_BACKEND_API } from "$app/env/private";
import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import type { DepartmentResponse } from "#lib/types/departments/department_response.ts";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;

    const response = await fetch(`${PRIVATE_BACKEND_API}/departments/${user.id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the data");
    }

    const departments: DepartmentResponse[] = await response.json();

    return { departments }
}


export const actions: Actions = {

    addDepartment: async ({ locals, fetch, request }) => {
        const user = locals.user;
        if (!user) { redirect(307, "/") }
        const access_token = locals.token;

        const data = await request.formData();
        const department_name = data.get("department_name")?.toString().trim() ?? "";
        const department_type = data.get("department_type")?.toString().trim() ?? "";
        const department_description = data.get("department_description")?.toString().trim() ?? "";

        const payload = {
            "department_name": department_name,
            "department_type": department_type,
            "department_description": department_description
        }

        const response = await fetch(`${PRIVATE_BACKEND_API}/departments/${user.id}/create-department`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
            body: JSON.stringify(payload)
        });


        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            console.log(problem)
            return fail(response.status, { problem })
        }

        return { success: true }
    }
}