<script lang="ts">
    import { goto } from "$app/navigation";
    import { page } from "$app/state";
    import IconChevron from "@iconify-svelte/tabler/chevron-left";
    import type { PageProps } from "./$types";
    import { format, formatRFC7231 } from "date-fns";
    import CalendarStatsIcon from "@iconify-svelte/tabler/calendar-stats";
    import CalendarEventIcon from "@iconify-svelte/tabler/calendar-event";
    import CalendarCheckIcon from "@iconify-svelte/tabler/calendar-check";
    import ClockPlayIcon from "@iconify-svelte/tabler/clock-play";
    import ClockStopIcon from "@iconify-svelte/tabler/clock-stop";
    import FileDescriptionIcon from "@iconify-svelte/tabler/file-description";
    import ActivityIcon from "@iconify-svelte/tabler/activity";
    import CalendarPlusIcon from "@iconify-svelte/tabler/calendar-plus";
    import CalendarCogIcon from "@iconify-svelte/tabler/calendar-cog";

    const { data }: PageProps = $props();

    const handleNavigateBack = () => {
        goto("/dashboard/academic-management");
    };

    interface Props {
        label: string;
        title: string;
        description: string;
        iconData: any;
        value: any;
        name: string;
    }

    const academicYearsData: Props[] = $derived([
        {
            label: "Name",
            title: "Academic year name",
            description: "Display name or label for the academic year",
            iconData: CalendarStatsIcon,
            value: data.academic_year.name,
            name: "name",
        },
        {
            label: "Start date",
            title: "Academic year start date",
            description: "Date when the academic year begins",
            iconData: CalendarEventIcon,
            value: data.academic_year.start_date,
            name: "start_date",
        },
        {
            label: "End date",
            title: "Academic year end date",
            description: "Date when the academic year concludes",
            iconData: CalendarCheckIcon,
            value: data.academic_year.end_date,
            name: "end_date",
        },
        {
            label: "Enrollment starts at",
            title: "Enrollment start date",
            description: "Date and time when student enrollment opens",
            iconData: ClockPlayIcon,
            value: data.academic_year.enrollment_starts_at,
            name: "enrollment_starts_at",
        },
        {
            label: "Enrollment ends at",
            title: "Enrollment end date",
            description: "Date and time when student enrollment closes",
            iconData: ClockStopIcon,
            value: data.academic_year.enrollment_ends_at,
            name: "enrollment_ends_at",
        },
        {
            label: "Description",
            title: "Academic year description",
            description: "Notes or summary for the academic year",
            iconData: FileDescriptionIcon,
            value: data.academic_year.description,
            name: "description",
        },
        {
            label: "Status",
            title: "Academic year status",
            description: "Current lifecycle status of the academic year",
            iconData: ActivityIcon,
            value: data.academic_year.status,
            name: "status",
        },
        {
            label: "Created date",
            title: "Created date",
            description: "Timestamp when the record was created",
            iconData: CalendarPlusIcon,
            value: data.academic_year.created_date,
            name: "created_date",
        },
        {
            label: "Updated date",
            title: "Last updated date",
            description: "Timestamp when the record was last modified",
            iconData: CalendarCogIcon,
            value: data.academic_year.updated_date,
            name: "updated_date",
        },
    ]);
</script>

<div class="h-screen flex items-center justify-center">
    <div
        class="h-[calc(100vh-1rem)] w-full bg-white border px-5 py-4 border-gray-300 rounded-4xl"
    >
        <!-- for the header -->
        <div class="flex items-center gap-5">
            <button
                aria-label="back button"
                title="Go Back"
                onclick={handleNavigateBack}
                class="flex items-center justify-center p-3 rounded-full bg-gray-100 cursor-pointer hover:bg-gray-200 transition duration-200"
            >
                <IconChevron height="1.5em" class="shrink-0" />
            </button>

            <!-- for the content here -->
            <div class="space-y-2">
                <h1 class="font-semibold text-xl first-letter:uppercase">
                    {data.academic_year.name}
                </h1>
                <div class="flex items-center gap-5">
                    <p
                        class="first-letter:capitalize bg-green-100 text-green-900 rounded-xl px-3 py-2"
                    >
                        starts at: {formatRFC7231(
                            data.academic_year.start_date,
                        )}
                    </p>

                    <p
                        class="first-letter:capitalize bg-orange-100 text-orange-900 rounded-xl px-3 py-2"
                    >
                        ends at: {formatRFC7231(data.academic_year.start_date)}
                    </p>
                </div>
            </div>
        </div>
    </div>
</div>
