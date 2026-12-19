<script lang="ts">
    import {
        eachDayOfInterval,
        eachMonthOfInterval,
        endOfMonth,
        startOfDay,
        startOfMonth,
        startOfToday,
    } from "date-fns";

    // we will start working with the dates here
    // we will first get the first date of the month here
    let today = startOfToday();
    let newDays = eachDayOfInterval({
        start: startOfMonth(today),
        end: endOfMonth(today),
    });
</script>

<div class="min-h-screen flex items-center justify-center">
    <div class="grid grid-cols-12 h-[calc(100vh-1rem)] w-full">
        <div
            class="col-span-8 bg-primary-white border border-gray-300 rounded-4xl w-full"
        >
            <!-- for the calendar header -->
            <div class="grid grid-cols-7">
                {#each newDays as date}
                    <button aria-label="calendar button">
                        {date.getDate()}
                    </button>
                {/each}
            </div>
        </div>
    </div>
</div>
