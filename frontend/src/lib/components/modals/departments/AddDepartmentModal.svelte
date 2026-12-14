<script lang="ts">
    import StyledButton from "#lib/components/buttons/StyledButton.svelte";
    import SelectInput from "#lib/components/inputs/SelectInput.svelte";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import { fade } from "svelte/transition";
    import IconCancel from "@iconify-svelte/tabler/x";
</script>

<div
    in:fade={{ duration: 300 }}
    out:fade={{ duration: 300 }}
    class="fixed inset-0 z-100 flex items-center justify-center bg-black/20 backdrop-blur-sm"
>
    <div class="max-w-sm bg-white rounded-4xl px-5 py-5 space-y-10">
        <div class="flex items-center justify-between">
            <h1 class="font-semibold text-2xl first-letter:capitalize">
                add department
            </h1>

            <button
                aria-label="cancel button"
                title="Close"
                class="flex items-center justify-center rounded-full bg-primary-light-gray p-2 cursor-pointer"
            >
                <IconCancel height="1.3em" class="shrink-0" />
            </button>
        </div>

        <div>
            <form action="">
                <div class="form__wrapper space-y-7">
                    <TextInput
                        type="text"
                        name="department_name"
                        label="Department name"
                        id="DepartmentName"
                        placeholder="Mathematics Department"
                        valueError=""
                        value=""
                    />

                    <TextInput
                        type="text"
                        name="department_type"
                        label="Department type"
                        id="DepartmentType"
                        placeholder="Mathematics"
                        valueError=""
                        value=""
                    />

                    <TextAreaInput
                        name="department_type"
                        label="Department type"
                        id="DepartmentType"
                        placeholder="Department description..."
                        valueError=""
                        value=""
                    />

                    <StyledButton
                        isLoading={true}
                        label="Create department"
                        title="Create Department"
                    />
                </div>
            </form>
        </div>
    </div>
</div>
