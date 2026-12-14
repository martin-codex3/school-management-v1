import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import { error, redirect, type Actions } from "@sveltejs/kit";
import type { DepartmentResponse } from "#lib/types/departments/department_response.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;

    const response = await fetch(`${PUBLIC_BACKEND_API}/departments/${user.id}`, {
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
        const department_name = data.get("department_name")?.toString().trim() ?? "";
    }
}