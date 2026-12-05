<script lang="ts">
    import { goto } from "$app/navigation";
    import { page } from "$app/state";
    import IconChevron from "@iconify-svelte/tabler/chevron-left";
    import type { PageProps } from "./$types";
    import { format, formatRFC7231 } from "date-fns";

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

    const academicYearsData = $derived();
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
