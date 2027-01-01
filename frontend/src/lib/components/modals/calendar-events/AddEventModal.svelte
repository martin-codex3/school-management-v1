<script lang="ts">
    import SelectInput from "#lib/components/inputs/SelectInput.svelte";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import Iconclose from "@iconify-svelte/tabler/x";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import { fade, fly } from "svelte/transition";
    import { format, formatISO9075 } from "date-fns";
    import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";
    import LoadingSvg from "@iconify-svelte/svg-spinners/180-ring";

    interface Props {
        closeModal: () => void;
        selectedDate: Date;
        activeAcademicYear: AcademicYearResponse | undefined;
        form: FormProp | null;
    }

    const { closeModal, selectedDate, activeAcademicYear, form }: Props =
        $props();

    let isAddingEvent: boolean = $state(false);
    let errorText: string = $state("");

    $effect(() => {
        if (form?.problem) {
            errorText = form.problem.title;
        }

        if (form?.problem?.detail) {
            errorText = form.problem.detail;
        }
    });

    // for the field errors
    let fieldError = $derived((field: string) => {
        return form?.problem?.errors?.find((e) => field === e.pointer);
    });
</script>

<div>
    <div
        in:fade={{ duration: 300 }}
        out:fade={{ duration: 300 }}
        class="inset-0 fixed bg-black/30 z-50 flex items-center justify-center px-5 lg:px-5"
    >
        <div
            in:fly={{ y: -100, duration: 300 }}
            out:fly={{ y: 100, duration: 300 }}
            class="bg-primary-main-white rounded-4xl px-3 py-5 max-w-lg w-full h-[calc(100vh-2rem)]"
        >
            <!-- for the header modal -->
            <div class="overflow-auto scrollbar-thin h-full px-5 space-y-6">
                <div class="flex items-center justify-between">
                    <h1
                        class="text-2xl font-primary-main-medium first-letter:capitalize"
                    >
                        add event
                    </h1>

                    <button
                        aria-label="close modal"
                        title="Close modal"
                        onclick={closeModal}
                        class="flex items-center justify-center cursor-pointer hover:bg-primary-light-gray rounded-full p-3 transition duration-200"
                    >
                        <Iconclose height="1.5em" class="shrink-0" />
                    </button>
                </div>

                <!-- for the selected date here -->
                <div
                    class="bg-green-200 text-green-900 rounded-full px-5 py-2 flex items-center justify-center w-fit"
                >
                    <h1
                        class="flex items-center gap-2 font-primary-main-medium"
                    >
                        <span>Selected date</span>
                        <span>
                            {formatISO9075(selectedDate, {
                                representation: "date",
                            })}
                        </span>
                    </h1>
                </div>

                <!-- for the main form content -->
                <div>
                    <form
                        action="?/createCalendarEvent"
                        method="POST"
                        use:enhance={() => {
                            isAddingEvent = true;
                            return async ({ update, result }) => {
                                await update({ reset: false });
                                isAddingEvent = false;

                                if (result.type === "error") {
                                    toast.error(errorText);
                                }

                                if (result.type === "failure") {
                                    toast.error(errorText);
                                }

                                if (result.type === "success") {
                                    toast.success(
                                        "Calendar event added successfully",
                                    );
                                }
                            };
                        }}
                    >
                        <div class="form__wrapper space-y-5">
                            <input
                                type="text"
                                value={formatISO9075(selectedDate, {
                                    representation: "date",
                                })}
                                hidden
                                name="selected_date"
                            />
                            {#if activeAcademicYear}
                                <input
                                    type="text"
                                    value={activeAcademicYear.id}
                                    hidden
                                    name="academic_year_id"
                                />
                            {/if}
                            <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                                <div>
                                    <TextInput
                                        type="text"
                                        label="Title"
                                        id="Title"
                                        placeholder=""
                                        value=""
                                        name="title"
                                        valueError={fieldError("#/title")
                                            ?.detail}
                                    />
                                </div>

                                <div>
                                    <SelectInput
                                        label="Event type"
                                        id="EventType"
                                        placeholder=""
                                        name="event_type"
                                        fieldError={fieldError("#/event_type")
                                            ?.detail}
                                    >
                                        <option value="">Select option</option>
                                        <option value="SchoolHoliday">
                                            SchoolHoliday
                                        </option>
                                        <option value="PublicHoliday">
                                            PublicHoliday
                                        </option>
                                        <option value="Examination">
                                            Examination
                                        </option>
                                        <option value="Assessment">
                                            Assessment
                                        </option>
                                        <option value="SchoolEvent">
                                            SchoolEvent
                                        </option>
                                        <option value="Sports">Sports</option>
                                        <option value="ParentMeetings">
                                            ParentMeeting
                                        </option>
                                        <option value="StaffMeeting">
                                            StaffMeeting
                                        </option>
                                        <option value="Admission">
                                            Admission
                                        </option>
                                        <option value="Enrollment">
                                            Enrollment
                                        </option>
                                        <option value="StaffDevelopment">
                                            StaffDevelopment
                                        </option>
                                        <option value="ResultsPublication">
                                            ResultsPublication
                                        </option>
                                        <option value="Other">Other</option>
                                    </SelectInput>
                                </div>
                            </div>

                            <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                                <div>
                                    <TextInput
                                        type="text"
                                        label="Location"
                                        id="Location"
                                        placeholder=""
                                        value=""
                                        name="location"
                                        valueError={fieldError("#/location")
                                            ?.detail}
                                    />
                                </div>

                                <div>
                                    <SelectInput
                                        label="Audience"
                                        id="Audience"
                                        placeholder=""
                                        name="audience"
                                        fieldError={fieldError("#/audience")
                                            ?.detail}
                                    >
                                        <option value="">Select option</option>
                                        <option value="Everyone">
                                            Everyone
                                        </option>
                                        <option value="Staff"> Staff </option>
                                        <option value="Teachers">
                                            Teachers
                                        </option>
                                        <option value="Parents">
                                            Parents
                                        </option>
                                        <option value="Students">
                                            Students
                                        </option>
                                        <option value="Specific grade">
                                            Specific grade
                                        </option>
                                    </SelectInput>
                                </div>
                            </div>

                            <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                                <div>
                                    <TextInput
                                        type="date"
                                        label="Start date"
                                        id="StartDate"
                                        placeholder=""
                                        value=""
                                        name="start_date"
                                        valueError={fieldError("#/start_date")
                                            ?.detail}
                                    />
                                </div>

                                <div>
                                    <TextInput
                                        type="date"
                                        label="End date"
                                        id="EndDate"
                                        placeholder=""
                                        value=""
                                        name="end_date"
                                        valueError={fieldError("#/end_date")
                                            ?.detail}
                                    />
                                </div>
                            </div>

                            <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                                <div>
                                    <TextInput
                                        type="time"
                                        label="Starting time"
                                        id="StartingTime"
                                        placeholder=""
                                        value=""
                                        name="starting_time"
                                        valueError={fieldError(
                                            "#/starting_time",
                                        )?.detail}
                                    />
                                </div>

                                <div>
                                    <TextInput
                                        type="time"
                                        label="Ending time"
                                        id="EndingTime"
                                        placeholder=""
                                        value=""
                                        name="ending_time"
                                        valueError={fieldError("#/ending_time")
                                            ?.detail}
                                    />
                                </div>
                            </div>

                            <div class="">
                                <div>
                                    <TextAreaInput
                                        label="Description"
                                        id="Description"
                                        placeholder=""
                                        value=""
                                        name="description"
                                        valueError={fieldError("#/description")
                                            ?.detail}
                                    />
                                </div>
                            </div>

                            <div>
                                <button
                                    aria-label="Add Event Button"
                                    title="Add event"
                                    class="flex items-center justify-center gap-2 rounded-full cursor-pointer p-3 bg-primary-main-blue text-primary-main-white w-48"
                                >
                                    {#if isAddingEvent}
                                        <LoadingSvg height="1.3em" />
                                        <span>Processing...</span>
                                    {:else}
                                        <IconPlus
                                            height="1.5em"
                                            class="shrink-0"
                                        />
                                        <span class="first-letter:uppercase">
                                            add event
                                        </span>
                                    {/if}
                                </button>
                            </div>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
