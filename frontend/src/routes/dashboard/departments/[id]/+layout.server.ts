import type { SchoolResponse } from "#lib/types/school/school_response.ts";
import { redirect, error } from "@sveltejs/kit";
import type { LayoutServerLoad } from "./$types";
import { PRIVATE_BACKEND_API } from "$app/env/private"

export const load: LayoutServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;
    if (!user) {
        redirect(307, "/");
    }

    const access_token = locals.token;

    // we will fetch the tenant here
    const response = await fetch(`${PRIVATE_BACKEND_API}/tenants/${user.id}`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "Failed to fetch the record");
    }

    const school: SchoolResponse = await response.json();


    return { school }
}