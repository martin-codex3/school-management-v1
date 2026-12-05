<script lang="ts">
    import { features } from "#lib/components/tables/table_features.ts";
    import type { BranchResponse } from "#lib/types/branches/branch.ts";
    import type { ColumnDef } from "@tanstack/svelte-table";
    import { format } from "date-fns";
    import type { PageProps } from "./$types";
    import DataTable from "#lib/components/tables/DataTable.svelte";
    import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";

    const { data }: PageProps = $props();
    let title: string = $state("Academic years");

    interface DocumentProps {
        name: string;
        start_date: string;
        end_date: string;
        status: string;
        created_date: string;
    }

    const columns: ColumnDef<typeof features, DocumentProps>[] = [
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
                return format(row.original.created_date, "MM/dd/yyyy");
            },
        },

        {
            accessorKey: "end_date",
            header: "End date",
            sortFn: "datetime",
            cell: ({ cell, row }) => {
                return format(row.original.created_date, "MM/dd/yyyy");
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
            cell: ({ cell, row }) => {
                return format(row.original.created_date, "MM/dd/yyyy");
            },
        },
    ];
</script>

<svelte:head>
    <title>All Academic Years</title>
</svelte:head>

<div class="">
    <DataTable {data} {features} {columns} table_title={title} />
</div>
