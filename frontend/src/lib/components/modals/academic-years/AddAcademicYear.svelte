<script lang="ts">
    import StyledButton from "#lib/components/buttons/StyledButton.svelte";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import { fade, fly } from "svelte/transition";
    import IconCancel from "@iconify-svelte/tabler/x";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";

    interface Props {
        closeModal: () => void;
        form: FormProp | null;
    }

    const { closeModal, form }: Props = $props();

    let isAddingDepartment: boolean = $state(false);
    let errorText: string = $state("");

    $effect(() => {
        if (form?.problem) {
            errorText = form?.problem?.title;
        }
    });

    const fieldErrors = $derived((field: string) => {
        return form?.problem?.errors?.find((e) => field === e.pointer);
    });
</script>

<div
    in:fade={{ duration: 300 }}
    out:fade={{ duration: 300 }}
    class="fixed inset-0 z-100 flex items-center justify-center bg-black/20 backdrop-blur-sm"
>
    <div
        in:fly={{ y: -100, duration: 300 }}
        out:fly={{ y: 100, duration: 300 }}
        class="max-w-sm bg-white rounded-4xl px-5 py-5 space-y-10"
    >
        <div class="flex items-center justify-between">
            <h1 class="font-semibold text-2xl first-letter:capitalize">
                add department
            </h1>

            <button
                aria-label="cancel button"
                title="Close"
                onclick={closeModal}
                class="flex items-center justify-center rounded-full bg-primary-light-gray p-2 cursor-pointer"
            >
                <IconCancel height="1.3em" class="shrink-0" />
            </button>
        </div>

        <div>
            <form
                action="?/addDepartment"
                method="POST"
                use:enhance={() => {
                    isAddingDepartment = true;
                    return async ({ result, update }) => {
                        await update();
                        isAddingDepartment = false;

                        if (result.type === "failure") {
                            toast.error(errorText);
                        }
                        if (result.type === "error") {
                            toast.error(errorText);
                        }
                        if (result.type === "success") {
                            toast.success("Department added successfully");
                        }
                    };
                }}
            >
                <div class="form__wrapper space-y-5">
                    <div>
                        <TextInput
                            type="text"
                            name="department_name"
                            label="Department name"
                            id="DepartmentName"
                            placeholder="Mathematics Department"
                            valueError={fieldErrors("#/department_name")
                                ?.detail}
                            value=""
                        />
                    </div>

                    <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                        <TextInput
                            type="text"
                            name="department_name"
                            label="Department name"
                            id="DepartmentName"
                            placeholder="Mathematics Department"
                            valueError={fieldErrors("#/department_name")
                                ?.detail}
                            value=""
                        />

                        <TextInput
                            type="text"
                            name="department_name"
                            label="Department name"
                            id="DepartmentName"
                            placeholder="Mathematics Department"
                            valueError={fieldErrors("#/department_name")
                                ?.detail}
                            value=""
                        />
                    </div>

                    <TextInput
                        type="text"
                        name="department_type"
                        label="Department type"
                        id="DepartmentType"
                        placeholder="Mathematics"
                        valueError={fieldErrors("#/department_type")?.detail}
                        value=""
                    />

                    <TextAreaInput
                        name="department_description"
                        label="Department description"
                        id="DocumentDescription"
                        placeholder="Department description..."
                        valueError={fieldErrors("#/department_description")
                            ?.detail}
                        value=""
                    />

                    <StyledButton
                        isLoading={isAddingDepartment}
                        label="Create department"
                        title="Create Department"
                    />
                </div>
            </form>
        </div>
    </div>
</div>
