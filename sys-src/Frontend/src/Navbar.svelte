<script>
    import Tailwindcss from "./Tailwind.svelte";
</script>

<Tailwindcss/>

<main>
    <nav class="h-20 fixed w-full z-20 top-0 start-0 border-b border-gray-200 dark:border-gray-600">
        <div class="max-w-screen-xl flex flex-wrap items-center justify-between mx-auto">
            <h2 class="text-white text-2xl">Pikchure</h2>
            <div class="items-center justify-between hidden w-full md:flex md:w-auto md:order-1" id="navbar-sticky">
                <ul class="flex flex-col p-4 font-medium md:flex-row space-x-4">
                    <li>
                        <a href="/" class="text-white text-2xl hover:underline">Home</a>
                    </li>
                    <li>
                        <a href="/gallery" class="text-white text-2xl hover:underline">Gallery</a>
                    </li>
                    <li>
                        <a href="/logout" class="text-red-500 text-2xl hover:underline">Logout</a>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
</main>

<style>
</style>