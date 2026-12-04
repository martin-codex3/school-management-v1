import { columnFilteringFeature, createFilteredRowModel, createPaginatedRowModel, createSortedRowModel, filterFn_includesString, globalFilteringFeature, rowPaginationFeature, rowSelectionFeature, rowSortingFeature, sortFn_alphanumeric, sortFn_datetime, sortFn_text, tableFeatures } from "@tanstack/svelte-table";

export const features = tableFeatures({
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
})