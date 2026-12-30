<script lang="ts">
    import TextInput from "#lib/components/inputs/TextInput.svelte";
    import Iconclose from "@iconify-svelte/tabler/x";

    interface Props {
        closeModal: () => void;
    }

    const { closeModal }: Props = $props();
</script>

<div>
    <div
        class="inset-0 fixed bg-black/30 z-50 flex items-center justify-center px-5 lg:px-5"
    >
        <div
            class="bg-primary-main-white rounded-4xl px-5 py-3 max-w-md w-full"
        >
            <!-- for the header modal -->
            <div class="flex items-center justify-between">
                <h1
                    class="text-lg font-primary-main-medium first-letter:capitalize"
                >
                    add event
                </h1>

                <button
                    aria-label="close modal"
                    title="Close modal"
                    onclick={closeModal}
                    class="flex items-center justify-center"
                >
                    <Iconclose height="1.5em" class="shrink-0" />
                </button>
            </div>

            <!-- for the main form content -->
            <div>
                <form action="">
                    <div class="form__wrapper">
                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                            <div>
                                <TextInput
                                    type="text"
                                    label="Title"
                                    id="Title"
                                    placeholder=""
                                    value=""
                                    name="title"
                                    valueError=""
                                />
                            </div>

                            <div>
                                <TextInput
                                    type="text"
                                    label="Title"
                                    id="Title"
                                    placeholder=""
                                    value=""
                                    name="title"
                                    valueError=""
                                />
                            </div>
                        </div>

                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                            <div>
                                <TextInput
                                    type="text"
                                    label="Event type"
                                    id="EventType"
                                    placeholder=""
                                    value=""
                                    name="avent_type"
                                    valueError=""
                                />
                            </div>

                            <div>
                                <TextInput
                                    type="text"
                                    label="Audience"
                                    id="Audience"
                                    placeholder=""
                                    value=""
                                    name="audience"
                                    valueError=""
                                />
                            </div>
                        </div>

                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                            <div>
                                <TextInput
                                    type="date"
                                    label="Start date"
                                    id="StartDate"
                                    placeholder=""
                                    value=""
                                    name="start_date"
                                    valueError=""
                                />
                            </div>

                            <div>
                                <TextInput
                                    type="date"
                                    label="End date"
                                    id="EndDate"
                                    placeholder=""
                                    value=""
                                    name="end_date"
                                    valueError=""
                                />
                            </div>
                        </div>

                        <div class="grid grid-cols-1 lg:grid-cols-2 gap-5">
                            <div>
                                <TextInput
                                    type="date"
                                    label="Start date"
                                    id="StartDate"
                                    placeholder=""
                                    value=""
                                    name="start_date"
                                    valueError=""
                                />
                            </div>

                            <div>
                                <TextInput
                                    type="date"
                                    label="End date"
                                    id="EndDate"
                                    placeholder=""
                                    value=""
                                    name="end_date"
                                    valueError=""
                                />
                            </div>
                        </div>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
