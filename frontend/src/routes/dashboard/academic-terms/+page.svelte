<script lang="ts">
    import { features } from "#lib/components/tables/table_features.ts";
    import {
        createTable,
        FlexRender,
        type ColumnDef,
    } from "@tanstack/svelte-table";
    import { formatISO9075 } from "date-fns";
    import type { PageProps } from "./$types";
    import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
    import { toast } from "svelte-sonner";
    import { goto } from "$app/navigation";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconRefresh from "@iconify-svelte/tabler/refresh";
    import AddAcademicYear from "#lib/components/modals/academic-years/AddAcademicYear.svelte";
    import IconArrowsUpDown from "@iconify-svelte/tabler/arrows-up-down";
    import IconSortAscending from "@iconify-svelte/tabler/sort-ascending";
    import IconSortDescensing from "@iconify-svelte/tabler/sort-descending";
    import IconSearch from "@iconify-svelte/tabler/refresh";
    import IconChevronLeft from "@iconify-svelte/tabler/chevron-left";
    import IconChevronRight from "@iconify-svelte/tabler/chevron-right";
    import AddAcademicTerm from "#lib/components/modals/academic-terms/AddAcademicTerm.svelte";
    import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";

    const { data, form }: PageProps = $props();
    let title: string = $state("Academic years");

    const columns: ColumnDef<typeof features, AcademicTermResponse>[] = [
        {
            accessorKey: "name",
            header: "Name",
            sortFn: "auto",
            filterFn: "includesString",
            cell: ({ row }) => {
                return `${row.original.name.slice(0, 15)} ...`;
            },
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
            cell: ({ row }) => {
                return formatISO9075(row.original.end_date, {
                    representation: "date",
                });
            },
        },

        {
            accessorKey: "status",
            header: "Status",
            sortFn: "alphaNumeric",
            filterFn: "includesString",
        },

        {
            accessorKey: "created_date",
            header: "Created date",
            sortFn: "datetime",
            cell: ({ row }) => {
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

    const selectedAcademicYear = $derived(
        table.getSelectedRowModel().rows[0]?.original ?? null,
    );

    $effect(() => {
        if (selectedAcademicYear) {
            toast.info(`${selectedAcademicYear.name} Selected`);

            // we will navigate here
            goto(`/dashboard/academic-terms/${selectedAcademicYear.id}`, {
                replace: false,
            });
        }
    });

    const allPagesCount: number[] = [10, 20, 30, 40, 50];

    let toggleAcademicTerm: boolean = $state(false);

    const handleOpenAddAcademicYearModal = () => {
        toggleAcademicTerm = true;
    };

    const handleCloseAcademicTermModal = () => {
        toggleAcademicTerm = false;
    };

    const getRowStatus = (rowStatus: string) => {
        switch (rowStatus.toLowerCase()) {
            case "draft":
                return "bg-yellow-200 text-yellow-900 rounded-lg px-2 py-2 capitalize text-sm w-fit";
            case "pending":
                return "bg-blue-200 text-blue-900 rounded-lg px-2 py-2 capitalize text-sm w-fit";
            case "active":
                return "bg-green-200 text-green-900 rounded-lg px-2 py-2 capitalize text-sm w-fit";
            case "completed":
                return "bg-orange-200 text-orange-900 rounded-lg px-2 py-2 capitalize text-sm w-fit";
            case "archived":
                return "bg-red-200 text-red-900 rounded-lg px-2 py-2 capitalize text-sm w-fit";
        }
    };
</script>

<svelte:head>
    <title>All Academic Terms</title>
</svelte:head>

<div class="h-screen flex items-center justify-between overflow-hidden">
    <div
        class="h-[calc(100vh-1rem)] bg-white rounded-xl py-3 space-y-2 w-full flex flex-col justify-between"
    >
        <div class="px-5">
            <div>
                <h1 class="capitalize font-semibold text-xl">academic terms</h1>
            </div>
            <div class="flex items-center justify-between gap-10 py-3">
                <div class="w-sm">
                    <input
                        type="search"
                        value={table.atoms.globalFilter.get()}
                        oninput={(e) =>
                            table.setGlobalFilter(
                                (e.target as HTMLInputElement).value,
                            )}
                        class="w-full rounded-xl ring-0 border border-gray-500"
                        placeholder="search all columns..."
                    />
                </div>

                <div class="flex items-center gap-3">
                    <button
                        aria-label="add new department"
                        title="Add new department"
                        onclick={handleOpenAddAcademicYearModal}
                        class="flex items-center gap-2 justify-center px-5 py-2 rounded-xl cursor-pointer bg-primary-main-blue text-primary-light-gray"
                    >
                        <span>Add academic terms</span>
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
        </div>

        <!-- for the main table controllers -->
        <div class="h-full overflow-auto scrollbar-none py-4">
            <!-- for the table body -->
            <table class="w-full table-auto border-collapse">
                <thead>
                    {#each table.getHeaderGroups() as headerGroup (headerGroup.id)}
                        <tr
                            class="border-b border-b-primary-main-gray bg-primary-main-blue/10"
                        >
                            {#each headerGroup.headers as header (header.id)}
                                <th
                                    onclick={header.column.getToggleSortingHandler()}
                                    class="p-4 text-start font-normal cursor-pointer hover:shadow-sm transition duration-200"
                                >
                                    {#if !header.isPlaceholder}
                                        <div class="flex items-center gap-2">
                                            <FlexRender {header} />

                                            {#if header.column.getIsSorted() === "asc"}
                                                <IconSortAscending
                                                    height="1em"
                                                />
                                            {:else if header.column.getIsSorted() === "desc"}
                                                <IconSortDescensing
                                                    height="1em"
                                                />
                                            {:else if header.column.getCanSort()}
                                                <IconArrowsUpDown
                                                    height="1em"
                                                />
                                            {/if}
                                        </div>
                                    {/if}
                                </th>
                            {/each}
                        </tr>
                    {/each}
                </thead>

                <tbody>
                    {#each table.getRowModel().rows as rows (rows.id)}
                        <tr
                            onclick={rows.getToggleSelectedHandler()}
                            class={[
                                "border-b border-b-gray-300  cursor-pointer",
                                rows.getIsSelected()
                                    ? "bg-green-50 text-green-950"
                                    : "odd:bg-primary-light-gray even:bg-white",
                            ]}
                        >
                            {#each rows.getAllCells() as cell (cell.id)}
                                {@const status = rows.original.status}
                                <td class="text-start p-3">
                                    {#if cell.getValue() === status}
                                        <div class={getRowStatus(status)}>
                                            {status}
                                        </div>
                                    {:else}
                                        <FlexRender {cell} />
                                    {/if}
                                </td>
                            {/each}
                        </tr>
                    {/each}
                </tbody>
            </table>
        </div>

        <!-- for the table footer -->
        <div class="px-5 flex items-center justify-between">
            <div class="">
                <h1 class="first-letter:capitalize">
                    showing {table.getPageCount()} of {table.getRowCount()}
                </h1>
            </div>

            <div class="flex items-center gap-1">
                <button
                    aria-label="First page"
                    onclick={() => table.firstPage()}
                    disabled={!table.getCanPreviousPage()}
                    class="flex items-center justify-center disabled:bg-primary-light-gray disabled:text-primary-main-black bg-primary-main-blue text-primary-light-gray rounded-lg px-3 cursor-pointer py-2"
                >
                    <span>First</span>
                </button>

                <button
                    aria-label="First page"
                    onclick={() => table.previousPage()}
                    disabled={!table.getCanPreviousPage()}
                    class="flex items-center justify-center disabled:bg-primary-light-gray disabled:text-primary-main-black bg-primary-main-blue text-primary-light-gray gap-1 rounded-lg px-3 cursor-pointer py-2"
                >
                    <IconChevronLeft height="1.3em" />
                    <span>Prev</span>
                </button>

                <button
                    aria-label="First page"
                    onclick={() => table.nextPage()}
                    disabled={!table.getCanNextPage()}
                    class="flex items-center justify-center disabled:bg-primary-light-gray disabled:text-primary-main-black bg-primary-main-blue text-primary-light-gray rounded-lg px-3 gap-1 cursor-pointer py-2"
                >
                    <span>Next</span>
                    <IconChevronRight height="1.3em" />
                </button>

                <button
                    aria-label="First page"
                    onclick={() => table.lastPage()}
                    disabled={!table.getCanLastPage()}
                    class="flex items-center justify-center disabled:bg-primary-light-gray disabled:text-primary-main-black bg-primary-main-blue text-primary-light-gray rounded-lg px-3 cursor-pointer py-2"
                >
                    <span>Last</span>
                </button>
            </div>

            <div>
                <select
                    name=""
                    id=""
                    value={table.atoms.pagination.get().pageSize}
                    onchange={(e) =>
                        table.setPageSize(
                            Number((e.target as HTMLSelectElement).value),
                        )}
                    class="outline-none border-none bg-primary-light-gray rounded-lg cursor-pointer"
                >
                    {#each allPagesCount as pageCount}
                        <option value={pageCount}>Show {pageCount}</option>
                    {/each}
                </select>
            </div>
        </div>
    </div>
</div>

{#if toggleAcademicTerm}
    <AddAcademicTerm
        closeModal={handleCloseAcademicTermModal}
        academic_years={data.academic_years}
        {form}
    />
{/if}
