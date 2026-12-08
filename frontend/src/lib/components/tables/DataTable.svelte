<script
    lang="ts"
    generics="TFeatures extends TableFeatures, TData extends RowData"
>
    import { createTable, FlexRender } from "@tanstack/svelte-table";

    import IconArrowsUpDown from "@iconify-svelte/tabler/arrows-up-down";
    import IconSortAscending from "@iconify-svelte/tabler/sort-ascending";
    import IconSortDescensing from "@iconify-svelte/tabler/sort-descending";
    import IconSearch from "@iconify-svelte/tabler/refresh";
    import IconChevronLeft from "@iconify-svelte/tabler/chevron-left";
    import IconChevronRight from "@iconify-svelte/tabler/chevron-right";

    import type {
        SvelteTable,
        TableFeatures,
        RowData,
    } from "@tanstack/svelte-table";

    interface Props {
        table_title: string;
        table: SvelteTable<TFeatures, TData>;
    }

    let { table_title, table } = $props();

    // for the pages count
    const allPagesCount: number[] = [10, 20, 30, 40, 50];

    const getRowStatus = (rowStatus: string) => {
        switch (rowStatus.toLowerCase()) {
            case "draft":
                return "bg-yellow-100 text-yellow-900 rounded-lg px-2 py-2 capitalize text-sm";
            case "upcoming":
                return "bg-blue-200 text-blue-900 rounded-lg px-2 py-2 capitalize text-sm";
            case "active":
                return "bg-green-200 text-green-900 rounded-lg px-2 py-2 capitalize text-sm";
            case "completed":
                return "bg-orange-200 text-orange-900 rounded-lg px-2 py-2 capitalize text-sm";
            case "archived":
                return "bg-red-200 text-red-900 rounded-lg px-2 py-2 capitalize text-sm";
        }
    };

    $effect(() => {
        console.log(table);
    });
</script>

<div class="h-screen flex items-center justify-between overflow-hidden">
    <div
        class="h-[calc(100vh-1rem)] bg-white rounded-4xl py-3 space-y-5 w-full flex flex-col justify-between"
    >
        <!-- for the table header -->
        <div class="px-5">
            <h1 class="text-xl font-semibold capitalize">{table_title}</h1>
        </div>

        <div class="flex items-center justify-between px-5">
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
                        {@const status = rows.original.status}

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
                                <td class="text-start p-4">
                                    {#if cell.column.id === "status"}
                                        <span
                                            class={[
                                                getRowStatus(
                                                    cell.getValue().toString(),
                                                ),
                                            ]}
                                        >
                                            {cell.getValue()}
                                        </span>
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
