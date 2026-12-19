<script lang="ts">
    import IconAlert from "@iconify-svelte/tabler/alert-triangle";
    import { cubicOut } from "svelte/easing";
    import { fade, fly } from "svelte/transition";
    import LoadingSvg from "@iconify-svelte/svg-spinners/180-ring";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";
    import { goto } from "$app/navigation";

    interface Props {
        closeModal: () => void;
        form: FormProp | null;
        title: string;
        action: string;
    }

    let { closeModal, form, action, title }: Props = $props();

    let isDeletingBranch: boolean = $state(false);

    let errorText: string = $state("");

    $effect(() => {
        if (form?.problem?.detail) {
            errorText = form?.problem.detail;
        }

        if (form?.problem?.title) {
            errorText = form?.problem.title;
        }
    });
</script>

<div
    in:fade={{ duration: 300 }}
    out:fade={{ duration: 300 }}
    class="fixed inset-0 flex items-center justify-center z-50 bg-black/30 backdrop-blur-xs"
>
    <div
        in:fly={{ y: -100, duration: 300 }}
        out:fly={{ y: -100, duration: 300 }}
        class="bg-white rounded-4xl w-sm space-y-5 px-8 py-5"
    >
        <div class="flex items-center gap-3">
            <IconAlert height="1.5em" class="shrink-0 text-red-500" />
            <h1 class="text-2xl first-letter:uppercase font-semibold">
                {title}
            </h1>
        </div>

        <div class="space-y-5">
            <h2 class="text-xl">Are you sure you want delete this record?</h2>
            <p class="text-gray-500">
                Once the record is deleted you will not be able to access the
                record again. Take this action with caution!
            </p>

            <div class="flex items-center justify-end gap-3">
                <button
                    aria-label="close modal button"
                    title="Close Modal"
                    onclick={closeModal}
                    class="flex items-center justify-center px-5 py-2 rounded-full bg-purple-100 text-purple-950 cursor-pointer hover:bg-purple-200 transition duration-300"
                >
                    <span>Cancel</span>
                </button>

                <form
                    {action}
                    method="POST"
                    use:enhance={() => {
                        isDeletingBranch = true;

                        return async ({ result, update }) => {
                            await update();
                            isDeletingBranch = false;

                            if (result.type === "error") {
                                toast.error(errorText);
                            }

                            if (result.type === "failure") {
                                toast.error(errorText);
                            }

                            if (result.type === "success") {
                                toast.success("Branch deleted successfully!");
                            }
                        };
                    }}
                >
                    <button
                        aria-label="close modal button"
                        title="Close Modal"
                        class="flex items-center justify-center px-5 w-44 py-2 rounded-full bg-red-600 text-red-100 cursor-pointer hover:bg-red-700 transition duration-300"
                    >
                        {#if isDeletingBranch}
                            <div class="flex items-center gap-2">
                                <LoadingSvg height="1.3em" class="shrink-0" />
                                <span>Processing...</span>
                            </div>
                        {:else}
                            <span>Proceed to delete</span>
                        {/if}
                    </button>
                </form>
            </div>
        </div>
    </div>
</div>
