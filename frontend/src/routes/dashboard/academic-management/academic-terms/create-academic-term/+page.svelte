<script lang="ts">
    import StyledButton from "#lib/components/buttons/StyledButton.svelte";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import type { PageProps } from "./$types";
    import { formatISO9075 } from "date-fns";
    import SelectInput from "#lib/components/inputs/SelectInput.svelte";

    let isCreatingAcademic: boolean = $state(false);

    const { form, data }: PageProps = $props();

    let errorText: string = $state("");

    $effect(() => {
        if (form?.problem?.title) {
            errorText = form?.problem?.title;
        }

        if (form?.problem?.detail) {
            errorText = form.problem.detail;
        }
    });

    const fieldErrors = $derived((field: string) => {
        return form?.problem?.errors?.find((e) => field === e.pointer);
    });

    const newDate = new Date();

    const currentDate = $derived(
        formatISO9075(newDate, { representation: "date" }),
    );

    // we will filter only the academic years with the active status
    const activeAcademicYears = $derived(
        data?.academic_years?.filter(
            (academic) => academic.status === "active",
        ),
    );

    $effect(() => {
        $inspect(activeAcademicYears);
    });
</script>

<svelte:head>
    <title>Create Academic Term</title>
</svelte:head>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div
        class="bg-white rounded-4xl w-full h-[calc(100vh-1rem)] border border-gray-300 overflow-auto px-5"
    >
        <div class="h-full scrollbar-thin overflow-auto px-5 space-y-10 py-5">
            <div class="">
                <h1 class="text-xl font-semibold capitalize">
                    create academic term
                </h1>
            </div>

            <!-- for the form here -->
            <div class="">
                <form
                    action="?/createAcademicTerm"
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
                        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
                            <TextInput
                                type="text"
                                name="name"
                                valueError={fieldErrors("#/name")?.detail}
                                placeholder=""
                                value=""
                                label="Name"
                                id="Name"
                            />

                            <SelectInput
                                name="academic_year_id"
                                fieldError={fieldErrors("#/academic_year_id")
                                    ?.detail}
                                placeholder=""
                                label="Academic year"
                                id="AcademicYear"
                            >
                                {#if activeAcademicYears.length === 0}
                                    <option value="">
                                        Empty academic years
                                    </option>
                                {:else}
                                    {#each activeAcademicYears as academicYear}
                                        <option value={academicYear.id}>
                                            {academicYear.name}
                                        </option>
                                    {/each}
                                {/if}
                            </SelectInput>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
                            <TextInput
                                type="date"
                                name="start_date"
                                valueError={fieldErrors("#/start_date")?.detail}
                                placeholder=""
                                value={currentDate}
                                label="Start date"
                                id="Start date"
                            />

                            <TextInput
                                type="date"
                                name="end_date"
                                valueError={fieldErrors("#/end_date")?.detail}
                                placeholder=""
                                value={currentDate}
                                label="End date"
                                id="End Date"
                            />
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-1 gap-5">
                            <TextInput
                                type="text"
                                name="sequence"
                                valueError={fieldErrors("#/sequence")?.detail}
                                placeholder=""
                                value=""
                                label="Term sequence"
                                id="Sequence"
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
                            label="Create Term"
                        />
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
