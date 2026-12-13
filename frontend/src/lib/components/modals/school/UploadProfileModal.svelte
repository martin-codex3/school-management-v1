<script lang="ts">
    import SampleImage from "/src/lib/assets/birds.jpg";
</script>

<div
    class="fixed inset-0 z-100 flex items-center justify-center bg-black/20 backdrop-blur-sm"
>
    <div
        class="relative w-full max-w-md rounded-4xl bg-white border border-gray-300"
    >
        <!-- for the modal header -->
        <div class="absolute"></div>

        <!-- for the image -->
        <div class="flex items-center justify-center">
            <img
                src={SampleImage}
                alt="School-Logo"
                class="w-full h-80 rounded-t-4xl shrink-0 object-cover bg-center"
            />
        </div>

        <div class="px-5 py-3">
            <div>
                <h1 class="first-letter:capitalize text-2xl font-semibold">
                    upload school logo
                </h1>
                <div>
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

                <form action="" method="POST" enctype="multipart/form-data">
                    <!-- form input -->
                    <div class="flex items-center gap-5">
                        <input type="file" accept="" class="w-full" />
                        <button
                            aria-label="upload logo"
                            title="Upload Logo"
                            class="flex items-center justify-center p-2 rounded-full bg-primary-main-purple"
                        ></button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
