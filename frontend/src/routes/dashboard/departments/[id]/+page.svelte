<script lang="ts">
    import type { PageProps } from "./$types";

    import { PUBLIC_BACKEND_API } from "$app/env/public";
    import { formatISO9075 } from "date-fns";
    import IconBin from "@iconify-svelte/tabler/trash";
    import BuildingIcon from "@iconify-svelte/tabler/building";
    import CategoryIcon from "@iconify-svelte/tabler/category";
    import FileDescriptionIcon from "@iconify-svelte/tabler/file-description";
    import CalendarPlusIcon from "@iconify-svelte/tabler/calendar-plus";
    import CalendarCogIcon from "@iconify-svelte/tabler/calendar-cog";
    import DepartmentDetailsCard from "#lib/components/cards/DepartmentDetailsCard.svelte";
    import UpdateDepartmentModal from "#lib/components/modals/departments/UpdateDepartmentModal.svelte";
    import DeleteDepartmentModal from "#lib/components/modals/departments/DeleteDepartmentModal.svelte";
    import IconChevronLeft from "@iconify-svelte/tabler/chevron-left";
    import { goto } from "$app/navigation";

    let { data, form }: PageProps = $props();

    interface Props {
        label: string;
        title: string;
        description: string;
        iconData: any;
        value: any;
        name: string;
    }

    const departmentData: Props[] = $derived([
        {
            label: "Department name",
            title: "Department name",
            description: "Official name of the department",
            iconData: BuildingIcon,
            value: data.department.department_name.slice(0, 20) ?? "",
            name: "department_name",
        },
        {
            label: "Department type",
            title: "Department type",
            description: "Academic or administrative category",
            iconData: CategoryIcon,
            value: data.department.department_type ?? "",
            name: "department_type",
        },
        {
            label: "Department description",
            title: "Department description",
            description: "Brief overview of department responsibilities",
            iconData: FileDescriptionIcon,
            value: data.department.department_description ?? "",
            name: "department_description",
        },
        {
            label: "Created date",
            title: "Created date",
            description: "When the department was created",
            iconData: CalendarPlusIcon,
            value:
                formatISO9075(data.department.created_date, {
                    representation: "date",
                }) ?? "",
            name: "created_date",
        },
        {
            label: "Updated date",
            title: "Updated date",
            description: "When the department was last modified",
            iconData: CalendarCogIcon,
            value:
                formatISO9075(data.department.updated_date, {
                    representation: "date",
                }) ?? "",
            name: "updated_date",
        },
    ]);

    let fieldName: string = $state("");
    let fieldLabel: string = $state("");
    let fieldValue: string | boolean | undefined | object = $state("");

    let toggleUpdateModal: boolean = $state(false);
    let toggleFileUploadingModal: boolean = $state(false);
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

    const handleOpenFileUploadingModal = () => {
        toggleFileUploadingModal = true;
    };

    const handleCloseFileUploadingModal = () => {
        toggleFileUploadingModal = false;
    };

    // for the delete modal
    const handleOpenDeleteModal = () => {
        toggleOpenDeleteModal = true;
    };

    const handleCloseDeleteModal = () => {
        toggleOpenDeleteModal = false;
    };
</script>

<div class="h-screen flex items-center justify-center overflow-hidden">
    <div
        class="relative h-[calc(100vh-1rem)] bg-primary-main-white rounded-xl w-full px-3 py-5"
    >
        <div class="h-full overflow-auto px-3 space-y-10">
            <!-- for the header -->
            <div class="flex items-start gap-5">
                <div>
                    <button
                        aria-label="back button"
                        title="Go back"
                        onclick={() => goto("/dashboard/departments")}
                        class="flex items-center justify-center p-3 rounded-full bg-primary-light-gray cursor-pointer"
                    >
                        <IconChevronLeft height="1.5em" class="shrink-0" />
                    </button>
                </div>
                <div class="flex items-start gap-3">
                    <div class="flex items-center justify-center">
                        <img
                            src={`${PUBLIC_BACKEND_API}${data.school.profile_image_path}`}
                            alt="School-Profile"
                            class="h-32 w-32 rounded-full"
                        />
                    </div>

                    <div class="space-y-2">
                        <div>
                            <h1 class="text-xl font-semibold">
                                {data.school.school_name}
                            </h1>
                            <h2 class="text-lg">{data.school.school_email}</h2>
                            <p class="text-lg text-gray-600">
                                {data.school.school_phone}
                            </p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- for the main content  -->
            <div class="space-y-1">
                {#each departmentData as department, index (department.name)}
                    <DepartmentDetailsCard
                        title={department.title}
                        name={department.name}
                        value={department.value}
                        {index}
                        Icon={department.iconData}
                        length={departmentData.length}
                        description={department.description}
                        openModal={() =>
                            handleOpenUpdateModal(
                                department.name,
                                department.value,
                                department.label,
                            )}
                    />
                {/each}
            </div>
        </div>

        <div class="absolute bottom-3 right-5">
            <button
                aria-label="delete button"
                title="Delete Academic Year"
                onclick={handleOpenDeleteModal}
                class="flex items-center justify-center p-2 gap-2 rounded-full cursor-pointer drop-shadow-sm bg-red-200/20 backdrop-blur-sm text-red-600"
            >
                <IconBin height="1.7em" class="shrink-0" />
                <span>Delete</span>
            </button>
        </div>
    </div>
</div>

<!-- for the update modal -->
{#if toggleUpdateModal}
    <UpdateDepartmentModal
        closeModal={handleCloseUpdateModal}
        name={fieldName}
        label={fieldLabel}
        fieldValue={`${fieldValue}`}
        {form}
    />
{/if}

<!-- for the delete modal -->
{#if toggleOpenDeleteModal}
    <DeleteDepartmentModal
        closeModal={handleCloseDeleteModal}
        {form}
        action="?/deleteDepartment"
        title="Delete department"
    />
{/if}
