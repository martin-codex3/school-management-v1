import type { Actions } from "./$types";
import { PRIVATE_BACKEND_API } from '$app/env/private';
import type { ValidationErrors } from "#lib/types/errors/validation_errors.ts";
import { fail, redirect } from "@sveltejs/kit";
import type { Token } from "#lib/types/token/token.ts";

export const actions: Actions = {
    createAccount: async ({ fetch, request, cookies }) => {
        const data = await request.formData();

        const first_name = data.get("first_name")?.toString().trim() ?? "";
        const last_name = data.get("last_name")?.toString().trim() ?? "";
        const email = data.get("email")?.toString().trim() ?? "";
        const phone_number = data.get("phone_number")?.toString().trim() ?? "";
        const password_hash = data.get("password_hash")?.toString().trim() ?? ""
        const school_name = data.get("school_name")?.toString().trim() ?? "";
        const school_type = data.get("school_type")?.toString().trim() ?? "";
        const school_email = data.get("school_email")?.toString().trim() ?? "";
        const school_phone = data.get("school_phone")?.toString().trim() ?? "";
        const address = data.get("address")?.toString().trim() ?? "";
        const city = data.get("city")?.toString().trim() ?? "";
        const country = data.get("country")?.toString().trim() ?? "";

        const payload = {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone_number": phone_number,
            "school_name": school_name,
            "school_type": school_type,
            "school_email": school_email,
            "school_phone": school_phone,
            "address": address,
            "city": city,
            "country": country,
            "password_hash": password_hash
        }

        const response = await fetch(`${PRIVATE_BACKEND_API}/authentication/create-account`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const problem: ValidationErrors = await response.json();
            return fail(response.status, { problem });
        }

        // we will redirect the users here 
        redirect(303, "/dashboard");

    },

    loginUser: async ({ request, cookies, fetch }) => {

        const data = await request.formData();

        const username = data.get("username")?.toString().trim() ?? "";
        const password = data.get("password")?.toString().trim() ?? "";

        const payload = new URLSearchParams({ username: username, password: password });

        const response = await fetch(`${PRIVATE_BACKEND_API}/authentication/token`, {
            method: "POST",
            headers: {
                "Content-Type": "application/x-www-form-urlencoded"
            },
            body: payload
        });

        if (!response.ok) {
            const responseData: ValidationErrors = await response.json();
            cookies.delete("access_token")
            return fail(response.status, { problem: responseData });
        }

        if (response.ok) {
            const responseData: Token = await response.json()

            // we will assign the cookie here 
            cookies.set("access_token", responseData.access_token, { httpOnly: true, sameSite: "strict", secure: true });

            // we will redirect the users to the main dash

        }

        redirect(303, "/dashboard");
    }
}