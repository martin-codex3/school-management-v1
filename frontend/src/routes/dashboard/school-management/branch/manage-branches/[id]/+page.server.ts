import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public"
import type { BranchResponse } from "#lib/types/branches/branch.ts";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";

export const load: PageServerLoad = async ({ params, locals, fetch }) => {
    const current_user = locals.user;

    if (!current_user) {
        redirect(307, "/");
    }

    const access_token = locals.token;

    // we will get the current id
    const branch_id: string = params.id;

    if (!branch_id) {
        redirect(307, "/");
    }

    const response = await fetch(`${PUBLIC_BACKEND_API}/branches/${current_user.id}/branch/${branch_id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the branch")
    }

    const branch: BranchResponse = await response.json();


    return { branch }
}

export const actions: Actions = {
    updateBranch: async ({ request, fetch, locals, params }) => {
        const current_user = locals.user;

        if (!current_user) { redirect(307, "/") }

        const access_token = locals.token;

        // we will get the branch id here 
        const branch_id = params.id;

        // we will get the form data here 
        const data = await request.formData();

        const payload = Object.fromEntries(data);

        const response = await fetch(`${PUBLIC_BACKEND_API}/branches/${current_user.id}/branch/${branch_id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
            body: JSON.stringify(payload)

        });

        if (!response.ok) {
            const responseData: ValidationErrors = await response.json();
            return fail(response.status, { problem: responseData });
        }


        return { success: true }
    },

    deleteBranch: async ({ locals, request, fetch, params }) => {
        const current_user = locals.user;

        if (!current_user) { redirect(307, "/") }

        const access_token = locals.token;

        // we will get the branch id here 
        const branch_id = params.id;

        const response = await fetch(`${PUBLIC_BACKEND_API}/branches/${current_user.id}/branch/${branch_id}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
        });

        if (!response.ok) {
            const responseData: ValidationErrors = await response.json();
            return fail(response.status, { problem: responseData });
        }

        if (response.ok) {
            redirect(303, "/dashboard/school-management/branch/manage-branches")
        }

        return { success: true }
    }
}