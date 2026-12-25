<script lang="ts">
    import { features } from "#lib/components/tables/table_features.ts";
    import { createTable, type ColumnDef } from "@tanstack/svelte-table";
    import { formatISO9075 } from "date-fns";
    import type { PageProps } from "./$types";
    import DataTable from "#lib/components/tables/DataTable.svelte";
    import IconPlus from "@iconify-svelte/tabler/plus";
    import IconRefresh from "@iconify-svelte/tabler/refresh";
    import { toast } from "svelte-sonner";
    import { goto } from "$app/navigation";
    import type { DepartmentResponse } from "#lib/types/departments/department_response.ts";
    import AddDepartmentModal from "#lib/components/modals/departments/AddDepartmentModal.svelte";

    const { data, form }: PageProps = $props();
    let title: string = $state("Departments");

    const columns: ColumnDef<typeof features, DepartmentResponse>[] = [
        {
            accessorKey: "department_name",
            header: "Name",
            sortFn: "auto",
            filterFn: "includesString",
            cell: ({ row }) => {
                return `${row.original.department_name.slice(0, 15)} ...`;
            },
        },

        {
            accessorKey: "department_type",
            header: "Type",
            sortFn: "auto",
            filterFn: "includesString",
            cell: ({ row }) => {
                return `${row.original.department_type} ...`;
            },
        },

        {
            accessorKey: "description",
            header: "Description",
            sortFn: "auto",
            filterFn: "includesString",
            cell: ({ row }) => {
                return `${row.original.department_description.slice(0, 15)} ...`;
            },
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
            return data.departments;
        },
        enableSorting: true,
        enableMultiSort: true,
        enableColumnFilters: true,
        enableFilters: true,
        enableRowSelection: true,
        enableMultiRowSelection: false,
    });

    const selectedDepartment = $derived(
        table.getSelectedRowModel().rows[0]?.original ?? null,
    );

    $effect(() => {
        if (selectedDepartment) {
            toast.info(`${selectedDepartment.department_name} Selected`);

            // we will navigate here
            goto(
                `/dashboard/school-management/departments/${selectedDepartment.id}`,
            );
        }
    });

    let toggleAddDepartment: boolean = $state(false);

    const handleOpenAddDepartmentModal = () => {
        toggleAddDepartment = true;
    };

    const handleCloseAddDepartmentModal = () => {
        toggleAddDepartment = false;
    };
</script>

<svelte:head>
    <title>All Departments</title>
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
                    onclick={handleOpenAddDepartmentModal}
                    class="flex items-center gap-2 justify-center px-2 py-2 rounded-full cursor-pointer bg-primary-main-purple text-purple-100"
                >
                    <IconPlus height="1.3em" class="shrink-0" />
                    <span>Add department</span>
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

{#if toggleAddDepartment}
    <AddDepartmentModal closeModal={handleCloseAddDepartmentModal} {form} />
{/if}
