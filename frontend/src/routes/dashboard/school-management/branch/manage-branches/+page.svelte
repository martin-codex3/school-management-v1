<script lang="ts">
    import {
        columnFilteringFeature,
        createFilteredRowModel,
        createPaginatedRowModel,
        createSortedRowModel,
        createTable,
        filterFn_includesString,
        FlexRender,
        globalFilteringFeature,
        rowPaginationFeature,
        rowSelectionFeature,
        rowSortingFeature,
        sortFn_alphanumeric,
        sortFn_datetime,
        sortFn_text,
        tableFeatures,
        type ColumnDef,
    } from "@tanstack/svelte-table";

    import IconArrowsUpDown from "@iconify-svelte/tabler/arrows-up-down";
    import IconSortAscending from "@iconify-svelte/tabler/sort-ascending";
    import IconSortDescensing from "@iconify-svelte/tabler/sort-descending";
    import IconDotsVertical from "@iconify-svelte/tabler/dots-vertical";
    import IconFilter from "@iconify-svelte/tabler/filter";
    import IconSearch from "@iconify-svelte/tabler/refresh";
    import IconChevronLeft from "@iconify-svelte/tabler/chevron-left";
    import IconChevronRight from "@iconify-svelte/tabler/chevron-right";

    import type { PageProps } from "./$types";
    import type { BranchResponse } from "#lib/types/branches/branch.ts";
    import { format } from "date-fns";
    import { toast } from "svelte-sonner";
    import { goto } from "$app/navigation";
    import { toggleNavigation } from "#lib/shared/shared.svelte.ts";

    const { data }: PageProps = $props();

    // tables features
    const features = tableFeatures({
        rowSortingFeature,
        columnFilteringFeature,
        filteredRowModel: createFilteredRowModel(),
        sortedRowModel: createSortedRowModel(),
        globalFilteringFeature,
        rowPaginationFeature,
        rowSelectionFeature,
        paginatedRowModel: createPaginatedRowModel(),
        sortFns: {
            alphaNumeric: sortFn_alphanumeric,
            text: sortFn_text,
            datetime: sortFn_datetime,
        },
        filterFns: {
            includesString: filterFn_includesString,
        },
    });

    // for the pages count
    const allPagesCount: number[] = [10, 20, 30, 40, 50];

    // table columns
    const columns: ColumnDef<typeof features, BranchResponse>[] = [
        {
            accessorKey: "branch_name",
            header: "Name",
            sortFn: "auto",
            filterFn: "includesString",
            cell: ({ cell, row }) => {
                return row.original.branch_name.length > 10
                    ? `${row.original.branch_name.slice(0, 10)}...`
                    : row.original.branch_name;
            },
        },

        {
            accessorKey: "branch_phone",
            header: "Phone",
            sortFn: "auto",
            filterFn: "includesString",
        },

        {
            accessorKey: "created_date",
            header: "Created",
            sortFn: "datetime",
            cell: ({ cell, row }) => {
                return format(row.original.created_date, "MM/dd/yyyyy");
            },
        },

        {
            accessorKey: "updated_date",
            header: "Updated",
            sortFn: "datetime",
            cell: ({ cell, row }) => {
                return format(row.original.updated_date, "MM/dd/yyyy");
            },
        },
    ];

    // the table instance
    const table = createTable({
        features,
        columns,
        enableSorting: true,
        enableMultiSort: true,
        enableColumnFilters: true,
        enableFilters: true,
        enableRowSelection: true,
        enableMultiRowSelection: false,
        getRowId: (rowId) => rowId.id,
        get data() {
            return data.branches;
        },
    });

    // for the selected row
    let selectedBranch = $derived(
        table.getSelectedRowModel().rows.find((e) => e.getValue),
    );

    $effect(() => {
        if (selectedBranch?.original) {
            toast.info("Branch selected");

            // we will redirect the page here
            goto(
                `${"/dashboard/school-management/branch/manage-branches"}/${selectedBranch.original.id}`,
            );

            // we will close the navigation here
            toggleNavigation.togglesecondaryNavigation = true;
        }
    });
</script>

<div class="h-screen flex items-center justify-center">
    <div
        class="h-[calc(100vh-1rem)] overflow-hidden flex flex-col justify-between bg-primary-white rounded-4xl w-full motion-preset-slide-down-sm motion-duration-200"
    >
        <!-- for the table header -->
        <div class="p-5 flex items-center justify-between">
            <div>
                <input
                    type="search"
                    class="w-full flex-1 ring-0 outline-none border border-gray-400 rounded-lg"
                    value={table.atoms.globalFilter.get() ?? ""}
                    placeholder="Search all columns..."
                    oninput={(e) =>
                        table.setGlobalFilter(
                            (e.target as HTMLInputElement).value,
                        )}
                />
            </div>

            <div class="flex items-center">
                <button
                    aria-label="Refresh all data"
                    title="Refresh"
                    class="flex items-center justify-center p-2 rounded-full bg-gray-200 cursor-pointer"
                >
                    <IconSearch height="1.3em" class="shrink-0" />
                </button>
            </div>
        </div>

        <!-- for the main table controllers -->
        <div class="h-full overflow-auto scrollbar-none py-4">
            <!-- for the table body -->
            <table class="w-full table-auto border-collapse">
                <thead>
                    {#each table.getHeaderGroups() as headerGroup (headerGroup.id)}
                        <tr class="border-b border-b-gray-300 bg-purple-50">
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
                                    : "odd:bg-gray-100 even:bg-white",
                            ]}
                        >
                            {#each rows.getAllCells() as cell (cell.id)}
                                <td class="p-4 py-4 text-start">
                                    <FlexRender {cell} />
                                </td>
                            {/each}
                        </tr>
                    {/each}
                </tbody>
            </table>
        </div>

        <!-- for the table footer -->
        <div class="p-5 flex items-center justify-between">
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
                    class="flex items-center justify-center disabled:bg-purple-200 bg-purple-300 rounded-lg px-3 cursor-pointer py-2"
                >
                    <span>First</span>
                </button>

                <button
                    aria-label="First page"
                    onclick={() => table.previousPage()}
                    disabled={!table.getCanPreviousPage()}
                    class="flex items-center justify-center disabled:bg-purple-200 bg-purple-300 gap-1 rounded-lg px-3 cursor-pointer py-2"
                >
                    <IconChevronLeft height="1.3em" />
                    <span>Prev</span>
                </button>

                <button
                    aria-label="First page"
                    onclick={() => table.nextPage()}
                    disabled={!table.getCanNextPage()}
                    class="flex items-center justify-center disabled:bg-purple-200 bg-purple-300 rounded-lg px-3 gap-1 cursor-pointer py-2"
                >
                    <span>Next</span>
                    <IconChevronRight height="1.3em" />
                </button>

                <button
                    aria-label="First page"
                    onclick={() => table.lastPage()}
                    disabled={!table.getCanLastPage()}
                    class="flex items-center justify-center disabled:bg-purple-200 bg-purple-300 rounded-lg px-3 cursor-pointer py-2"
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
                    class="outline-none border-none bg-gray-200 rounded-lg cursor-pointer"
                >
                    {#each allPagesCount as pageCount}
                        <option value={pageCount}>Show {pageCount}</option>
                    {/each}
                </select>
            </div>
        </div>
    </div>
</div>
