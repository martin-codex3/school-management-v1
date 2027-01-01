import type { RequestHandler } from "@sveltejs/kit";

export const GET: RequestHandler = async ({ locals, fetch, url, params }) => {
    console.log(params.id)

    return Response.json({});
}