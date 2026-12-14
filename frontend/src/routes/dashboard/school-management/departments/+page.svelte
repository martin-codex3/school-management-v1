<script lang="ts">
    import {
        columnFilteringFeature,
        rowPaginationFeature,
        rowSortingFeature,
        tableFeatures,
    } from "@tanstack/svelte-table";

    const features = tableFeatures({
        columnFilteringFeature,
        rowSortingFeature,
        rowPaginationFeature,
    });
</script>

<div class="h-screen flex items-center justify-center">
    <div class="h-[calc(100vh-1rem)] bg-white rounded-4xl px-3 py-3 w-full">
        <div>
            <h1>hey here</h1>
        </div>
    </div>
</div>
