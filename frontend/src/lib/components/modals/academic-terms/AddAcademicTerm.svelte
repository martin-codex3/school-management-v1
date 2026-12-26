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
    import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
    import SelectInput from "#lib/components/inputs/SelectInput.svelte";
    import { goto } from "$app/navigation";

    interface Props {
        closeModal: () => void;
        form: FormProp | null;
        academic_years: AcademicYearResponse[];
    }

    const { closeModal, form, academic_years }: Props = $props();

    let isAddingAcademicTerm: boolean = $state(false);
    let errorText: string = $state("");
    let academicYearErrorSummary: string = $state("");

    // we will fetch all the active academic years here
    const activeAcademicYear = $derived(
        academic_years.find(
            (academic_year) => academic_year.status === "active",
        ),
    );

    $effect(() => {
        if (form?.problem) {
            errorText = form?.problem?.title;
        }

        if (form?.problem?.detail) {
            errorText = form.problem.detail;
        }

        if (activeAcademicYear === undefined) {
            academicYearErrorSummary =
                "To create an academic term, make sure to have an active academic year!";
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
        <div class="h-full overflow-auto scrollbar-thin px-3 space-y-8">
            <div class="flex items-center justify-between">
                <h1 class="font-semibold text-2xl first-letter:capitalize">
                    add academic term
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

            {#if activeAcademicYear === undefined}
                <div
                    class="bg-orange-300 text-orange-950 rounded-xl px-5 py-2 space-y-2"
                >
                    <h1>{academicYearErrorSummary}</h1>
                    <button
                        aria-label="add academic button"
                        title="Add academic year"
                        onclick={() => goto("/dashboard/academic-years")}
                        class="bg-primary-main-white rounded-lg px-2 py-1 cursor-pointer"
                    >
                        <span class="first-letter:uppercase">
                            Add academic year
                        </span>
                    </button>
                </div>
            {/if}

            <div class="">
                <form
                    action="?/createAcademicTerm"
                    method="POST"
                    use:enhance={() => {
                        isAddingAcademicTerm = true;
                        return async ({ result, update }) => {
                            await update({ reset: false });
                            isAddingAcademicTerm = false;

                            if (result.type === "failure") {
                                toast.error(errorText);
                            }
                            if (result.type === "error") {
                                toast.error(errorText);
                            }
                            if (result.type === "success") {
                                toast.success(
                                    "Academic term added successfully",
                                );
                            }
                        };
                    }}
                >
                    <div class="form__wrapper space-y-5">
                        <div>
                            <SelectInput
                                name="academic_year_id"
                                label="Academic year"
                                id="AcademicYear"
                                placeholder=""
                                fieldError={fieldErrors("#/academic_year_id")
                                    ?.detail}
                            >
                                {#if activeAcademicYear}
                                    <option value={activeAcademicYear.id}>
                                        {activeAcademicYear.name}
                                    </option>
                                {:else}
                                    <option value="">
                                        No active academic years
                                    </option>
                                {/if}
                            </SelectInput>
                        </div>

                        <div>
                            <SelectInput
                                name="name"
                                label="Name"
                                id="Name"
                                placeholder=""
                                fieldError={fieldErrors("#/name")?.detail}
                            >
                                <option value="">Select option</option>
                                <option value="Term 1">Term 1</option>
                                <option value="Term 2">Term 2</option>
                                <option value="Term 3">Term 3</option>
                                <option value="Term 4">Term 4</option>
                            </SelectInput>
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

                        <TextAreaInput
                            name="description"
                            label="Description"
                            id="Description"
                            placeholder="description..."
                            valueError={fieldErrors("#/description")?.detail}
                            value=""
                        />

                        <StyledButton
                            isLoading={isAddingAcademicTerm}
                            label="Create academic year"
                            title="Create Department"
                        />
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
