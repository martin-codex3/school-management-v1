<script lang="ts">
    import SchoolDetailsCard from "#lib/components/cards/SchoolDetailsCard.svelte";
    import type { PageProps } from "./$types";
    import IconImage from "@iconify-svelte/tabler/photo";
    import IdIcon from "@iconify-svelte/tabler/id";
    import SchoolIcon from "@iconify-svelte/tabler/school";
    import CategoryIcon from "@iconify-svelte/tabler/category";
    import MailIcon from "@iconify-svelte/tabler/mail";
    import PhoneIcon from "@iconify-svelte/tabler/phone";
    import MapPinIcon from "@iconify-svelte/tabler/map-pin";
    import BuildingCommunityIcon from "@iconify-svelte/tabler/building-community";
    import FlagIcon from "@iconify-svelte/tabler/flag";
    import WorldIcon from "@iconify-svelte/tabler/world";
    import FileCertificateIcon from "@iconify-svelte/tabler/file-certificate";
    import BarcodeIcon from "@iconify-svelte/tabler/barcode";
    import FileDescriptionIcon from "@iconify-svelte/tabler/file-description";
    import SettingsIcon from "@iconify-svelte/tabler/settings";
    import TagIcon from "@iconify-svelte/tabler/tag";
    import MailPlusIcon from "@iconify-svelte/tabler/mail-plus";
    import BriefcaseIcon from "@iconify-svelte/tabler/briefcase";
    import UserCheckIcon from "@iconify-svelte/tabler/user-check";
    import AtIcon from "@iconify-svelte/tabler/at";
    import DeviceMobileIcon from "@iconify-svelte/tabler/device-mobile";
    import CompassIcon from "@iconify-svelte/tabler/compass";
    import MapIcon from "@iconify-svelte/tabler/map";
    import MailboxIcon from "@iconify-svelte/tabler/mailbox";

    let { data }: PageProps = $props();

    interface Props {
        label: string;
        title: string;
        description: string;
        iconData: any;
        value: any;
        name: string;
    }

    const schoolData: Props[] = $derived([
        {
            label: "ID",
            title: "School ID",
            description: "Unique identifier for the school",
            iconData: IdIcon,
            value: data.school.id,
            name: "id",
        },
        {
            label: "School name",
            title: "School name",
            description: "Official name of the school",
            iconData: SchoolIcon,
            value: data.school.school_name,
            name: "school_name",
        },
        {
            label: "School type",
            title: "School type",
            description: "Category or level of the institution",
            iconData: CategoryIcon,
            value: data.school.school_type,
            name: "school_type",
        },
        {
            label: "School email",
            title: "School email",
            description: "Primary email address for the school",
            iconData: MailIcon,
            value: data.school.school_email,
            name: "school_email",
        },
        {
            label: "School phone",
            title: "School phone",
            description: "Primary telephone number for the school",
            iconData: PhoneIcon,
            value: data.school.school_phone,
            name: "school_phone",
        },
        {
            label: "Address",
            title: "School address",
            description: "Physical street address of the school",
            iconData: MapPinIcon,
            value: data.school.address,
            name: "address",
        },
        {
            label: "City",
            title: "City",
            description: "City where the school is located",
            iconData: BuildingCommunityIcon,
            value: data.school.city,
            name: "city",
        },
        {
            label: "Country",
            title: "Country",
            description: "Country where the school operates",
            iconData: FlagIcon,
            value: data.school.country,
            name: "country",
        },
        {
            label: "Website URL",
            title: "Website URL",
            description: "Official website link for the school",
            iconData: WorldIcon,
            value: data.school.website_url ?? "Not set",
            name: "website_url",
        },
        {
            label: "Registration number",
            title: "Registration number",
            description: "Official registration or accreditation number",
            iconData: FileCertificateIcon,
            value: data.school.registration_number ?? "Not set",
            name: "registration_number",
        },
        {
            label: "School code",
            title: "School code",
            description: "Internal or regulatory school identifier code",
            iconData: BarcodeIcon,
            value: data.school.school_code ?? "Not set",
            name: "school_code",
        },
        {
            label: "Description",
            title: "School description",
            description: "Overview or summary of the school",
            iconData: FileDescriptionIcon,
            value: data.school.description ?? "Not set",
            name: "description",
        },
        {
            label: "Settings",
            title: "School settings",
            description: "Configuration options for the school",
            iconData: SettingsIcon,
            value: data.school.settings,
            name: "settings",
        },
        {
            label: "Display name",
            title: "Display name",
            description: "Public display name shown across the portal",
            iconData: TagIcon,
            value: data.school.display_name ?? "Not set",
            name: "display_name",
        },
        {
            label: "Secondary email",
            title: "Secondary email",
            description: "Backup or alternative contact email",
            iconData: MailPlusIcon,
            value: data.school.secondary_email ?? "Not set",
            name: "secondary_email",
        },
        {
            label: "Ownership type",
            title: "Ownership type",
            description: "Public, private, faith-based, or board ownership",
            iconData: BriefcaseIcon,
            value: data.school.ownership_type ?? "Not set",
            name: "ownership_type",
        },
        {
            label: "Official contact person",
            title: "Official contact person",
            description: "Primary administrator or representative",
            iconData: UserCheckIcon,
            value: data.school.official_contact_person ?? "Not set",
            name: "official_contact_person",
        },
        {
            label: "Contact person email",
            title: "Contact person email",
            description: "Email address of the official contact person",
            iconData: AtIcon,
            value: data.school.contact_person_email ?? "Not set",
            name: "contact_person_email",
        },
        {
            label: "Contact person phone",
            title: "Contact person phone",
            description: "Phone number of the official contact person",
            iconData: DeviceMobileIcon,
            value: data.school.contact_person_phone ?? "Not set",
            name: "contact_person_phone",
        },
        {
            label: "District",
            title: "District",
            description: "Administrative district of the school",
            iconData: CompassIcon,
            value: data.school.district ?? "Not set",
            name: "district",
        },
        {
            label: "Region",
            title: "Region",
            description: "Geographic or administrative region",
            iconData: MapIcon,
            value: data.school.region ?? "Not set",
            name: "region",
        },
        {
            label: "Postal code",
            title: "Postal code",
            description: "Postal or mail box code",
            iconData: MailboxIcon,
            value: data.school.postal_code ?? "Not set",
            name: "postal_code",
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
</script>

<div class="h-screen flex items-center justify-center overflow-hidden">
    <div
        class="h-[calc(100vh-1rem)] bg-primary-white rounded-4xl w-full px-3 py-5"
    >
        <div class="h-full overflow-auto px-3 space-y-10">
            <!-- for the header -->
            <div class="flex items-center justify-between">
                <div class="flex items-start gap-3">
                    <div
                        class="h-28 w-28 rounded-full bg-primary-main-purple flex items-center justify-center text-primary-white"
                    >
                        <h1>ST</h1>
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

                        <div>
                            <button
                                aria-label="update profile modal"
                                title="Open Modal"
                                class="flex items-center justify-center bg-green-200 text-green-900 rounded-full px-4 py-2 font-semibold gap-2 capitalize"
                            >
                                <IconImage height="1.5em" class="shrink-0" />
                                <span>upload school logo</span>
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <!-- for the main content  -->
            <div class="space-y-1">
                {#each schoolData as school, index (school.name)}
                    <SchoolDetailsCard
                        title={school.title}
                        name={school.name}
                        value={school.label === "Description"
                            ? school.value.slice(0, 20)
                            : school.value || school.label === "Name"
                              ? `${school.value.slice(0, 20)}...`
                              : school.value}
                        {index}
                        Icon={school.iconData}
                        length={schoolData.length}
                        description={school.description}
                        openModal={() =>
                            handleOpenUpdateModal(
                                school.name,
                                school.value,
                                school.label,
                            )}
                    />
                {/each}
            </div>
        </div>
    </div>
</div>
