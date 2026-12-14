<script lang="ts">
    import SampleImage from "/src/lib/assets/birds.jpg";
    import IconPencil from "@iconify-svelte/tabler/pencil";
    import LoadingSVG from "@iconify-svelte/svg-spinners/180-ring";
    import IconCancel from "@iconify-svelte/tabler/x";
    import { fade, fly } from "svelte/transition";
    import { enhance } from "$app/forms";
    import { toast } from "svelte-sonner";
    import type { FormProp } from "#lib/types/forms/form_prop.ts";
    import { PUBLIC_BACKEND_API } from "$app/env/public";
    import type { SchoolResponse } from "#lib/types/school/school_response.ts";

    interface Props {
        closeModal: () => void;
        form: FormProp | null;
        data: SchoolResponse | null;
    }

    let { closeModal, form, data }: Props = $props();

    let isUploadingLogo: boolean = $state(false);
    let errorText: string = $state("");

    $effect(() => {
        if (form?.message) {
            errorText = form?.message;
        }

        if (form?.problem) {
            errorText = form.problem.detail;
        }
    });
</script>

<div
    in:fade={{ duration: 300 }}
    out:fade={{ duration: 300 }}
    class="fixed inset-0 z-100 flex items-center justify-center bg-black/20 backdrop-blur-sm"
>
    <div
        in:fly={{ y: -100, duration: 300 }}
        out:fly={{ y: -100, duration: 300 }}
        class="relative w-full max-w-md rounded-4xl bg-white border border-gray-300"
    >
        <!-- for the modal header -->
        <div class="absolute right-3 top-3">
            <button
                aria-label="upload logo"
                title="Upload Logo"
                onclick={closeModal}
                class="flex items-center justify-center p-2 cursor-pointer rounded-full bg-white"
            >
                <IconCancel height="1.3em" class="shrink-0" />
            </button>
        </div>

        <!-- for the image -->
        <div class="flex items-center justify-center">
            <img
                src={`${PUBLIC_BACKEND_API}${data?.profile_image_path}`}
                alt="School-Logo"
                class="w-full h-80 rounded-t-4xl shrink-0 object-cover bg-center"
            />
        </div>

        <div class="px-5 py-3">
            <div class="space-y-5">
                <h1 class="first-letter:capitalize text-2xl font-semibold">
                    upload school logo
                </h1>

                <div class="space-y-2">
                    <p class="text-lg">
                        Upload logos in the following formarts
                    </p>
                    <div class="flex items-center flex-wrap gap-2">
                        <span class="bg-gray-200 rounded-lg px-5 py-2 text-sm">
                            JPG
                        </span>

                        <span class="bg-gray-200 rounded-lg px-5 py-2 text-sm">
                            JPEG
                        </span>

                        <span class="bg-gray-200 rounded-lg px-5 py-2 text-sm">
                            PNG
                        </span>

                        <span class="bg-gray-200 rounded-lg px-5 py-2 text-sm">
                            GIF
                        </span>
                    </div>
                </div>

                <form
                    action="?/uploadSchoolLogo"
                    method="POST"
                    enctype="multipart/form-data"
                    use:enhance={() => {
                        isUploadingLogo = true;
                        return async ({ result, update }) => {
                            await update();
                            isUploadingLogo = false;

                            if (result.type === "failure") {
                                toast.error(errorText);
                            }

                            if (result.type === "error") {
                                toast.error(errorText);
                            }

                            if (result.type === "success") {
                                toast.success("Success");
                            }
                        };
                    }}
                >
                    <!-- form input -->
                    <div class="flex items-center gap-5">
                        <input
                            type="file"
                            accept="image/*"
                            name="file"
                            class={[
                                "w-full  rounded-full focus:border-none outline-0 bg-gray-100 px-3 py-3 cursor-pointer",
                                errorText
                                    ? "border-red-600 border bg-red-50"
                                    : "border border-gray-300",
                            ]}
                        />
                        <button
                            aria-label="upload logo"
                            title="Upload Logo"
                            class="flex items-center justify-center p-3 text-purple-100 cursor-pointer rounded-full bg-primary-main-purple"
                        >
                            {#if isUploadingLogo}
                                <LoadingSVG height="1.5em" class="shrink-0" />
                            {:else}
                                <IconPencil height="1.5em" class="shrink-0" />
                            {/if}
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
