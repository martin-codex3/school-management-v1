import { error, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { AcademicYearTermResponse } from "#lib/types/academic-years/academic_year_term_response.ts";

export const load: PageServerLoad = async ({ locals, fetch, params }) => {
    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;
    const current_id = params?.id;

    const response = await fetch(`${PUBLIC_BACKEND_API}/academic-years/${user.id}/academic-year/${current_id}`, {
        method: "GET",
        headers: { "Content-Type": "application/json", "Authorization": `Bearer ${access_token}` }
    });

    if (!response.ok) {
        error(response.status, "Failed to load the data");
    }

    const academic_year: AcademicYearTermResponse = await response.json();


    return { academic_year }
}

export const actions: Actions = {
    updateAcademicYear: async ({ locals, request, fetch }) => {
        const data = await request.formData();

        const payload = Object.fromEntries(data);

        console.log(payload)
    }
}