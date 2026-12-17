
import { redirect, error, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";

import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;

    const response = await fetch(`${PUBLIC_BACKEND_API}/academic-terms/${user.id}/all-academic-terms`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the records");
    }

    const academic_terms: AcademicTermResponse[] = await response.json();


    return { academic_terms }
}


export const actions: Actions = {
    addAcademicTerm: async ({ locals, request, }) => {
        const user = locals.user;

        if (!user) { redirect(307, "/") }

        const access_token = locals.token;

        const response = await fetch(`${PUBLIC_BACKEND_API}/academic-terms/${user.id}/create-academic-year`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            }
        });

        if (!response.ok) {
            error(response.status, "Failed to fetch the records");
        }
    }
}

