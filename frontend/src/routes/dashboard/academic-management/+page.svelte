<script lang="ts">
    import { features } from "#lib/components/tables/table_features.ts";
    import type { BranchResponse } from "#lib/types/branches/branch.ts";
    import type { ColumnDef } from "@tanstack/svelte-table";
    import { format } from "date-fns";
    import type { PageProps } from "./$types";
    import DataTable from "#lib/components/tables/DataTable.svelte";

    const { data }: PageProps = $props();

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
</script>

<svelte:head>
    <title>All Academic Years</title>
</svelte:head>

<div class="h-screen overflow-hidden flex items-center justify-center">
    <div
        class="h-[calc(100vh-1rem)] bg-white w-full px-5 border py-5 border-gray-300 rounded-4xl motion-preset-slide-down-sm motion-duration-100"
    >
        <!-- for the header -->
        <div>
            <h1 class="font-semibold capitalize text-2xl">academic years</h1>
        </div>

        <div>
            <DataTable {data} {features} {columns} />
        </div>
    </div>
</div>
