
import { redirect, error } from "@sveltejs/kit";
import { PRIVATE_BACKEND_API } from "$app/env/private";

import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
import type { LayoutServerLoad } from "./$types";

export const load: LayoutServerLoad = async ({ locals, fetch }) => {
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