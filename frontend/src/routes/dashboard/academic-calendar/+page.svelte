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
        startOfMonth,
        startOfToday,
        startOfWeek,
    } from "date-fns";
    import IconMonth from "@iconify-svelte/tabler/calendar-month";
    import IconWeek from "@iconify-svelte/tabler/calendar-week";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconChevronDown from "@iconify-svelte/tabler/chevron-down-filled";
    import IconChevronLeft from "@iconify-svelte/tabler/chevron-left";
    import IconChevronRight from "@iconify-svelte/tabler/chevron-right";
    import { toast } from "svelte-sonner";

    const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

    let today = startOfToday();
    let selectedDate = $state(today);
    let currentMonth = $state(format(today, "MMM-yyyy"));
    let firstDayOfTheCurrentMonth = $derived(
        parse(currentMonth, "MMM-yyyy", new Date()),
    );

    let cells = $derived(
        eachDayOfInterval({
            start: startOfWeek(firstDayOfTheCurrentMonth, { weekStartsOn: 1 }),
            end: endOfWeek(endOfMonth(firstDayOfTheCurrentMonth), {
                weekStartsOn: 1,
            }),
        }),
    );

    const handleSelectedDateHandler = (current_date: Date) => {
        selectedDate = current_date;

        if (selectedDate) {
            toast.info(
                `You have selected ${formatISO9075(selectedDate, { representation: "date" })}`,
            );
        }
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
    <div
        class="h-[calc(100vh-1rem)] bg-primary-main-white w-full rounded-xl flex flex-col justify-between items-stretch py-3 overflow-hidden"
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
                    <IconChevronDown height="1.3em" class="shrink-0" />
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

        <div class="flex h-full flex-1 flex-col overflow-auto px-6 py-4">
            <div class="grid grid-cols-7">
                {#each days as day}
                    <div>
                        <h1 class="uppercase font-semibold text-sm">{day}</h1>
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

                            <time datetime={cell.getDate().toString()}></time>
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
</div>
