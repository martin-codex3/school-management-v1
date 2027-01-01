import { error, fail, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PRIVATE_BACKEND_API } from "$app/env/private";
import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;

    const response = await fetch(`${PRIVATE_BACKEND_API}/academic-years/${user.id}/all-academic-years`, {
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
    createAcademicYear: async ({ locals, request, fetch }) => {

        const user = locals.user;
        if (!user) { redirect(307, "/") }
        const access_token = locals.token;

        const data = await request.formData();

        const name = data.get("name")?.toString().trim() ?? "";
        const start_date = data.get("start_date")?.toString().trim() ?? "";
        const end_date = data.get("end_date")?.toString().trim() ?? "";
        const enrollment_starts_at = data.get("enrollment_starts_at")?.toString().trim() ?? "";
        const enrollment_ends_at = data.get("enrollment_ends_at")?.toString().trim() ?? "";
        const description = data.get("description")?.toString().trim() ?? "";

        const payload = {
            "name": name,
            "start_date": start_date,
            "end_date": end_date,
            "enrollment_starts_at": enrollment_starts_at,
            "enrollment_ends_at": enrollment_ends_at,
            "description": description
        }

        console.log(payload)

        const response = await fetch(`${PRIVATE_BACKEND_API}/academic-years/${user.id}/create-academic-year`, {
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
            return fail(response.status, { problem })
        }

        return { success: true }
    }
}

