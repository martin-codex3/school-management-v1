<script lang="ts">
    import BranchDetailsCard from "#lib/components/cards/BranchDetailsCard.svelte";
    import ProfileCard from "#lib/components/cards/ProfileCard.svelte";
    import UpdateBranchModal from "#lib/components/modals/branches/UpdateBranchModal.svelte";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import type { PageProps } from "./$types";
    import iconBuilding from "@iconify-svelte/tabler/building";
    import iconCalendar from "@iconify-svelte/tabler/calendar";
    import iconCalendarCheck from "@iconify-svelte/tabler/calendar-check";
    import iconMail from "@iconify-svelte/tabler/mail";
    import iconMapPin from "@iconify-svelte/tabler/map-pin";
    import iconPhone from "@iconify-svelte/tabler/phone";
    import iconPhoneCall from "@iconify-svelte/tabler/phone-call";
    import iconStar from "@iconify-svelte/tabler/star";
    import iconWorld from "@iconify-svelte/tabler/world";
    import { format, formatRFC7231 } from "date-fns";
    import IconTrash from "@iconify-svelte/tabler/trash";
    import { elasticInOut } from "svelte/easing";
    import { fly } from "svelte/transition";
    import DeleteModal from "#lib/components/modals/deletes/DeleteModal.svelte";

    const { data, form }: PageProps = $props();

    interface Props {
        icon: any;
        title: string;
        description: string;
        value: string | undefined | boolean | undefined;
        name: string;
    }

    let fieldName: string = $state("");
    let fieldLabel: string = $state("");
    let fieldValue: string | boolean | undefined | object = $state("");

    const branchData: Props[] = $derived([
        {
            icon: iconBuilding,
            title: "Branch Name",
            description: "Display name of the branch",
            value: data.branch.branch_name ?? "Not set",
            name: "branch_name",
        },
        {
            icon: iconMail,
            title: "Branch Email",
            description: "Primary email address",
            value: data.branch.branch_email,
            name: "branch_email",
        },
        {
            icon: iconPhone,
            title: "Branch Phone",
            description: "Primary telephone",
            value: data.branch.branch_phone ?? "Not set",
            name: "branch_phone",
        },
        {
            icon: iconPhoneCall,
            title: "Alternative Phone",
            description: "Secondary telephone contact",
            value: data.branch.alternative_phone ?? "Not set",
            name: "alternative_phone",
        },
        {
            icon: iconMapPin,
            title: "Address Line 1",
            description: "Area address",
            value: data.branch.address_line_1 ?? "Not set",
            name: "address_line_1",
        },
        {
            icon: iconMapPin,
            title: "Address Line 2",
            description: "Additional address",
            value: data.branch.address_line_2 ?? "Not set",
            name: "address_line_2",
        },
        {
            icon: iconMapPin,
            title: "City",
            description: "City or town",
            value: data.branch.city ?? "Not set",
            name: "city",
        },
        {
            icon: iconMapPin,
            title: "District",
            description: "Administrative district",
            value: data.branch.district ?? "Not set",
            name: "district",
        },
        {
            icon: iconWorld,
            title: "Nationality",
            description: "Country where the branch is located",
            value: data.branch.nationality ?? "Not set",
            name: "nationality",
        },
        {
            icon: iconStar,
            title: "Main Branch",
            description: "The main branch",
            value: data.branch.is_main_branch ?? "Not set",
            name: "is_main_branch",
        },
        {
            icon: iconCalendar,
            title: "Created Date",
            description: "Created timestamp",
            value: formatRFC7231(data.branch.created_date) ?? "Not set",
            name: "created_date",
        },
        {
            icon: iconCalendarCheck,
            title: "Updated Date",
            description: "Updated timestamp",
            value: formatRFC7231(data.branch.updated_date) ?? "Not set",
            name: "updated_date",
        },
    ]);

    let toggleUpdateModal: boolean = $state(false);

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

    // we will reformatt the dates here
    const isMainBranch = $derived(
        branchData.find((e) => e.name == "is_main_branch"),
    );

    // for deleting the branch here
    let toggleDeleteModal: boolean = $state(false);
    let isDeletingBranch: boolean = $state(false);

    const handleToggleDeleteModal = () => {
        toggleDeleteModal = true;
    };

    const handleCloseDeleteModal = () => {
        toggleDeleteModal = false;
    };
</script>

<div class="relative h-screen overflow-hidden flex items-center justify-center">
    <div
        transition:fly={{ duration: 20, y: 30, x: 10, easing: elasticInOut }}
        class={[
            "h-[calc(100vh-1rem)] bg-white px-3 py-5 rounded-4xl",
            toggleNavigation.togglesecondaryNavigation ? "w-4xl" : "w-full",
        ]}
    >
        <div class="h-full overflow-auto scrollbar-thin px-3 space-y-10">
            <!-- card header -->
            <div class="flex items-center justify-between">
                <div>
                    <h1 class="text-2xl font-semibold capitalize">
                        {`${data.branch.branch_name.slice(0, 10)}...`}
                    </h1>
                    <p class="text-lg">{data.branch.branch_email}</p>
                </div>

                <div class="flex items-center gap-5">
                    <div
                        class={[
                            isMainBranch?.value === "yes"
                                ? "bg-green-100 text-green-800 w-fit rounded-full px-5 py-2"
                                : "bg-orange-100 text-orange-800 w-fit rounded-full px-5 py-2",
                        ]}
                    >
                        <h1 class="">
                            {#if isMainBranch?.value === "yes"}
                                is main branch
                            {:else}
                                Not main branch
                            {/if}
                        </h1>
                    </div>

                    <div>
                        <form action="">
                            <button
                                aria-label="Delete Button"
                                title="Delete Branch"
                                onclick={handleToggleDeleteModal}
                                class="flex items-center justify-center gap-2 bg-red-700 rounded-full p-2 text-red-100 cursor-pointer"
                            >
                                <IconTrash height="1.5em" class="shrink-0" />
                                <span>Delete branch</span>
                            </button>
                        </form>
                    </div>
                </div>
            </div>

            <div class="space-y-2">
                <!-- card body -->
                {#each branchData as branch, index (branch)}
                    <BranchDetailsCard
                        Icon={branch.icon}
                        title={branch.title}
                        description={branch.description}
                        label={branch.title}
                        value={branch.value}
                        {index}
                        length={branchData.length}
                        openModal={() =>
                            handleOpenUpdateModal(
                                branch.name,
                                branch.value,
                                branch.title,
                            )}
                    />
                {/each}
            </div>
        </div>
    </div>
</div>

<!-- for the update modal here -->
{#if toggleUpdateModal}
    <UpdateBranchModal
        closeModal={handleCloseUpdateModal}
        label={fieldLabel}
        name={fieldName}
        fieldValue={`${fieldValue}`}
        {form}
    />
{/if}

<!-- for opening the delete and archive options -->
{#if toggleDeleteModal}
    <DeleteModal
        closeModal={handleCloseDeleteModal}
        isLoading={isDeletingBranch}
    />
{/if}
