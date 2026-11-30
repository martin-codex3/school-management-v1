<script lang="ts">
    import ProfileCard from "#lib/components/cards/ProfileCard.svelte";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";
    import { page } from "$app/state";
    import type { PageProps } from "./$types";
    import iconBuilding from "@iconify-svelte/tabler/building";
    import iconCalendar from "@iconify-svelte/tabler/calendar";
    import iconCalendarCheck from "@iconify-svelte/tabler/calendar-check";
    import iconHash from "@iconify-svelte/tabler/hash";
    import iconMail from "@iconify-svelte/tabler/mail";
    import iconMapPin from "@iconify-svelte/tabler/map-pin";
    import iconPhone from "@iconify-svelte/tabler/phone";
    import iconPhoneCall from "@iconify-svelte/tabler/phone-call";
    import iconStar from "@iconify-svelte/tabler/star";
    import iconWorld from "@iconify-svelte/tabler/world";

    const { data }: PageProps = $props();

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
            description: "Primary email address for inquiries",
            value: data.branch.branch_email,
            name: "branch_email",
        },
        {
            icon: iconPhone,
            title: "Branch Phone",
            description: "Primary telephone contact",
            value: data.branch.branch_phone ?? "Not set",
            name: "branch_phone",
        },
        {
            icon: iconPhoneCall,
            title: "Alternative Phone",
            description: "Secondary or backup telephone contact",
            value: data.branch.alternative_phone ?? "Not set",
            name: "alternative_phone",
        },
        {
            icon: iconMapPin,
            title: "Address Line 1",
            description: "Primary street or area address",
            value: data.branch.address_line_1 ?? "Not set",
            name: "address_line_1",
        },
        {
            icon: iconMapPin,
            title: "Address Line 2",
            description: "Additional address or landmark details",
            value: data.branch.address_line_2 ?? "Not set",
            name: "address_line_2",
        },
        {
            icon: iconMapPin,
            title: "City",
            description: "City or town where the branch operates",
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
            description: "Whether this location is the main branch",
            value: data.branch.is_main_branch ?? "Not set",
            name: "is_main_branch",
        },
        {
            icon: iconCalendar,
            title: "Created Date",
            description: "Timestamp when the branch record was created",
            value: data.branch.created_date ?? "Not set",
            name: "created_date",
        },
        {
            icon: iconCalendarCheck,
            title: "Updated Date",
            description: "Timestamp when the branch record was last updated",
            value: data.branch.updated_date ?? "Not set",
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
</script>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div
        class={[
            "h-[calc(100vh-1rem)] bg-white px-5 py-5 rounded-4xl",
            toggleNavigation.togglesecondaryNavigation ? "w-4xl" : "w-full",
        ]}
    >
        <div class="h-full">
            <!-- card header -->
            <div></div>

            <!-- card body -->
            {#each branchData as branch, index (branch)}
                <ProfileCard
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
