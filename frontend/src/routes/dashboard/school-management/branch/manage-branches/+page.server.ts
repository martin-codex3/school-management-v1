import { error, redirect } from "@sveltejs/kit";
import type { Actions, PageServerLoad } from "./$types";
import { PUBLIC_BACKEND_API } from "$app/env/public";
import type { BranchResponse } from "#lib/types/branches/branch.ts";



export const load: PageServerLoad = async ({ locals, fetch }) => {
    const current_user = locals.user;

    if (!current_user) {
        redirect(307, "/");
    }

    const access_token = locals.token;

    const response = await fetch(`${PUBLIC_BACKEND_API}/branches/${current_user.id}/tenant-branches`, {
        method: "GET",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${access_token}`
        }
    });

    if (!response.ok) {
        error(response.status, "failed to fetch the records");
    }

    const branches: BranchResponse[] = await response.json();

    return { branches }
}