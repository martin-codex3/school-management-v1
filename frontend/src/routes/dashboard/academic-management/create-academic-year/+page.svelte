<script lang="ts">
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";

    let isCreatingAcademic: boolean = $state(false);
</script>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div
        class="bg-white rounded-4xl px-5 py-3 space-y-10 w-full h-[calc(100vh-1rem)] border border-gray-300"
    >
        <div class="p">
            <h1 class="text-xl font-semibold capitalize">
                create academic year
            </h1>
        </div>

        <!-- for the form here -->
        <div>
            <form
                action="?/createAcademicYear"
                method="POST"
                use:enhance={() => {
                    isCreatingAcademic = true;
                    return async ({ result, update }) => {
                        await update();
                        isCreatingAcademic = false;

                        if (result.type === "failure") {
                            toast.error("Error");
                        }

                        if (result.type === "error") {
                            toast.error("Error");
                        }

                        if (result.type === "success") {
                            toast.error("Error");
                        }
                    };
                }}
            ></form>
        </div>
    </div>
</div>
