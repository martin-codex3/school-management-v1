<script lang="ts">
    import StyledButton from "#lib/components/buttons/StyledButton.svelte";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import type { PageProps } from "./$types";

    let isCreatingAcademic: boolean = $state(false);

    const { form }: PageProps = $props();
    let errorText: string = $state("");

    $effect(() => {
        if (form?.problem?.detail) {
            errorText = form?.problem?.detail;
        }

        if (form?.problem?.title) {
            errorText = form?.problem?.title;
        }
    });
</script>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div
        class="bg-white rounded-4xl flex flex-col justify-between py-5 px-8 w-full h-[calc(100vh-1rem)] border border-gray-300"
    >
        <div class="p">
            <h1 class="text-xl font-semibold capitalize">
                create academic year
            </h1>
        </div>

        <!-- for the form here -->
        <div>
            <form
                action="?/createAcademicYear"
                method="POST"
                use:enhance={() => {
                    isCreatingAcademic = true;
                    return async ({ result, update }) => {
                        await update();
                        isCreatingAcademic = false;

                        if (result.type === "failure") {
                            toast.error(errorText);
                        }

                        if (result.type === "error") {
                            toast.error(errorText);
                        }

                        if (result.type === "success") {
                            toast.error("Error");
                        }
                    };
                }}
            >
                <div class="form__wrapper space-y-7">
                    <div class="grid grid-cols-1 md:grid-cols-1 gap-5">
                        <TextInput
                            type="text"
                            name="name"
                            valueError=""
                            placeholder=""
                            value=""
                            label="Name"
                            id="Name"
                        />
                    </div>

                    <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
                        <TextInput
                            type="date"
                            name="start_date"
                            valueError=""
                            placeholder=""
                            value=""
                            label="Start date"
                            id="Start date"
                        />

                        <TextInput
                            type="date"
                            name="end_date"
                            valueError=""
                            placeholder=""
                            value=""
                            label="End date"
                            id="End Date"
                        />
                    </div>

                    <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
                        <TextInput
                            type="date"
                            name="enrollment_opens_at"
                            valueError=""
                            placeholder=""
                            value=""
                            label="Enrollment opens at"
                            id="Enrollment"
                        />

                        <TextInput
                            type="date"
                            name="enrollment_closes_at"
                            valueError=""
                            placeholder=""
                            value=""
                            label="Enrollment closes at"
                            id="Enrollment"
                        />
                    </div>

                    <div class="grid grid-cols-1 md:grid-cols-1 gap-5">
                        <TextAreaInput
                            name="description"
                            valueError=""
                            placeholder=""
                            value=""
                            label="Description"
                            id="Description"
                        />
                    </div>

                    <StyledButton
                        isLoading={isCreatingAcademic}
                        title="Save academic year"
                        label="Create year"
                    />
                </div>
            </form>
        </div>
    </div>
</div>
