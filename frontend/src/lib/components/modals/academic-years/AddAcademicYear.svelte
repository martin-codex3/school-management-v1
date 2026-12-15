<script lang="ts">
    import StyledButton from "#lib/components/buttons/StyledButton.svelte";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import { fade, fly } from "svelte/transition";
    import IconCancel from "@iconify-svelte/tabler/x";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";
    import { format, formatISO9075 } from "date-fns";

    interface Props {
        closeModal: () => void;
        form: FormProp | null;
    }

    const { closeModal, form }: Props = $props();

    let isAddingAcademicYear: boolean = $state(false);
    let errorText: string = $state("");

    $effect(() => {
        if (form?.problem) {
            errorText = form?.problem?.title;
        }

        if (form?.problem?.detail) {
            errorText = form.problem.detail;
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
        class="max-w-md bg-white rounded-4xl px-3 h-150 py-5"
    >
        <div class="h-full overflow-auto scrollbar-thin px-3 space-y-10">
            <div class="flex items-center justify-between">
                <h1 class="font-semibold text-2xl first-letter:capitalize">
                    add academic year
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

            <div class="">
                <form
                    action="?/createAcademicYear"
                    method="POST"
                    use:enhance={() => {
                        isAddingAcademicYear = true;
                        return async ({ result, update }) => {
                            await update();
                            isAddingAcademicYear = false;

                            if (result.type === "failure") {
                                toast.error(errorText);
                            }
                            if (result.type === "error") {
                                toast.error(errorText);
                            }
                            if (result.type === "success") {
                                toast.success(
                                    "Academic year added successfully",
                                );
                            }
                        };
                    }}
                >
                    <div class="form__wrapper space-y-5">
                        <div>
                            <TextInput
                                type="text"
                                name="name"
                                label="Name"
                                id="Name"
                                placeholder=""
                                valueError={fieldErrors("#/name")?.detail}
                                value=""
                            />
                        </div>

                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                            <TextInput
                                type="date"
                                name="start_date"
                                label="Start date"
                                id="StartDate"
                                placeholder=""
                                valueError={fieldErrors("#/start_date")?.detail}
                                value={formatISO9075(new Date(), {
                                    representation: "date",
                                })}
                            />

                            <TextInput
                                type="date"
                                name="end_date"
                                label="End date"
                                id="EndDate"
                                placeholder=""
                                valueError={fieldErrors("#/end_date")?.detail}
                                value={formatISO9075(new Date(), {
                                    representation: "date",
                                })}
                            />
                        </div>

                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                            <TextInput
                                type="date"
                                name="enrollment_starts_at"
                                label="Enrollment starts at"
                                id="EnrollmentStartAt"
                                placeholder=""
                                valueError={fieldErrors(
                                    "#/enrollment_starts_at",
                                )?.detail}
                                value={formatISO9075(new Date(), {
                                    representation: "date",
                                })}
                            />

                            <TextInput
                                type="date"
                                name="enrollment_ends_at"
                                label="Enrollment ends at"
                                id="EnrollmentStartAt"
                                placeholder=""
                                valueError={fieldErrors("#/enrollment_ends_at")
                                    ?.detail}
                                value={formatISO9075(new Date(), {
                                    representation: "date",
                                })}
                            />
                        </div>

                        <TextAreaInput
                            name="description"
                            label="Description"
                            id="Description"
                            placeholder="description..."
                            valueError={fieldErrors("#/description")?.detail}
                            value=""
                        />

                        <StyledButton
                            isLoading={isAddingAcademicYear}
                            label="Create academic year"
                            title="Create Department"
                        />
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
