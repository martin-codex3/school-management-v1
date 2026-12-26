<script lang="ts">
    import type { LayoutProps } from "./$types";
    import IconActivity from "@iconify-svelte/tabler/activity";
    import IconBell from "@iconify-svelte/tabler/bell";
    import IconBook from "@iconify-svelte/tabler/book";
    import IconBooks from "@iconify-svelte/tabler/books";
    import IconBuilding from "@iconify-svelte/tabler/building";
    import IconCalendar from "@iconify-svelte/tabler/calendar";
    import IconCalendarEvent from "@iconify-svelte/tabler/calendar-event";
    import IconChartBar from "@iconify-svelte/tabler/chart-bar";
    import IconClipboardCheck from "@iconify-svelte/tabler/clipboard-check";
    import IconClock from "@iconify-svelte/tabler/clock";
    import IconCoins from "@iconify-svelte/tabler/coins";
    import IconCreditCard from "@iconify-svelte/tabler/credit-card";
    import IconFileAnalytics from "@iconify-svelte/tabler/file-analytics";
    import IconFileCertificate from "@iconify-svelte/tabler/file-certificate";
    import IconFileDescription from "@iconify-svelte/tabler/file-description";
    import IconFileInvoice from "@iconify-svelte/tabler/file-invoice";
    import IconLayoutDashboard from "@iconify-svelte/tabler/layout-dashboard";
    import IconListCheck from "@iconify-svelte/tabler/list-check";
    import IconMegaphone from "@iconify-svelte/tabler/phone-call";
    import IconMessage from "@iconify-svelte/tabler/message";
    import IconSchool from "@iconify-svelte/tabler/school";
    import IconSettings from "@iconify-svelte/tabler/settings";
    import IconSitemap from "@iconify-svelte/tabler/sitemap";
    import IconStack2 from "@iconify-svelte/tabler/stack-2";
    import IconUserCheck from "@iconify-svelte/tabler/user-check";
    import IconUsers from "@iconify-svelte/tabler/users";
    import IconUsersGroup from "@iconify-svelte/tabler/users-group";
    import IconLayoutCollapseRight from "@iconify-svelte/tabler/layout-sidebar-right-collapse";
    import IconLayoutCollapseLeft from "@iconify-svelte/tabler/layout-sidebar-left-collapse";
    import { page } from "$app/state";
    import { fly, slide } from "svelte/transition";

    let { children }: LayoutProps = $props();

    interface NavLink {
        title: string;
        to: string;
        Icon: any;
    }

    const schoolManagementLinks: NavLink[] = $state([
        {
            to: "/dashboard",
            title: "Dashboard",
            Icon: IconLayoutDashboard,
        },
        {
            to: "/dashboard/school-profile",
            title: "School profile",
            Icon: IconBuilding,
        },
        {
            to: "/dashboard/departments",
            title: "Departments",
            Icon: IconBuilding,
        },
    ]);

    // for the academic management
    const academicManagementLinks: NavLink[] = $state([
        {
            to: "/dashboard/academic-years",
            title: "Academic years",
            Icon: IconCalendar,
        },
        {
            to: "/dashboard/academic-terms",
            title: "Academic terms",
            Icon: IconCalendarEvent,
        },
        {
            to: "/dashboard/academic-calendar",
            title: "Academic calendar",
            Icon: IconListCheck,
        },
        {
            to: "/grade-levels",
            title: "Grade levels",
            Icon: IconStack2,
        },
        {
            to: "/classes",
            title: "Classes & sections",
            Icon: IconSitemap,
        },
        {
            to: "/subjects",
            title: "Subjects",
            Icon: IconBook,
        },
        {
            to: "/timetable",
            title: "Timetable",
            Icon: IconClock,
        },
    ]);

    // for the people management
    const peopleManagementLinks: NavLink[] = $state([
        {
            to: "/students",
            title: "Students",
            Icon: IconSchool,
        },
        {
            to: "/parents",
            title: "Parents / Guardians",
            Icon: IconUsersGroup,
        },
        {
            to: "/teachers",
            title: "Teachers",
            Icon: IconUsers,
        },
    ]);

    // for the academics
    const academicsLinks: NavLink[] = $state([
        {
            to: "/attendance",
            title: "Attendance",
            Icon: IconUserCheck,
        },
        {
            to: "/assessments",
            title: "Assessments",
            Icon: IconClipboardCheck,
        },
        {
            to: "/examinations",
            title: "Examinations",
            Icon: IconFileDescription,
        },
        {
            to: "/results",
            title: "Results",
            Icon: IconBooks,
        },
        {
            to: "/report-cards",
            title: "Report cards",
            Icon: IconFileCertificate,
        },
    ]);

    // for the finances
    const financesLinks: NavLink[] = $state([
        {
            to: "/fee-structures",
            title: "Fee structures",
            Icon: IconCoins,
        },
        {
            to: "/invoices",
            title: "Invoices",
            Icon: IconFileInvoice,
        },
        {
            to: "/payments",
            title: "Payments & receipts",
            Icon: IconCreditCard,
        },
        {
            to: "/financial-reports",
            title: "Financial reports",
            Icon: IconFileAnalytics,
        },
    ]);

    const communicationLinks: NavLink[] = $state([
        {
            to: "/announcements",
            title: "Announcements",
            Icon: IconMegaphone,
        },
        {
            to: "/messages",
            title: "Messages",
            Icon: IconMessage,
        },
        {
            to: "/notifications",
            title: "Notifications",
            Icon: IconBell,
        },
    ]);

    const settingsLinks: NavLink[] = $state([
        {
            to: "/reports",
            title: "Reports & analytics",
            Icon: IconChartBar,
        },
        {
            to: "/school-settings",
            title: "School settings",
            Icon: IconSettings,
        },
        {
            to: "/audit-logs",
            title: "Audit logs",
            Icon: IconActivity,
        },
    ]);

    let toggleNav: boolean = $state(false);

    const handleToggleNav = () => {
        toggleNav = !toggleNav;
    };
</script>

<svelte:head>
    <title>Dashboard</title>
</svelte:head>

<div class="main__page__wrapper">
    {#if !toggleNav}
        <nav
            class="fixed w-96 bg-primary-main-white h-screen flex flex-col items-start justify-between py-2 px-3"
        >
            <div
                class="site__logo px-4 py-3 flex items-center justify-between w-full"
            >
                <div>
                    <h1>system</h1>
                </div>

                <div>
                    <button
                        aria-label="layout-button"
                        onclick={handleToggleNav}
                        class="flex items-center p-2 rounded-full bg-primary-light-gray cursor-pointer"
                    >
                        <IconLayoutCollapseLeft
                            height="1.3em"
                            class="shrink-0"
                        />
                    </button>
                </div>
            </div>

            <div
                class="min-h-0 scrollbar-thin overflow-auto w-full px-3 py-3 space-y-5"
            >
                <!-- for the school management -->
                <div class="space-y-1">
                    <h1 class="text-sm text-gray-500 capitalize px-2">
                        school management
                    </h1>

                    <div>
                        <ul class="space-y-1">
                            {#each schoolManagementLinks as link}
                                <li>
                                    <a
                                        href={link.to}
                                        title={link.title}
                                        class={[
                                            "flex items-stretch gap-2 font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 px-2 py-1 w-full",
                                            page.url.pathname === link.to
                                                ? "bg-primary-main-blue text-primary-light-gray"
                                                : "",
                                        ]}
                                    >
                                        <link.Icon
                                            height="1.3em"
                                            class="shrink-0"
                                        />
                                        <span>{link.title}</span>
                                    </a>
                                </li>
                            {/each}
                        </ul>
                    </div>
                </div>

                <!-- for the academic management -->
                <div class="space-y-1">
                    <h1 class="text-sm text-gray-500 capitalize px-2">
                        academic management
                    </h1>

                    <div>
                        <ul class="space-y-1">
                            {#each academicManagementLinks as link}
                                <li>
                                    <a
                                        href={link.to}
                                        title={link.title}
                                        class={[
                                            "flex items-stretch gap-2 font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 px-2 py-1 w-full",
                                            page.url.pathname === link.to
                                                ? "bg-primary-main-blue text-primary-light-gray"
                                                : "",
                                        ]}
                                    >
                                        <link.Icon
                                            height="1.3em"
                                            class="shrink-0"
                                        />
                                        <span>{link.title}</span>
                                    </a>
                                </li>
                            {/each}
                        </ul>
                    </div>
                </div>

                <!-- for the people management -->
                <div class="space-y-1">
                    <h1 class="text-sm text-gray-500 capitalize px-2">
                        people management
                    </h1>

                    <div>
                        <ul class="space-y-1">
                            {#each peopleManagementLinks as link}
                                <li>
                                    <a
                                        href={link.to}
                                        title={link.title}
                                        class="flex items-stretch gap-2 font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 px-2 py-1 w-full"
                                    >
                                        <link.Icon
                                            height="1.3em"
                                            class="shrink-0"
                                        />
                                        <span>{link.title}</span>
                                    </a>
                                </li>
                            {/each}
                        </ul>
                    </div>
                </div>

                <!-- for the academics -->
                <div class="space-y-1">
                    <h1 class="text-sm text-gray-500 capitalize px-2">
                        academics
                    </h1>

                    <div>
                        <ul class="space-y-1">
                            {#each academicsLinks as link}
                                <li>
                                    <a
                                        href={link.to}
                                        title={link.title}
                                        class="flex items-stretch gap-2 font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 px-2 py-1 w-full"
                                    >
                                        <link.Icon
                                            height="1.3em"
                                            class="shrink-0"
                                        />
                                        <span>{link.title}</span>
                                    </a>
                                </li>
                            {/each}
                        </ul>
                    </div>
                </div>

                <!-- for the finances -->
                <div class="space-y-1">
                    <h1 class="text-sm text-gray-500 capitalize px-2">
                        finance management
                    </h1>

                    <div>
                        <ul class="space-y-1">
                            {#each financesLinks as link}
                                <li>
                                    <a
                                        href={link.to}
                                        title={link.title}
                                        class="flex items-stretch gap-2 font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 px-2 py-1 w-full"
                                    >
                                        <link.Icon
                                            height="1.3em"
                                            class="shrink-0"
                                        />
                                        <span>{link.title}</span>
                                    </a>
                                </li>
                            {/each}
                        </ul>
                    </div>
                </div>

                <!-- for the communications -->
                <div class="space-y-1">
                    <h1 class="text-sm text-gray-500 capitalize px-2">
                        communications
                    </h1>

                    <div>
                        <ul class="space-y-1">
                            {#each communicationLinks as link}
                                <li>
                                    <a
                                        href={link.to}
                                        title={link.title}
                                        class="flex items-stretch gap-2 font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 px-2 py-1 w-full"
                                    >
                                        <link.Icon
                                            height="1.3em"
                                            class="shrink-0"
                                        />
                                        <span>{link.title}</span>
                                    </a>
                                </li>
                            {/each}
                        </ul>
                    </div>
                </div>

                <!-- for the reports and settings -->
                <div class="space-y-1">
                    <h1 class="text-sm text-gray-500 capitalize px-2">
                        reports and settings
                    </h1>

                    <div>
                        <ul class="space-y-1">
                            {#each settingsLinks as link}
                                <li>
                                    <a
                                        href={link.to}
                                        title={link.title}
                                        class="flex items-stretch gap-2 font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 px-2 py-1 w-full"
                                    >
                                        <link.Icon
                                            height="1.3em"
                                            class="shrink-0"
                                        />
                                        <span>{link.title}</span>
                                    </a>
                                </li>
                            {/each}
                        </ul>
                    </div>
                </div>
            </div>

            <div
                class="px-2 py-2 bg-primary-main-blue/30 w-full rounded-tr-4xl rounded-tl-4xl rounded-bl-2xl rounded-br-2xl"
            >
                <div class="h-14 w-14 rounded-full bg-primary-main-blue"></div>
            </div>
        </nav>
    {:else}
        <nav
            class="fixed w-32 bg-primary-main-white h-screen flex flex-col items-center justify-between py-2 px-3"
        >
            <!-- for the site logo -->
            <div class="space-y-2">
                <div>
                    <h1>logo</h1>
                </div>
                <button
                    aria-label="layout-button"
                    onclick={handleToggleNav}
                    class="flex items-center p-2 rounded-full bg-primary-light-gray cursor-pointer"
                >
                    <IconLayoutCollapseRight height="1.5em" class="shrink-0" />
                </button>
            </div>

            <div class="">
                <ul class="space-y-3">
                    {#each academicManagementLinks as link}
                        <li>
                            <a
                                href={link.to}
                                title={link.title}
                                class={[
                                    "flex items-stretch font-primary-main-medium hover:bg-primary-main-blue/20 rounded-full hover:text-blue-950 transition duration-300 p-3 bg-primary-light-gray",
                                    page.url.pathname.startsWith(link.to)
                                        ? "bg-primary-main-blue text-primary-light-gray"
                                        : "",
                                ]}
                            >
                                <link.Icon height="1.3em" class="shrink-0" />
                            </a>
                        </li>
                    {/each}
                </ul>
            </div>

            <div>
                <h1>profile</h1>
            </div>
        </nav>
    {/if}
    <main>
        <section class={[toggleNav ? "ms-32 px-2" : "ms-96 px-2"]}>
            {@render children()}
        </section>
    </main>
</div>
