import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";
import type { PageServerLoad } from "./$types";
import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";
import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;

    const response = await fetch(`${PUBLIC_BACKEND_API}/academic-years/${user.id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the records");
    }

    const academic_years: AcademicYearResponse[] = await response.json();


    return { academic_years }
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
        const academic_year_id = data.get("academic_year_id");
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

        const response = await fetch(`${PUBLIC_BACKEND_API}/academic-terms/${user.id}/create-academic-term/${academic_year_id}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            console.log(problem);
            return fail(response.status, { problem });
        }

        return { success: true }
    }
} 