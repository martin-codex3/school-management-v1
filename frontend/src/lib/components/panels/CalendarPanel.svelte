<script lang="ts">
    import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
    import IconCalendar from "@iconify-svelte/tabler/calendar";
    import IconTimer from "@iconify-svelte/tabler/clock";
    import { formatISO9075 } from "date-fns";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import AddEventModal from "../modals/calendar-events/AddEventModal.svelte";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";

    interface Props {
        closePanel: () => void;
        academicYear: AcademicYearResponse | undefined;
        selectedCalendarDate: Date;
        form: FormProp | null;
    }

    let { academicYear, selectedCalendarDate, form }: Props = $props();

    let openAddEventModal: boolean = $state(false);

    const handleOpenEventModal = () => {
        openAddEventModal = true;
    };

    const handleCloseEventModal = () => {
        openAddEventModal = false;
    };
</script>

<div class="h-full relative bg-primary-main-white rounded-xl px-3 py-3">
    <!-- for the header -->
    <div
        class="bg-primary-main-blue/20 rounded-4xl px-5 py-3 text-blue-950 space-y-3"
    >
        <div class="flex items-center gap-3">
            <div
                class="bg-primary-main-blue/50 rounded-2xl p-3 w-fit text-primary-main-white"
            >
                <IconCalendar height="1.3em" class="shrink-0" />
            </div>
            <h1 class="text-lg font-primary-main-medium first-letter:uppercase">
                {academicYear?.name}
            </h1>
        </div>

        <div class="space-y-1">
            <div class="flex items-center gap-3">
                <IconTimer height="1.3em" class="shrink-0" />
                <h2 class="font-semibold first-letter:uppercase">starts at</h2>
                <p>
                    {formatISO9075(`${academicYear?.start_date}`, {
                        representation: "date",
                    })}
                </p>
            </div>

            <div class="flex items-center gap-3">
                <IconTimer height="1.3em" class="shrink-0" />
                <h2 class="font-semibold first-letter:uppercase">ends at</h2>
                <p>
                    {formatISO9075(`${academicYear?.end_date}`, {
                        representation: "date",
                    })}
                </p>
            </div>
        </div>

        <div
            class="bg-primary-main-white rounded-full px-2 py-2 flex items-center gap-2"
        >
            <div
                class="h-5 w-5 bg-green-500 rounded-full flex items-center justify-center"
            ></div>
            <h2 class="first-letter:uppercase font-semibold">
                active academic year
            </h2>
        </div>
    </div>

    <div>
        <h1>selected date {selectedCalendarDate}</h1>
    </div>

    <!-- for the add event button here -->
    <div class="absolute bottom-5 right-5 flex items-center justify-end">
        <button
            aria-label="Add Event Button"
            title="Add event"
            onclick={handleOpenEventModal}
            class="flex items-center justify-center gap-2 rounded-full cursor-pointer p-3 bg-primary-main-blue text-primary-main-white"
        >
            <IconPlus height="1.5em" class="shrink-0" />
            <span class="first-letter:uppercase">add event</span>
        </button>
    </div>
</div>

<!-- for the add calendar event modal -->
{#if openAddEventModal}
    <AddEventModal
        closeModal={handleCloseEventModal}
        selectedDate={selectedCalendarDate}
        activeAcademicYear={academicYear}
        {form}
    />
{/if}
