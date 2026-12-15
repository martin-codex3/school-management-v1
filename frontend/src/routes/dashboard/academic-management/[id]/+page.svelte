<script lang="ts">
    import { goto } from "$app/navigation";
    import { page } from "$app/state";
    import IconChevron from "@iconify-svelte/tabler/chevron-left";
    import type { PageProps } from "./$types";
    import { format, formatISO9075, formatRFC7231 } from "date-fns";
    import CalendarStatsIcon from "@iconify-svelte/tabler/calendar-stats";
    import CalendarEventIcon from "@iconify-svelte/tabler/calendar-event";
    import CalendarCheckIcon from "@iconify-svelte/tabler/calendar-check";
    import ClockPlayIcon from "@iconify-svelte/tabler/clock-play";
    import ClockStopIcon from "@iconify-svelte/tabler/clock-stop";
    import FileDescriptionIcon from "@iconify-svelte/tabler/file-description";
    import ActivityIcon from "@iconify-svelte/tabler/activity";
    import CalendarPlusIcon from "@iconify-svelte/tabler/calendar-plus";
    import CalendarCogIcon from "@iconify-svelte/tabler/calendar-cog";
    import AcademicYearDetailsCard from "#lib/components/cards/AcademicYearDetailsCard.svelte";
    import UpdateAcademicYearModal from "#lib/components/modals/academic-years/UpdateAcademicYearModal.svelte";
    import IconEmptyImogi from "@iconify-svelte/tabler/file-broken";
    import DeleteDepartmentModal from "#lib/components/modals/departments/DeleteDepartmentModal.svelte";

    const { data, form }: PageProps = $props();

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
            description: "Display name",
            iconData: CalendarStatsIcon,
            value: data.academic_year.name,
            name: "name",
        },
        {
            label: "Start date",
            title: "Academic year start date",
            description: "Date for academic year",
            iconData: CalendarEventIcon,
            value: formatISO9075(data.academic_year.start_date, {
                representation: "date",
            }),
            name: "start_date",
        },
        {
            label: "End date",
            title: "Academic year end date",
            description: "Date for academic year",
            iconData: CalendarCheckIcon,
            value: formatISO9075(data.academic_year.end_date, {
                representation: "date",
            }),
            name: "end_date",
        },
        {
            label: "Enrollment starts at",
            title: "Enrollment start date",
            description: "Date and time",
            iconData: ClockPlayIcon,
            value: formatISO9075(data.academic_year.enrollment_starts_at, {
                representation: "date",
            }),
            name: "enrollment_starts_at",
        },
        {
            label: "Enrollment ends at",
            title: "Enrollment end date",
            description: "Date and time",
            iconData: ClockStopIcon,
            value: formatISO9075(data.academic_year.enrollment_ends_at, {
                representation: "date",
            }),
            name: "enrollment_ends_at",
        },
        {
            label: "Description",
            title: "Academic year description",
            description: "Notes or summary",
            iconData: FileDescriptionIcon,
            value: data.academic_year.description,
            name: "description",
        },
        {
            label: "Status",
            title: "Status",
            description: "Current lifecycle status",
            iconData: ActivityIcon,
            value: data.academic_year.status,
            name: "status",
        },
        {
            label: "Created date",
            title: "Created Date",
            description: "Timestamp",
            iconData: CalendarPlusIcon,
            value: formatRFC7231(data.academic_year.created_date),
            name: "created_date",
        },
        {
            label: "Updated date",
            title: "Updated Date",
            description: "Timestamp",
            iconData: CalendarCogIcon,
            value: formatRFC7231(data.academic_year.updated_date),
            name: "updated_date",
        },
    ]);

    let fieldName: string = $state("");
    let fieldLabel: string = $state("");
    let fieldValue: string | boolean | undefined | object = $state("");

    let toggleUpdateModal: boolean = $state(false);
    let toggleOpenDeleteModal: boolean = $state(false);

    // for opening the update modal
    const handleOpenUpdateModal = (
        name: string,
        value: string | boolean | undefined | object,
        label: string,
    ) => {
        toggleUpdateModal = true;

        if (toggleUpdateModal) {
            (fieldName = name), (fieldValue = value), (fieldLabel = label);
        }
    };

    const handleCloseUpdateModal = () => {
        toggleUpdateModal = false;
    };

    // for the delete modal
    const handleOpenDeleteModal = () => {
        toggleOpenDeleteModal = true;
    };

    const handleCloseDeleteModal = () => {
        toggleOpenDeleteModal = false;
    };
</script>

<div class="h-screen flex items-center justify-center">
    <div
        class="relative h-[calc(100vh-1rem)] w-full bg-white border px-3 border-gray-300 rounded-4xl motion-preset-slide-down-sm motion-duration-150"
    >
        <div class="h-full px-5 overflow-auto scrollbar-thin space-y-10 py-4">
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
                            <span class="font-semibold">ends at:</span>
                            <span>
                                {formatRFC7231(data.academic_year.start_date)}
                            </span>
                        </p>

                        <p
                            class="first-letter:capitalize bg-orange-100 text-orange-900 rounded-xl px-3 py-2"
                        >
                            <span class="font-semibold">ends at:</span>
                            <span>
                                {formatRFC7231(data.academic_year.end_date)}
                            </span>
                        </p>
                    </div>
                </div>
            </div>

            <!-- for the main content here -->
            <div class="space-y-10">
                <div class="space-y-1">
                    {#each academicYearsData as academicYears, index (academicYears.name)}
                        <AcademicYearDetailsCard
                            title={academicYears.title}
                            value={academicYears.label === "Description"
                                ? academicYears.value.slice(0, 20)
                                : academicYears.value ||
                                    academicYears.label === "Name"
                                  ? academicYears.value.slice(0, 20)
                                  : academicYears.value}
                            label={academicYears.label}
                            {index}
                            Icon={academicYears.iconData}
                            length={academicYearsData.length}
                            description={academicYears.description}
                            openModal={() =>
                                handleOpenUpdateModal(
                                    academicYears.name,
                                    academicYears.value,
                                    academicYears.label,
                                )}
                        />
                    {/each}
                </div>

                <!-- for the associated academic terms -->
                <div class="space-y-5">
                    <div>
                        <h1 class="text-xl font-semibold capitalize">
                            academic terms
                        </h1>
                    </div>

                    <div>
                        {#if data.academic_year.academic_terms.length === 0}
                            <div
                                class="py-10 flex flex-col items-center justify-center gap-2 border-2 border-dashed rounded-xl"
                            >
                                <IconEmptyImogi
                                    height="2.5em"
                                    class="shrink-0"
                                />
                                <h1
                                    class="text-lg font-bold first-letter:capitalize"
                                >
                                    empty academic terms
                                </h1>
                            </div>
                        {:else}
                            {#each data.academic_year.academic_terms as academicTerms}
                                <div class="grid grid-cols-2 gap-5">
                                    <div>
                                        <h1>hey</h1>
                                    </div>
                                </div>
                            {/each}
                        {/if}
                    </div>
                </div>
            </div>
        </div>

        <!-- for the delete modal -->
        <div
            class="absolute bottom-5 left-0 right-0 flex items-center justify-center"
        >
            <button
                aria-label="open delete modal"
                title="Open Delete Modal"
                onclick={handleOpenDeleteModal}
                class="flex items-center justify-center bg-red-700 text-red-100 cursor-pointer rounded-full px-4 py-2 hover:bg-red-800 transition duration-200 capitalize"
            >
                <span>Open delete modal</span>
            </button>
        </div>
    </div>
</div>

{#if toggleUpdateModal}
    <UpdateAcademicYearModal
        closeModal={handleCloseUpdateModal}
        name={fieldName}
        label={fieldLabel}
        fieldValue={`${fieldValue}`}
        {form}
    />
{/if}

<!-- for the delete modal -->
<!-- for the delete modal -->
{#if toggleOpenDeleteModal}
    <DeleteDepartmentModal
        closeModal={handleCloseDeleteModal}
        {form}
        action="?/deleteAcademicYear"
        title="Delete academic year"
    />
{/if}
