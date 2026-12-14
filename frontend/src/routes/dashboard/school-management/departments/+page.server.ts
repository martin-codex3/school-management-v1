import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import { error, redirect } from "@sveltejs/kit";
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