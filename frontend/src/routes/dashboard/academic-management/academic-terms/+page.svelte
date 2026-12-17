<script lang="ts">
    import { features } from "#lib/components/tables/table_features.ts";
    import { createTable, type ColumnDef } from "@tanstack/svelte-table";
    import { format, formatISO9075 } from "date-fns";
    import type { PageProps } from "./$types";
    import DataTable from "#lib/components/tables/DataTable.svelte";
    import { toast } from "svelte-sonner";
    import { goto } from "$app/navigation";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconRefresh from "@iconify-svelte/tabler/refresh";
    import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";
    import AddAcademicTerm from "#lib/components/modals/academic-terms/AddAcademicTerm.svelte";

    const { data, form }: PageProps = $props();
    let title: string = $state("Academic Terms");

    const columns: ColumnDef<typeof features, AcademicTermResponse>[] = [
        {
            accessorKey: "name",
            header: "Name",
            sortFn: "auto",
            filterFn: "includesString",
        },

        {
            accessorKey: "start_date",
            header: "Start date",
            sortFn: "datetime",
            filterFn: "includesString",
            cell: ({ row }) => {
                return formatISO9075(row.original.start_date, {
                    representation: "date",
                });
            },
        },

        {
            accessorKey: "end_date",
            header: "End date",
            sortFn: "datetime",
            cell: ({ cell, row }) => {
                return formatISO9075(row.original.end_date, {
                    representation: "date",
                });
            },
        },

        {
            accessorKey: "status",
            header: "Status",
            filterFn: "includesString",
        },

        {
            accessorKey: "created_date",
            header: "Created date",
            sortFn: "datetime",
            cell: ({ cell, row }) => {
                return formatISO9075(row.original.created_date, {
                    representation: "date",
                });
            },
        },
    ];

    const table = createTable({
        get features() {
            return features;
        },

        get columns() {
            return columns;
        },

        get data() {
            return data.academic_terms;
        },
        enableSorting: true,
        enableMultiSort: true,
        enableColumnFilters: true,
        enableFilters: true,
        enableRowSelection: true,
        enableMultiRowSelection: false,
    });

    const selectedAcademicTerm = $derived(
        table.getSelectedRowModel().rows[0]?.original ?? null,
    );

    $effect(() => {
        if (selectedAcademicTerm) {
            toast.info(`${selectedAcademicTerm.name} Selected`);

            // we will navigate here
            goto(
                `/dashboard/academic-management/academic-terms/${selectedAcademicTerm.id}`,
                { persistState: true },
            );
        }
    });

    let toggleAcademicTerm: boolean = $state(false);

    const handleOpenAddAcademicTermModal = () => {
        toggleAcademicTerm = true;
    };

    const handleCloseAddAcademicTermModal = () => {
        toggleAcademicTerm = false;
    };
</script>

<svelte:head>
    <title>All Academic Terms</title>
</svelte:head>

<div class="">
    <DataTable table_title={title} {table}>
        <div class="flex items-center justify-between gap-10">
            <div class="flex-1">
                <input
                    type="search"
                    value={table.atoms.globalFilter.get()}
                    oninput={(e) =>
                        table.setGlobalFilter(
                            (e.target as HTMLInputElement).value,
                        )}
                    class="w-full rounded-lg ring-0 border border-gray-500"
                    placeholder="search all columns..."
                />
            </div>

            <div class="flex items-center gap-3">
                <button
                    aria-label="add new department"
                    title="Add new department"
                    onclick={handleOpenAddAcademicTermModal}
                    class="flex items-center gap-2 justify-center px-2 py-2 rounded-full cursor-pointer bg-primary-main-purple text-purple-100"
                >
                    <IconPlus height="1.3em" class="shrink-0" />
                    <span>Add academic term</span>
                </button>

                <button
                    aria-label="add new department"
                    title="Refresh data"
                    class="flex items-center justify-center p-2 rounded-full cursor-pointer bg-primary-light-gray"
                >
                    <IconRefresh height="1.3em" class="shrink-0" />
                </button>
            </div>
        </div>
    </DataTable>
</div>

{#if toggleAcademicTerm}
    <AddAcademicTerm
        closeModal={handleCloseAddAcademicTermModal}
        {form}
        academic_years={data.academic_years}
    />
{/if}
