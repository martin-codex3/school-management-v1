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
            to: "/departments",
            title: "Departments",
            Icon: IconBuilding,
        },
    ]);

    // for the academic management
    const academicManagementLinks: NavLink[] = $state([
        {
            to: "/academic-years",
            title: "Academic years",
            Icon: IconCalendar,
        },
        {
            to: "/academic-terms",
            title: "Academic terms",
            Icon: IconCalendarEvent,
        },
        {
            to: "/academic-calendar",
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
</script>

<svelte:head>
    <title>Dashboard</title>
</svelte:head>

<div class="main__page__wrapper">
    <nav
        class="fixed w-96 bg-primary-main-white h-screen flex flex-col items-start justify-between py-2 px-5"
    >
        <div class="site__logo">
            <h1>logo</h1>
        </div>

        <div class="min-h-0 scrollbar-thin overflow-auto">
            <h1>links</h1>
        </div>

        <div>
            <h1>profile</h1>
        </div>
    </nav>
    <main>
        <section class="ms-96">
            {@render children()}
        </section>
    </main>
</div>
