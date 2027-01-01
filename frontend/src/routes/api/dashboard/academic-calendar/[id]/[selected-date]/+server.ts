import { error, redirect, type RequestHandler } from "@sveltejs/kit";
import { PRIVATE_BACKEND_API } from "$app/env/private"

export const GET: RequestHandler = async ({ fetch, params, locals }) => {
    console.log("We are hitting here")
    console.log(params.id)
    console.log(params["selected-date"])

    const user = locals.user;

    if (!user) { redirect(307, "/") }

    const access_token = locals.token;
    const academic_year_id = params.id;
    const selected_date = params["selected-date"];

    const response = await fetch(`${PRIVATE_BACKEND_API}/calendar-events/${user.id}/all-calendar-events/${academic_year_id}/${selected_date}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the event")
    }

    const calendar_event = await response.json()

    return Response.json({ calendar_event });
}