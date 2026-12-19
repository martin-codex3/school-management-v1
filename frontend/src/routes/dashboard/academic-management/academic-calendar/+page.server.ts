import type { Actions } from "@sveltejs/kit";
import type { PageServerLoad } from "./$types";

export const actions: Actions = {
    createAcademic: async ({ locals, fetch, request }) => {
        console.log("We are hitting here");
    }
}