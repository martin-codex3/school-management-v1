import { redirect } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";

export const load: PageServerLoad = async ({ locals, fetch, params }) => {

    const user = locals.user;

    if (!user) { redirect(307, "/") }
    const access_token = locals.token;
    const current_id = params?.id;

    console.log("We are hitting here")

    return {}
}