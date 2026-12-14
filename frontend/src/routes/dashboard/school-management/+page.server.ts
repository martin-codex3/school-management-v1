import { fail, redirect } from "@sveltejs/kit";
import type { Actions } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";

export const actions: Actions = {
    updateSchoolDetails: async ({ locals, request, fetch }) => {
        const user = locals.user;

        if (!user) { redirect(307, "/") }

        const access_token = locals.token;

        const data = await request.formData();
        const payload = Object.fromEntries(data);

        const response = await fetch(`${PUBLIC_BACKEND_API}/tenants/${user.id}/update-tenant`, {
            method: "PATCH",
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
    },

    uploadSchoolLogo: async ({ locals, request, fetch }) => {
        const user = locals.user;

        if (!user) { redirect(307, "/") }

        const access_token = locals.token;

        const data = await request.formData();

        const file = data.get("file");

        if (!(file instanceof File) || file.size === 0) {
            return fail(400, { message: "Enter valid image type" });
        }

        const payload = new FormData()
        payload.append("file", file, file.name);

        const response = await fetch(`${PUBLIC_BACKEND_API}/tenants/${user.id}/update-profile`, {
            method: "PATCH",
            headers: {
                "Authorization": `Bearer ${access_token}`
            },
            body: payload
        });

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            console.log(problem)
            return fail(response.status, { problem });
        }

        return { success: true }
    }
}