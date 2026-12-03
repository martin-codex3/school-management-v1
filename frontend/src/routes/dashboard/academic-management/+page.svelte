<script lang="ts">
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";

    let isSaving: boolean = $state(false);
</script>

<svelte:head>
    <title>All Academic Years</title>
</svelte:head>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div
        class="h-[calc(100vh-1rem)] bg-white w-full px-5 border py-5 border-gray-300 rounded-4xl motion-preset-slide-down-sm motion-duration-100"
    >
        <!-- for the header -->
        <div>
            <h1 class="font-semibold capitalize text-2xl">academic years</h1>
        </div>

        <div></div>
    </div>
</div>
