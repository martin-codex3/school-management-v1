<script lang="ts">
    import {
        add,
        eachDayOfInterval,
        endOfMonth,
        endOfWeek,
        format,
        formatISO9075,
        isEqual,
        isToday,
        parse,
        startOfToday,
        startOfWeek,
    } from "date-fns";
    import IconMonth from "@iconify-svelte/tabler/calendar-month";
    import IconWeek from "@iconify-svelte/tabler/calendar-week";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconChevronLeft from "@iconify-svelte/tabler/chevron-left";
    import IconChevronRight from "@iconify-svelte/tabler/chevron-right";
    import CalendarPanel from "#lib/components/panels/CalendarPanel.svelte";
    import type { PageProps } from "./$types";
    import type { CalendarEventResponse } from "#lib/types/calendar-event/calendar_event_response.ts";

    // for the props here
    let { data, form }: PageProps = $props();

    const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

    let today = startOfToday();
    let selectedDate = $state(today);
    let currentMonth = $state(format(today, "MMM-yyyy"));
    let firstDayOfTheCurrentMonth = $derived(
        parse(currentMonth, "MMM-yyyy", new Date()),
    );
    let openSidePanel: boolean = $state(false);
    let selectedEvents: CalendarEventResponse[] = $derived([]);

    let cells = $derived(
        eachDayOfInterval({
            start: startOfWeek(firstDayOfTheCurrentMonth, { weekStartsOn: 1 }),
            end: endOfWeek(endOfMonth(firstDayOfTheCurrentMonth), {
                weekStartsOn: 1,
            }),
        }),
    );

    // for the active academic year here
    let activeAcademicYear = $derived(
        data.academic_years.find((e) => e.status === "active"),
    );

    const handleSelectedDateHandler = async (current_date: Date) => {
        selectedDate = current_date;

        if (selectedDate) {
            openSidePanel = true;
            const formattedDate = formatISO9075(selectedDate, {
                representation: "date",
            });
            // we will fetch the data here
            if (activeAcademicYear) {
                const response = await fetch(
                    `/dashboard/academic-calendar/${activeAcademicYear?.id}/${formattedDate}`,
                );

                selectedEvents = await response.json();
            }
        }
    };

    const handleClosePanel = () => {
        openSidePanel = false;
    };

    // for the next and previous months
    const shiftMonth = (months: number) => {
        let nextMonthDate = add(firstDayOfTheCurrentMonth, { months });
        currentMonth = format(nextMonthDate, "MMM-yyyy");
    };

    const handleNextMonth = () => shiftMonth(1);
    const handlePreviousMonth = () => shiftMonth(-1);
</script>

<svelte:head>
    <title>Academic calendar</title>
</svelte:head>

<div class="min-h-screen flex items-center justify-center">
    <div class="grid grid-cols-12 gap-2 w-full">
        <div
            class={[
                " bg-primary-main-white h-[calc(100vh-1rem)] rounded-xl space-y-5 py-3 flex flex-col justify-between",
                openSidePanel ? "col-span-8" : "col-span-12",
            ]}
        >
            <!-- calendar  header-->
            <div class="flex items-center justify-between px-5">
                <div></div>
                <div>
                    <button
                        aria-label="calendar label"
                        class="flex items-center justify-center bg-primary-light-gray px-3 py-2 rounded-lg text-sm font-semibold gap-3 cursor-pointer"
                    >
                        <span>
                            {format(firstDayOfTheCurrentMonth, "MMMM-yyyy")}
                        </span>
                    </button>
                </div>

                <div class="flex items-center gap-2">
                    <button
                        aria-label="Previous month"
                        title="Previous Month"
                        onclick={handlePreviousMonth}
                        class="flex items-center justify-center bg-primary-light-gray rounded-full p-2 cursor-pointer"
                    >
                        <IconChevronLeft height="1.3em" class="shrink-0" />
                    </button>

                    <button
                        aria-label="Next month"
                        title="Previous Month"
                        onclick={handleNextMonth}
                        class="flex items-center justify-center bg-primary-light-gray rounded-full p-2 cursor-pointer"
                    >
                        <IconChevronRight height="1.3em" class="shrink-0" />
                    </button>
                </div>
            </div>

            <div class="h-full overflow-auto flex flex-col px-5 py-4">
                <div class="grid grid-cols-7">
                    {#each days as day}
                        <div>
                            <h1 class="uppercase font-semibold text-sm">
                                {day}
                            </h1>
                        </div>
                    {/each}
                </div>

                <div class="grid grid-cols-7 gap-2 flex-1 auto-rows-fr">
                    {#each cells as cell}
                        {#if cell.getDay() === null}
                            <div class="rounded-xl bg-neutral-50/60"></div>
                        {:else}
                            <button
                                aria-label="calendar cell"
                                onclick={() => handleSelectedDateHandler(cell)}
                                class="flex flex-col items-start border border-primary-main-gray px-2 py-3 rounded-xl cursor-pointer"
                            >
                                <h1
                                    class={[
                                        isToday(cell)
                                            ? "text-primary-main-black bg-primary-main-blue/20"
                                            : "",
                                        isEqual(cell, selectedDate)
                                            ? "bg-gray-200"
                                            : "",
                                        "flex items-center justify-center text-sm rounded-full border border-gray-200 font-semibold",
                                    ]}
                                >
                                    <span
                                        class="flex h-8 w-8 items-center justify-center"
                                    >
                                        {cell.getDate()}
                                    </span>
                                </h1>

                                <time datetime={cell.getDate().toString()}
                                ></time>
                            </button>
                        {/if}
                    {/each}
                </div>
            </div>

            <div class="flex items-center justify-between px-5">
                <div>
                    <h1>left</h1>
                </div>

                <div class="flex items-center gap-2">
                    <button
                        aria-label="month button"
                        class="bg-primary-light-gray rounded-lg px-3 py-2 text-sm capitalize font-semibold flex items-center justify-center gap-2 cursor-pointer"
                    >
                        <IconMonth height="1.3em" class="shrink-0" />
                        <span>month</span>
                    </button>
                    <button
                        aria-label="week button"
                        class="bg-primary-light-gray rounded-lg px-3 py-2 text-sm capitalize font-semibold flex items-center justify-center gap-2 cursor-pointer"
                    >
                        <IconWeek height="1.3em" class="shrink-0" />
                        <span>month</span>
                    </button>
                </div>

                <div>
                    <button
                        aria-label="week button"
                        class="bg-primary-light-gray rounded-full p-3 capitalize font-semibold flex items-center justify-center"
                    >
                        <IconPlus height="1.3em" class="shrink-0" />
                    </button>
                </div>
            </div>
        </div>

        <!-- for the side panel -->
        <div
            class={[
                openSidePanel
                    ? "col-span-4 h-[calc(100vh-1rem)] bg-primary-main-white px-3 py-3 rounded-xl overflow-auto scrollbar-thin"
                    : "hidden",
            ]}
        >
            <!-- for the panel header -->
            <CalendarPanel
                closePanel={handleClosePanel}
                academicYear={activeAcademicYear}
                selectedCalendarDate={selectedDate}
                {form}
                events={selectedEvents}
            />
        </div>
    </div>
</div>
