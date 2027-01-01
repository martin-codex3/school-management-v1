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

        const title = data.get("title")?.toString().trim() ?? "";
        const academic_year_id = data.get("academic_year_id");
        const selected_date = data.get("selected_date");
        const event_type = data.get("event_type")?.toString().trim() ?? "";
        const start_date = data.get("start_date")?.toString().trim() ?? "";
        const end_date = data.get("end_date")?.toString().trim() ?? "";
        const starting_time = data.get("starting_time");
        const ending_time = data.get("ending_time");
        const audience = data.get("audience")?.toString().trim() ?? "";
        const location = data.get("location")?.toString().trim() ?? "";
        const description = data.get("description")?.toString().trim() ?? "";

        const payload = {
            "title": title,
            "selected_date": selected_date,
            "event_type": event_type,
            "start_date": start_date,
            "end_date": end_date,
            "starting_time": starting_time,
            "ending_time": ending_time,
            "audience": audience,
            "location": location,
            "description": description
        }


        const response = await fetch(`${PRIVATE_BACKEND_API}/calendar-events/${user.id}/new-calendar-event/${academic_year_id}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${access_token}`
            },
            body: JSON.stringify(payload)
        }); academic_year_id

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            return fail(response.status, { problem });
        }

        return { success: true }
    },

    fetchAllCalendarEvents: async ({ locals, fetch, request }) => {
        console.log("we are hitting here")
    }
}