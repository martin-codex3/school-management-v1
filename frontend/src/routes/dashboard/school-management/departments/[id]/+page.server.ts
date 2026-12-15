import { error, redirect, type Actions } from "@sveltejs/kit";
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
    updateDepartment: async ({ locals, fetch, params }) => {
        console.log("We are hitting here");
    },

    deleteDepartment: async ({ locals, fetch, params }) => {
        console.log("We are hitting here");
    }
}