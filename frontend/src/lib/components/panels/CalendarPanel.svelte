<script lang="ts">
    import IconClose from "@iconify-svelte/tabler/x";

    let { closePanel } = $props();
</script>

<div class="h-full bg-primary-main-white rounded-2xl px-5 py-3">
    <!-- for the header -->
    <div class="flex items-center justify-between">
        <div>
            <button
                aria-label="Next month"
                title="Previous Month"
                onclick={closePanel}
                class="flex items-center justify-center bg-primary-light-gray rounded-full p-2 cursor-pointer"
            >
                <IconClose height="1.3em" class="shrink-0" />
            </button>
        </div>
    </div>
    <div>
        <h1>hey</h1>
    </div>
</div>
