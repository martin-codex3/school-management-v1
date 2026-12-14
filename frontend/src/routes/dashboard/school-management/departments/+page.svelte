<script lang="ts">
    import type { DepartmentResponse } from "#lib/types/departments/department_response.ts";
    import {
        columnFilteringFeature,
        createFilteredRowModel,
        createSortedRowModel,
        createTable,
        filterFn_includesString,
        filterFn_inDateRange,
        rowPaginationFeature,
        rowSelectionFeature,
        rowSortingFeature,
        tableFeatures,
        type ColumnDef,
    } from "@tanstack/svelte-table";

    const features = tableFeatures({
        columnFilteringFeature,
        rowSortingFeature,
        rowPaginationFeature,
        rowSelectionFeature,
        sortedRowModel: createSortedRowModel(),
        filteredRowModel: createFilteredRowModel(),
        filterFns: {
            includesString: filterFn_includesString,
            inDateRange: filterFn_inDateRange,
        },
    });

    const columns: ColumnDef<typeof features, DepartmentResponse>[] = [
        {
            accessorKey: "department_name",
            header: "Department name",
            filterFn: "includesString",
            enableColumnFilter: true,
        },

        {
            accessorKey: "department_type",
            header: "Department type",
            filterFn: "includesString",
            enableColumnFilter: true,
        },

        {
            accessorKey: "department_description",
            header: "Department description",
            filterFn: "includesString",
            enableColumnFilter: true,
        },

        {
            accessorKey: "created_date",
            header: "Created date",
            filterFn: "includesString",
            enableColumnFilter: true,
        },

        {
            accessorKey: "updated_date",
            header: "Update date",
            filterFn: "includesString",
            enableColumnFilter: true,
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
            return [];
        },
    });
</script>

<div class="h-screen flex items-center justify-center">
    <div class="h-[calc(100vh-1rem)] bg-white rounded-4xl px-3 py-3 w-full">
        <div>
            <h1>hey here</h1>
        </div>
    </div>
</div>
