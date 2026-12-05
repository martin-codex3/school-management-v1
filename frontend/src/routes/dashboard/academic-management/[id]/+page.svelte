<script lang="ts">
    import { goto } from "$app/navigation";
    import { page } from "$app/state";
    import IconChevron from "@iconify-svelte/tabler/chevron-left";

    const handleNavigateBack = () => {
        goto("/dashboard/academic-management");
    };
</script>

<div class="h-screen flex items-center justify-center">
    <div
        class="h-[calc(100vh-1rem)] w-full bg-white border px-5 py-4 border-gray-300 rounded-4xl"
    >
        <!-- for the header -->
        <div>
            <button
                aria-label="back button"
                title="Go Back"
                onclick={handleNavigateBack}
                class="flex items-center justify-center p-3 rounded-full bg-gray-100 cursor-pointer hover:bg-gray-200 transition duration-200"
            >
                <IconChevron height="1.5em" class="shrink-0" />
            </button>
        </div>
    </div>
</div>
