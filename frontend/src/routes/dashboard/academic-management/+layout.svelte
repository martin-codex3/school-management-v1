<script lang="ts">
    import ClosePanelIcon from "@iconify-svelte/tabler/layout-sidebar-left-collapse";
    import ChevronRightIcon from "@iconify-svelte/tabler/chevron-right";

    import CalendarStatsIcon from "@iconify-svelte/tabler/calendar-stats";
    import CalendarTimeIcon from "@iconify-svelte/tabler/calendar-time";
    import CalendarEventIcon from "@iconify-svelte/tabler/calendar-event";
    import SchoolIcon from "@iconify-svelte/tabler/school";
    import StairsUpIcon from "@iconify-svelte/tabler/stairs-up";
    import BookIcon from "@iconify-svelte/tabler/book";
    import ChalkboardIcon from "@iconify-svelte/tabler/chalkboard";

    import { page } from "$app/state";
    import { fly, slide } from "svelte/transition";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";

    const { children } = $props();

    interface ExtraLinks {
        label: string;
        to: string;
        icon: any;
    }

    interface Props {
        label: string;
        to: string;
        icon: any;
        extraLinks?: ExtraLinks[];
    }

    const BRANCH_PATH = "/dashboard/school-management/branch";

    let toggleLink = $state(
        page.url.pathname === BRANCH_PATH ||
            page.url.pathname.startsWith(`${BRANCH_PATH}/`),
    );

    let activeLink = (path: string) =>
        page.url.pathname === path || page.url.pathname.startsWith(`${path}/`);

    const handleToggleSidePanel = () => {
        toggleNavigation.togglesecondaryNavigation =
            !toggleNavigation.togglesecondaryNavigation;
    };

    let academicManagementLinks: Props[] = [
        {
            label: "Academic years",
            to: "/dashboard/academic-management",
            icon: CalendarStatsIcon,
            extraLinks: [
                {
                    label: "Create academic year",
                    to: "/dashboard/academic-management/create-academic-year",
                    icon: BookIcon,
                },
                {
                    label: "Deleted academic year",
                    to: "/deleted-academic-years",
                    icon: BookIcon,
                },
            ],
        },
        {
            label: "Academic terms",
            to: "/dashboard/academic-management/academic-terms",
            icon: CalendarTimeIcon,
            extraLinks: [
                {
                    label: "Create academic terms",
                    to: "/dashboard/academic-management/create-academic-term",
                    icon: BookIcon,
                },
            ],
        },
        {
            label: "Academic calendar",
            to: "/dashboard/academic-management/academic-calendar",
            icon: CalendarEventIcon,
        },
        {
            label: "Educational levels",
            to: "/dashboard/academic-management/educational-levels",
            icon: SchoolIcon,
        },
        {
            label: "Grade levels",
            to: "/dashboard/academic-management/grade-levels",
            icon: StairsUpIcon,
        },
        {
            label: "Subject management",
            to: "/dashboard/academic-management/subject-management",
            icon: BookIcon,
        },
        {
            label: "Class management",
            to: "/dashboard/academic-management/class-management",
            icon: ChalkboardIcon,
        },
    ];

    const handleToggleExtraLinks = () => {
        toggleLink = !toggleLink;

        if (page.url.pathname === "/dashboard/academic-management/") {
            toggleLink = true;
        } else if (page.url.pathname !== "/dashboard/academic-management") {
            toggleLink = false;
        }
    };

    handleToggleExtraLinks();
</script>

{#if !toggleNavigation.togglesecondaryNavigation}
    <nav
        class="fixed h-screen overflow-hidden w-90 space-y-10 border-x bg-white border-gray-300 py-2 px-3"
    >
        <!-- this is for the close navigation button -->

        <div class="flex items-center justify-between">
            <div>
                <h1 class="first-letter:capitalize text-lg font-semibold">
                    academics
                </h1>
            </div>

            <div>
                <button
                    aria-label="close panel button"
                    title="Close Panel"
                    onclick={handleToggleSidePanel}
                    class="flex items-center justify-center p-2 rounded-full bg-mauve-100 cursor-pointer"
                >
                    <ClosePanelIcon height="1.5em" class="shrink-0" />
                </button>
            </div>
        </div>

        <div class="h-full overflow-auto scrollbar-thin">
            <div>
                <ul class="space-y-3">
                    {#each academicManagementLinks as link (link.label)}
                        <li>
                            {#if link.extraLinks}
                                <a
                                    href={link.to}
                                    title={link.label}
                                    onclick={handleToggleExtraLinks}
                                    class={[
                                        "flex items-center gap-3 w-full hover:bg-purple-200 hover:text-purple-950 transition duration-300 py-3 px-4 rounded-full",
                                        page.url.pathname === link.to
                                            ? "bg-purple-300 text-purple-950"
                                            : "",
                                    ]}
                                >
                                    <link.icon
                                        height="1.5em"
                                        class="shrink-0"
                                    />
                                    <span class="">{link.label}</span>
                                </a>

                                {#if toggleLink}
                                    <div
                                        in:slide={{ axis: "y", duration: 50 }}
                                        class="bg-gray-100 mx-2 rounded-tr-xl rounded-tl-xl px-4 space-y-2 py-2 rounded-bl-4xl rounded-br-4xl"
                                    >
                                        {#each link.extraLinks as child}
                                            <a
                                                href={child.to}
                                                title={child.label}
                                                class={[
                                                    "flex items-center gap-3 w-full hover:bg-purple-200 hover:text-purple-950 transition duration-300 py-2 px-4 rounded-full",
                                                    activeLink(child.to)
                                                        ? "bg-purple-200 text-purple-950"
                                                        : "",
                                                ]}
                                            >
                                                <link.icon
                                                    height="1.5em"
                                                    class="shrink-0"
                                                />
                                                <span class="">
                                                    {child.label}
                                                </span>
                                            </a>
                                        {/each}
                                    </div>
                                {/if}
                            {:else}
                                <a
                                    href={link.to}
                                    title={link.label}
                                    class={[
                                        "flex items-center gap-3 w-full hover:bg-purple-200 hover:text-purple-950 transition duration-300 py-3 px-4 rounded-full",
                                        page.url.pathname === link.to
                                            ? "bg-purple-300 text-purple-950"
                                            : "",
                                    ]}
                                >
                                    <link.icon
                                        height="1.5em"
                                        class="shrink-0"
                                    />
                                    <span class="">{link.label}</span>
                                </a>
                            {/if}
                        </li>
                    {/each}
                </ul>
            </div>
        </div>
    </nav>
{/if}

{#if toggleNavigation.togglesecondaryNavigation}
    <div class="fixed top-2 h-screen z-100">
        <button
            aria-label="close panel"
            title="Close Panel"
            onclick={handleToggleSidePanel}
            class="flex items-center bg-white justify-center p-4 rounded-tr-full rounded-br-full cursor-pointer border border-l-0 border-gray-300"
        >
            <ChevronRightIcon height="1.5em" class="shrink-0" />
        </button>
    </div>
{/if}

<main>
    <section
        class={[
            !toggleNavigation.togglesecondaryNavigation
                ? "ms-90 px-5"
                : "max-w-full px-5 ms-10",
        ]}
    >
        {@render children()}
    </section>
</main>
