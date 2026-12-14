import type { Actions } from "@sveltejs/kit";

export const actions: Actions = {
    updateDepartment: async ({ }) => {
        console.log("We are hitting here");
    }
}