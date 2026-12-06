import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";
import { redirect, fail } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";

export const load: PageServerLoad = async ({ locals, fetch }) => {
    const user = locals.user;

    if (!user) {
        redirect(307, "/")
    }

    const access_token = locals.token;

    const payload = {}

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
        return fail(response.status, { problem });
    }

    return { success: true }
}