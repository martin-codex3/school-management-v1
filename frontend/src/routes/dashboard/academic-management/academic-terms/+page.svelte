<script lang="ts">
    import { features } from "#lib/components/tables/table_features.ts";
    import { createTable, type ColumnDef } from "@tanstack/svelte-table";
    import { format } from "date-fns";
    import type { PageProps } from "./$types";
    import DataTable from "#lib/components/tables/DataTable.svelte";
    import type { AcademicYearResponse } from "#lib/types/academic-years/academic_year_response.ts";
    import { toast } from "svelte-sonner";
    import { goto } from "$app/navigation";
    import type { AcademicTermResponse } from "#lib/types/academic_terms/academic_term_response.ts";

    const { data }: PageProps = $props();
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
                {
                    replace: false,
                },
            );
        }
    });
</script>

<svelte:head>
    <title>All Academic Terms</title>
</svelte:head>

<div class="">
    <DataTable table_title={title} {table} />
</div>
