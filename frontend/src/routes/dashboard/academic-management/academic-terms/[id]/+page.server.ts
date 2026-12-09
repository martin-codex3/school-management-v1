import { error, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";

export const load: PageServerLoad = async ({ locals, fetch, params }) => {
    const user = locals.user;

    if (!user) {
        redirect(307, "/")
    }

    const access_token = locals.token;

    const current_id = params?.id;

    const response = await fetch(`${PUBLIC_BACKEND_API}/academic-terms/${user.id}/academic-term-details/${current_id}`, {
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
    }
}