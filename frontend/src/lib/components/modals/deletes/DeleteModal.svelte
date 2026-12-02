<script lang="ts">
    import IconAlert from "@iconify-svelte/tabler/alert-triangle";
</script>

<div
    class="fixed inset-0 flex items-center justify-center z-50 bg-black/30 backdrop-blur-xs"
>
    <div class="bg-white rounded-4xl w-sm space-y-5 px-8 py-5">
        <div class="flex items-center gap-3">
            <IconAlert height="1.5em" class="shrink-0 text-red-500" />
            <h1 class="text-2xl first-letter:uppercase font-semibold">
                delete branch
            </h1>
        </div>

        <div>
            <h2 class="text-xl">Are you sure you want delete this record?</h2>
            <p class="text-gray-500">
                Once the record is deleted you will not be able to access the
                record again. Take this action with caution!
            </p>
        </div>
    </div>
</div>
