<script lang="ts">
    import LoadingSVG from "@iconify-svelte/svg-spinners/180-ring";
    interface Props {
        isLoading: boolean;
        title: string;
        label: string;
    }

    const { isLoading, title, label }: Props = $props();
</script>

<div>
    <button
        aria-label="Custom styled button"
        {title}
        class="flex items-center justify-center px-2 w-54 h-11 cursor-pointer text-purple-100 hover:drop-shadow-sm transition duration-300 font-semibold rounded-full bg-primary-main-blue capitalize"
    >
        {#if isLoading}
            <div class="flex items-center gap-2">
                <LoadingSVG height="1.3em" class="shrink-0" />
                <p class="text-sm">Processing...</p>
            </div>
        {:else}
            <span class="text-sm">{label}</span>
        {/if}
    </button>
</div>
