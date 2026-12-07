import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";
import { redirect, fail, error, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) {
        redirect(307, "/")
    }

    const access_token = locals.token;

    const response = await fetch(`${PUBLIC_BACKEND_API}/academic-terms/${user.id}/all-academic-terms`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        },

    });


    if (!response.ok) {
        error(response.status, "Failed to load the data")
    }

    const academic_terms: AcademicTermResponse[] = await response.json();


    return { academic_terms }
}

export const actions: Actions = {
    createAcademicTerm: async ({ locals, fetch, request }) => {
        const user = locals.user;

        if (!user) { redirect(307, "/") }

        const access_token = locals.token;

        console.log("We are hitting here");
    }
}