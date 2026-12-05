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
            errorText = form?.problem?.detail;
        }
    });

    const fieldErrors = $derived((field: string) => {
        return form?.problem?.errors?.find((e) => field === e.pointer);
    });
</script>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div
        class="bg-white rounded-4xl py-5 w-full h-[calc(100vh-1rem)] border border-gray-300 overflow-auto px-5"
    >
        <div class="h-full scrollbar-thin overflow-auto px-5 space-y-10">
            <div class="">
                <h1 class="text-xl font-semibold capitalize">
                    create academic year
                </h1>
            </div>

            <!-- for the form here -->
            <div class="">
                <form
                    action="?/createAcademicYear"
                    method="POST"
                    use:enhance={() => {
                        isCreatingAcademic = true;
                        return async ({ result, update }) => {
                            await update({ refreshAll: true });
                            isCreatingAcademic = false;

                            if (result.type === "failure") {
                                toast.error(errorText);
                            }

                            if (result.type === "error") {
                                toast.error(errorText);
                            }

                            if (result.type === "success") {
                                toast.success(
                                    "Academic year created successfully",
                                );
                            }
                        };
                    }}
                >
                    <div class="form__wrapper space-y-7">
                        <div class="grid grid-cols-1 md:grid-cols-1 gap-5">
                            <TextInput
                                type="text"
                                name="name"
                                valueError={fieldErrors("#/name")?.detail}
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
                                valueError={fieldErrors("#/start_date")
                                    ?.detail || errorText}
                                placeholder=""
                                value=""
                                label="Start date"
                                id="Start date"
                            />

                            <TextInput
                                type="date"
                                name="end_date"
                                valueError={fieldErrors("#/end_date")?.detail}
                                placeholder=""
                                value=""
                                label="End date"
                                id="End Date"
                            />
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
                            <TextInput
                                type="date"
                                name="enrollment_starts_at"
                                valueError={fieldErrors(
                                    "#/enrollment_starts_at",
                                )?.detail}
                                placeholder=""
                                value=""
                                label="Enrollment opens at"
                                id="Enrollment"
                            />

                            <TextInput
                                type="date"
                                name="enrollment_ends_at"
                                valueError={fieldErrors("#/enrollment_ends_at")
                                    ?.detail}
                                placeholder=""
                                value=""
                                label="Enrollment closes at"
                                id="Enrollment"
                            />
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-1 gap-5">
                            <TextAreaInput
                                name="description"
                                valueError={fieldErrors("#/description")
                                    ?.detail}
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
</div>
