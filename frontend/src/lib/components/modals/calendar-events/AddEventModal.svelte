<script lang="ts">
    import SelectInput from "#lib/components/inputs/SelectInput.svelte";
    import TextAreaInput from "#lib/components/inputs/TextAreaInput.svelte";
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import Iconclose from "@iconify-svelte/tabler/x";
    import IconPlus from "@iconify-svelte/tabler/plus";

    interface Props {
        closeModal: () => void;
    }

    const { closeModal }: Props = $props();
</script>

<div>
    <div
        class="inset-0 fixed bg-black/30 z-50 flex items-center justify-center px-5 lg:px-5"
    >
        <div
            class="bg-primary-main-white rounded-4xl px-3 py-5 max-w-lg w-full h-[calc(100vh-2rem)]"
        >
            <!-- for the header modal -->
            <div class="overflow-auto scrollbar-thin h-full px-5 space-y-10">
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
                        class="flex items-center justify-center"
                    >
                        <Iconclose height="1.5em" class="shrink-0" />
                    </button>
                </div>

                <!-- for the main form content -->
                <div>
                    <form action="">
                        <div class="form__wrapper space-y-5">
                            <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                                <div>
                                    <TextInput
                                        type="text"
                                        label="Title"
                                        id="Title"
                                        placeholder=""
                                        value=""
                                        name="title"
                                        valueError=""
                                    />
                                </div>

                                <div>
                                    <SelectInput
                                        label="Event type"
                                        id="EventType"
                                        placeholder=""
                                        name="event_type"
                                        fieldError=""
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
                                        valueError=""
                                    />
                                </div>

                                <div>
                                    <SelectInput
                                        label="Audience"
                                        id="Audience"
                                        placeholder=""
                                        name="audience"
                                        fieldError=""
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
                                        valueError=""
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
                                        valueError=""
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
                                        valueError=""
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
                                        valueError=""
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
                                        valueError=""
                                    />
                                </div>
                            </div>

                            <div>
                                <button
                                    aria-label="Add Event Button"
                                    title="Add event"
                                    class="flex items-center justify-center gap-2 rounded-full cursor-pointer p-3 bg-primary-main-blue text-primary-main-white"
                                >
                                    <IconPlus height="1.5em" class="shrink-0" />
                                    <span class="first-letter:uppercase">
                                        add event
                                    </span>
                                </button>
                            </div>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
