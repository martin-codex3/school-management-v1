import { error, redirect, type Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";

export const load: PageServerLoad = async ({ locals, fetch }) => {

    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;

    const response = await fetch(`${PUBLIC_BACKEND_API}/academic-years/${user.id}/all-academic-years`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) { error(response.status, "Failed to fetch the record") }

    const academic_years: AcademicYearResponse[] = await response.json()

    return { academic_years }
}

export const actions: Actions = {
    createCalendarEvent: async ({ locals, fetch, request }) => {
        const user = locals.user
        if (!user) { redirect(307, "/") }

        const access_token = locals.token;

        const data = await request.formData();

        console.log(data);
    }
}