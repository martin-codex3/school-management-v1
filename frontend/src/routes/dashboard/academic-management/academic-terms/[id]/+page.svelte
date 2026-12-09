<script lang="ts">
    import { goto } from "$app/navigation";
    import IconChevron from "@iconify-svelte/tabler/chevron-left";
    import type { PageProps } from "./$types";
    import { formatISO9075 } from "date-fns";
    import CalendarStatsIcon from "@iconify-svelte/tabler/calendar-stats";
    import CalendarEventIcon from "@iconify-svelte/tabler/calendar-event";
    import CalendarCheckIcon from "@iconify-svelte/tabler/calendar-check";
    import FileDescriptionIcon from "@iconify-svelte/tabler/file-description";
    import ActivityIcon from "@iconify-svelte/tabler/activity";
    import CalendarPlusIcon from "@iconify-svelte/tabler/calendar-plus";
    import CalendarCogIcon from "@iconify-svelte/tabler/calendar-cog";
    import AcademicTermDetailsCard from "#lib/components/cards/AcademicTermDetailsCard.svelte";
    import IconBin from "@iconify-svelte/tabler/trash";
    import UpdateAcademicTermModal from "#lib/components/modals/academic-terms/UpdateAcademicTermModal.svelte";
    import DeleteModal from "#lib/components/modals/branches/DeleteModal.svelte";

    const { data, form }: PageProps = $props();

    const handleNavigateBack = () => {
        goto("/dashboard/academic-management/academic-terms");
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
            value: data.academic_term.name,
            name: "name",
        },
        {
            label: "Sequence",
            title: "Academic term sequence",
            description: "Sequence",
            iconData: CalendarStatsIcon,
            value: data.academic_term.sequence,
            name: "sequence",
        },
        {
            label: "Start date",
            title: "Academic year start date",
            description: "Date for academic year",
            iconData: CalendarEventIcon,
            value: formatISO9075(data.academic_term.start_date, {
                representation: "date",
            }),
            name: "start_date",
        },
        {
            label: "End date",
            title: "Academic year end date",
            description: "Date for academic year",
            iconData: CalendarCheckIcon,
            value: formatISO9075(data.academic_term.end_date, {
                representation: "date",
            }),
            name: "end_date",
        },

        {
            label: "Description",
            title: "Academic year description",
            description: "Notes or summary",
            iconData: FileDescriptionIcon,
            value: data.academic_term.description,
            name: "description",
        },
        {
            label: "Status",
            title: "Status",
            description: "Current lifecycle status",
            iconData: ActivityIcon,
            value: data.academic_term.status,
            name: "status",
        },
        {
            label: "Created date",
            title: "Created Date",
            description: "Timestamp",
            iconData: CalendarPlusIcon,
            value: formatISO9075(data.academic_term.created_date, {
                representation: "date",
            }),
            name: "created_date",
        },
        {
            label: "Updated date",
            title: "Updated Date",
            description: "Timestamp",
            iconData: CalendarCogIcon,
            value: formatISO9075(data.academic_term.updated_date, {
                representation: "date",
            }),
            name: "updated_date",
        },
    ]);

    let fieldName: string = $state("");
    let fieldLabel: string = $state("");
    let fieldValue: string | boolean | undefined | object = $state("");

    let toggleUpdateModal: boolean = $state(false);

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

    let openDeleteModal: boolean = $state(false);

    const handleOpenDeleteModal = () => {
        openDeleteModal = true;
    };

    const handleCloseDeleteModal = () => {
        openDeleteModal = false;
    };
</script>

<svelte:head>
    <title>Academic Term Details</title>
</svelte:head>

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
                        {data.academic_term.name}
                    </h1>
                    <div class="flex items-center gap-5">
                        <p
                            class="first-letter:capitalize bg-green-100 text-green-900 rounded-xl px-3 py-2"
                        >
                            <span class="font-semibold">ends at:</span>
                            <span>
                                {formatISO9075(data.academic_term.start_date, {
                                    representation: "date",
                                })}
                            </span>
                        </p>

                        <p
                            class="first-letter:capitalize bg-orange-100 text-orange-900 rounded-xl px-3 py-2"
                        >
                            <span class="font-semibold">ends at:</span>
                            <span>
                                {formatISO9075(data.academic_term.end_date, {
                                    representation: "date",
                                })}
                            </span>
                        </p>
                    </div>
                </div>
            </div>

            <!-- for the main content here -->
            <div class="space-y-10">
                <div class="space-y-1">
                    {#each academicYearsData as academicYears, index (academicYears.name)}
                        <AcademicTermDetailsCard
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
            </div>
        </div>

        <!-- for the delete button here -->
        <div
            class="absolute bottom-3 right-0 left-0 flex items-center justify-center"
        >
            <button
                aria-label="delete button"
                title="Delete Academic Year"
                onclick={handleOpenDeleteModal}
                class="flex items-center justify-center p-2 gap-2 rounded-full cursor-pointer drop-shadow-sm bg-red-200 text-red-600"
            >
                <IconBin height="1.7em" class="shrink-0" />
                <span>Delete</span>
            </button>
        </div>
    </div>
</div>

{#if toggleUpdateModal}
    <UpdateAcademicTermModal
        closeModal={handleCloseUpdateModal}
        name={fieldName}
        label={fieldLabel}
        fieldValue={`${fieldValue}`}
        {form}
    />
{/if}

{#if openDeleteModal}
    <DeleteModal closeModal={handleCloseDeleteModal} {form} />
{/if}
