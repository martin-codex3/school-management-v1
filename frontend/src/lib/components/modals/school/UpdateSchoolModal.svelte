<script lang="ts">
    import StyledButton from "#lib/components/buttons/StyledButton.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import { enhance } from "$app/forms";
    import CloseIcon from "@iconify-svelte/material-symbols/close";
    import { toast } from "svelte-sonner";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import { fade, fly } from "svelte/transition";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";
    import SelectInput from "#lib/components/inputs/SelectInput.svelte";

    interface Props {
        closeModal: () => void;
        name: string;
        label: string;
        fieldValue: string;
        form: FormProp | null;
    }

    let { closeModal, name, label, fieldValue, form }: Props = $props();

    let isUpdatingProfile: boolean = $state(false);
    let errorTitle: string = $state("");

    $effect(() => {
        if (form?.problem?.title) {
            errorTitle = form.problem.title;
        }

        if (form?.problem?.detail) {
            errorTitle = form.problem.detail;
        }
    });

    // for the returned form errors here
    const fieldError = $derived((field: string) => {
        return form?.problem?.errors?.find((e) => e.pointer === field);
    });
</script>

{#snippet formInput()}
    <form
        action="?/updateSchoolDetails"
        method="POST"
        use:enhance={() => {
            isUpdatingProfile = true;
            return async ({ result, update }) => {
                await update({
                    reset: false,
                    refreshAll: true,
                });
                isUpdatingProfile = false;

                // we will update the states here
                if (result.type === "failure") {
                    toast.error(errorTitle);
                }

                if (result.type === "error") {
                    toast.error(errorTitle);
                }

                if (result.type === "success") {
                    toast.success("Updated successfully");
                }
            };
        }}
    >
        <div class="space-y-7">
            {#if name === "start_date" || name === "end_date"}
                <TextInput
                    type="date"
                    {name}
                    placeholder=""
                    id={label}
                    {label}
                    valueError={fieldError(`#/${name}`)?.detail}
                    value={fieldValue}
                />
            {:else if name === "description"}
                <TextAreaInput
                    {name}
                    placeholder=""
                    id={label}
                    {label}
                    valueError={fieldError(`#/${name}`)?.detail}
                    value={fieldValue}
                />
            {:else if name === "status"}
                <SelectInput
                    {name}
                    placeholder=""
                    id={label}
                    {label}
                    fieldError={fieldError(`#/${name}`)?.detail}
                >
                    <option value="">Select status</option>
                    <option value="draft">Draft</option>
                    <option value="pending">Pending</option>
                    <option value="completed">Completed</option>
                    <option value="active">Active</option>
                    <option value="archived">Archived</option>
                </SelectInput>
            {:else if name === "school_type"}
                <SelectInput
                    {name}
                    placeholder=""
                    id={label}
                    {label}
                    fieldError={fieldError(`#/${name}`)?.detail}
                >
                    <option value="">Select option</option>
                    <option value="pre primary">Pre primary</option>
                    <option value="primary / elementary">
                        Primary / elementary
                    </option>
                    <option value="secondary / high school">
                        Secondary / high school
                    </option>
                    <option value="post secondary">Post secondary</option>
                </SelectInput>
            {:else if name === "ownership_type"}
                <SelectInput
                    {name}
                    placeholder=""
                    id={label}
                    {label}
                    fieldError={fieldError(`#/${name}`)?.detail}
                >
                    <option value="">Select option</option>
                    <option value="government / public">
                        Government / public
                    </option>
                    <option value="private"> Private </option>
                    <option value="faith based / mission">
                        faith based / mission
                    </option>
                    <option value="community">community</option>
                    <option value="NGO / charity">NGO / charity</option>
                </SelectInput>
            {:else}
                <TextInput
                    type="text"
                    {name}
                    placeholder=""
                    id={label}
                    {label}
                    valueError={fieldError(`#/${name}`)?.detail}
                    value={fieldValue}
                />
            {/if}

            <StyledButton
                label="Update detail"
                isLoading={isUpdatingProfile}
                title="Update Detail"
            />
        </div>
    </form>
{/snippet}

<div
    in:fade={{ duration: 300 }}
    out:fade={{ duration: 300 }}
    class="fixed bg-black/20 backdrop-blur-sm flex items-center justify-center inset-0 z-100"
>
    <div
        in:fly={{ duration: 300, y: -100 }}
        out:fly={{ duration: 300, y: -100 }}
        class={[
            "bg-white rounded-4xl border border-black/30 w-sm h-fit px-6 py-5 space-y-5",
        ]}
    >
        <!-- for the header -->
        <div class="flex items-center justify-between">
            <h1 class="text-xl first-letter:capitalize font-bold">
                Update academic term
            </h1>
            <button
                aria-label="close button"
                title="Close Modal"
                onclick={closeModal}
                class="flex items-center justify-center p-2 cursor-pointer hover:bg-primary-main-blue/20 rounded-full transition duration-200"
            >
                <CloseIcon height="1.5em" class="shrink-0" />
            </button>
        </div>

        <div>
            <p class="text-lg text-gray-400">
                Make changes to your profile details. The changes will be synced
                automatically
            </p>
        </div>

        {@render formInput()}
    </div>
</div>
