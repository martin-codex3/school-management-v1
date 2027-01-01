<script lang="ts">
    import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
    import IconChevron from "@iconify-svelte/tabler/chevron-left";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import AddEventModal from "../modals/calendar-events/AddEventModal.svelte";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";
    import type { CalendarEventResponse } from "#lib/types/calendar-event/calendar_event_response.ts";
    import { fly, slide } from "svelte/transition";
    import { goto } from "$app/navigation";

    interface Props {
        closePanel: () => void;
        academicYear: AcademicYearResponse | undefined;
        selectedCalendarDate: Date;
        form: FormProp | null;
        events: CalendarEventResponse[];
    }

    let {
        academicYear,
        selectedCalendarDate,
        form,
        events,
        closePanel,
    }: Props = $props();

    let openAddEventModal: boolean = $state(false);

    const handleOpenEventModal = () => {
        openAddEventModal = true;
    };

    const handleCloseEventModal = () => {
        openAddEventModal = false;
    };

    const getEventStatus = (status: string) => {
        switch (status) {
            case "draft":
                return "bg-orange-100 rounded-xl px-3 py-3 text-orange-950";
        }
    };
</script>

<div class="px-3">
    <div class="flex items-center gap-3">
        <div>
            <button
                aria-label="close panel button"
                onclick={closePanel}
                class="hover:bg-primary-main-gray bg-primary-light-gray transition duration-200 rounded-full p-3 cursor-pointer flex items-center justify-center"
            >
                <IconChevron height="1.5em" class="shrink-0" />
            </button>
        </div>

        <div>
            <h1 class="text-lg first-letter:uppercase font-primary-main-medium">
                {academicYear?.name}
            </h1>
            <div
                class="flex items-center gap-2 bg-primary-light-gray rounded-full p-2"
            >
                <div class="h-5 w-5 bg-green-500 rounded-full"></div>

                <h2>active academic year</h2>
            </div>
        </div>
    </div>

    <div class="space-y-2 pt-10">
        {#if events.length === 0}
            <div class="flex justify-center items-center">
                <h1 class="font-semibold text-lg first-letter:capitalize">
                    no available events
                </h1>
            </div>
        {:else}
            {#each events as event (event.id)}
                <div class={[getEventStatus(event.status), "space-y-5"]}>
                    <div class="space-y-2">
                        <h1
                            class="text-lg font-semibold first-letter:uppercase"
                        >
                            {event.title}
                        </h1>
                        <p>{event.description}</p>
                    </div>

                    <div>
                        <button
                            aria-label="more details button"
                            title="Check Details"
                            onclick={() =>
                                goto(
                                    `/dashboard/academic-calendar/${event.id}`,
                                )}
                            class="flex items-center justify-center rounded-full bg-primary-main-white px-5 py-2 cursor-pointer"
                        >
                            <span>More</span>
                        </button>
                    </div>
                </div>
            {/each}
        {/if}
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
