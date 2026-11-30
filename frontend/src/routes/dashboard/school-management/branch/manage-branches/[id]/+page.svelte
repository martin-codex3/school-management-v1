<script lang="ts">
    import { page } from "$app/state";

    const params = page.params.id;

    $effect(() => {
        console.log(params);
    });
</script>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div class="h-[calc(100vh-1rem)] bg-white px-5 py-5 w-full rounded-4xl">
        <div class="h-full">
            <h1>hey</h1>
        </div>
    </div>
</div>
