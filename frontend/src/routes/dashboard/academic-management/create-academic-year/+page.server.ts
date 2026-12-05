import { fail, redirect, type Actions } from "@sveltejs/kit";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";

export const actions: Actions = {
    createAcademicYear: async ({ locals, fetch, request }) => {
        const user = locals.user;
        if (!user) { redirect(307, "/") }
        const access_token = locals.token;

        const data = await request.formData();

        const name = data.get("name")?.toString().trim() ?? "";;
        const start_date = data.get("start_date");
        const end_date = data.get("end_date");
        const enrollment_starts_at = data.get("enrollment_starts_at");
        const enrollment_ends_at = data.get("enrollment_ends_at");
        const description = data.get("description")?.toString().trim() ?? "";

        const payload = {
            "name": name,
            "start_date": start_date,
            "end_date": end_date,
            "enrollment_starts_at": enrollment_starts_at,
            "enrollment_ends_at": enrollment_ends_at,
            "description": description
        }


        const response = await fetch(`${PUBLIC_BACKEND_API}/academic-years/${user.id}`, {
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