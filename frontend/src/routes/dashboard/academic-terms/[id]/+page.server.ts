import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PRIVATE_BACKEND_API } from "$app/env/private";
import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";

export const load: PageServerLoad = async ({ locals, fetch, params }) => {
    const user = locals.user;

    if (!user) {
        redirect(307, "/")
    }

    const access_token = locals.token;

    const current_id = params?.id;

    const response = await fetch(`${PRIVATE_BACKEND_API}/academic-terms/${user.id}/academic-term/${current_id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the data");
    }

    const academic_term: AcademicTermResponse = await response.json();

    return { academic_term }
}

export const actions: Actions = {
    updateAcademicTerm: async ({ locals, request, fetch, params }) => {
        const user = locals.user;

        if (!user) {
            redirect(307, "/")
        }

        const access_token = locals.token;

        const current_id = params?.id;

        const data = await request.formData();

        const payload = Object.fromEntries(data);

        const response = await fetch(`${PRIVATE_BACKEND_API}/academic-terms/${user.id}/update-academic-term/${current_id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            console.log(payload)
            return fail(response.status, { problem });
        }

        return { success: true }
    },

    deleteAcademicTerm: async ({ locals, params, fetch }) => {
        console.log("We are hitting here");

        const user = locals.user;

        if (!user) {
            redirect(307, "/")
        }

        const access_token = locals.token;

        const current_id = params?.id;

        const response = await fetch(`${PRIVATE_BACKEND_API}/academic-terms/${user.id}/delete-academic-term/${current_id}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },

        });

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            return fail(response.status, { problem });
        }

        if (response.ok) {
            redirect(303, "/dashboard/academic-management/academic-terms")
        }

        return { success: true }
    }
}