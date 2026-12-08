import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";
import type { PageServerLoad } from "./$types";
import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";

// we will load all the academic terms here 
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

        if (!user) {
            redirect(307, "/");
        }

        const access_token = locals.token;

        const data = await request.formData();
        const name = data.get("name")?.toString().trim() ?? "";
        const start_date = data.get("start_date")?.toString().trim() ?? "";
        const end_date = data.get("end_date")?.toString().trim() ?? "";
        const sequence = data.get("sequence")?.toString().trim() ?? "";
        const description = data.get("description")?.toString().trim() ?? "";

        const payload = {
            "name": name,
            "start_date": start_date,
            "end_date": end_date,
            "sequence": sequence,
            "description": description
        }

        const response = await fetch(`${PUBLIC_BACKEND_API}/academic-terms/${user.id}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();

            return fail(response.status, { problem })
        }

        return { success: true }
    }
} 