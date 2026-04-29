import os

content = r'''<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Home / X</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
    <link rel="stylesheet"
        href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" />
    <link rel="stylesheet" href="./output.css">
    <style>
        * {
            scrollbar-width: thin;
            scrollbar-color: rgb(83, 100, 113) rgb(0, 0, 0);
        }

        *::-webkit-scrollbar {
            width: 8px;
        }

        *::-webkit-scrollbar-track {
            background: transparent;
        }

        *::-webkit-scrollbar-thumb {
            background: rgb(83, 100, 113);
            border-radius: 4px;
        }

        .tweet-hover:hover {
            background-color: rgba(255, 255, 255, 0.03);
        }

        .tab-active {
            position: relative;
        }

        .tab-active::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 50%;
            transform: translateX(-50%);
            width: 56px;
            height: 4px;
            background-color: #1d9bf0;
            border-radius: 2px;
        }

        .nav-item-text {
            display: none;
        }

        @media (min-width: 1265px) {
            .nav-item-text {
                display: inline;
            }
        }
    </style>
</head>

<body class="bg-black text-white font-sans antialiased">
    <!-- Mobile Bottom Navigation -->
    <nav class="fixed bottom-0 left-0 right-0 bg-black border-t border-[#2f3336] z-50 flex justify-around items-center py-3 sm:hidden">
        <a href="#" class="flex flex-col items-center gap-1 text-white">
            <span class="material-symbols-outlined text-2xl">home</span>
        </a>
        <a href="#" class="flex flex-col items-center gap-1 text-[#71767b]">
            <span class="material-symbols-outlined text-2xl">search</span>
        </a>
        <a href="#" class="flex flex-col items-center gap-1 text-[#71767b]">
            <span class="material-symbols-outlined text-2xl">notifications</span>
        </a>
        <a href="#" class="flex flex-col items-center gap-1 text-[#71767b]">
            <span class="material-symbols-outlined text-2xl">mail</span>
        </a>
    </nav>

    <div class="flex justify-center min-h-screen">
        <div class="w-full max-w-[1265px] flex relative">
            <!-- Left Sidebar Navigation -->
            <header class="hidden sm:flex flex-col w-[88px] xl:w-[275px] border-r border-[#2f3336] sticky top-0 h-screen overflow-y-auto no-scrollbar xl:px-3">
                <div class="flex flex-col flex-1">
                    <!-- X Logo -->
                    <div class="py-4 px-3">
                        <a href="#" class="flex items-center justify-center xl:justify-start h-12 w-12 rounded-full hover:bg-[#181818] transition duration-200">
                            <svg viewBox="0 0 24 24" class="w-7 h-7 text-white" fill="currentColor">
                                <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z" />
                            </svg>
                        </a>
                    </div>

                    <!-- Navigation Menu -->
                    <nav class="space-y-2 mb-4 flex-1 px-1 xl:px-3">
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">home</span>
                            <span class="text-xl font-normal nav-item-text">Home</span>
                        </a>
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">search</span>
                            <span class="text-xl font-normal nav-item-text">Explore</span>
                        </a>
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">notifications</span>
                            <span class="text-xl font-normal nav-item-text">Notifications</span>
                        </a>
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">mail</span>
                            <span class="text-xl font-normal nav-item-text">Messages</span>
                        </a>
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">bookmark</span>
                            <span class="text-xl font-normal nav-item-text">Bookmarks</span>
                        </a>
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">list_alt</span>
                            <span class="text-xl font-normal nav-item-text">Lists</span>
                        </a>
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">person</span>
                            <span class="text-xl font-normal nav-item-text">Profile</span>
                        </a>
                        <a href="#" class="flex items-center gap-4 p-3 rounded-full hover:bg-[#181818] transition duration-200 group w-fit xl:w-full">
                            <span class="material-symbols-outlined text-3xl">more_horiz</span>
                            <span class="text-xl font-normal nav-item-text">More</span>
                        </a>
                    </nav>

                    <!-- Post Button -->
                    <div class="px-3 mb-4">
                        <button class="hidden xl:block w-full bg-[#1d9bf0] hover:bg-[#1a8cd8] text-white font-bold text-lg py-3 rounded-full transition duration-200">
                            Post
                        </button>
                        <button class="xl:hidden flex items-center justify-center w-12 h-12 bg-[#1d9bf0] hover:bg-[#1a8cd8] text-white rounded-full transition duration-200">
                            <svg viewBox="0 0 24 24" class="w-6 h-6" fill="currentColor">
                                <path d="M23 3c-6.62-.1-10.38 2.42-13.05 6.03C7.29 12.61 6 17.33 6 22h4c0-2.1.45-3.78 1.28-5.06.84-1.28 2.05-2.18 3.72-2.72 1.74-.57 3.92-.58 6.23-.23V3z" />
                            </svg>
                        </button>
                    </div>

                    <!-- User Profile Section -->
                    <div class="hidden xl:flex items-center gap-3 p-3 mx-3 mb-4 rounded-full hover:bg-[#181818] transition duration-200 cursor-pointer">
                        <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=user1" alt="Your avatar" class="w-10 h-10 rounded-full object-cover">
                        <div class="flex-1 min-w-0">
                            <div class="font-bold text-sm truncate">Alex User</div>
                            <div class="text-[#71767b] text-sm truncate">@alexuser</div>
                        <span class="material-symbols-outlined text-lg">more_horiz</span>
                    </div>
            </header>

            <!-- Main Feed -->
            <main class="flex-1 max-w-[600px] w-full border-r border-[#2f3336] min-h-screen pb-16 sm:pb-0">
                <!-- Header with Tabs -->
                <div class="sticky top-0 bg-black bg-opacity-80 backdrop-blur border-b border-[#2f3336] z-10 cursor-pointer">
                    <div class="px-4 pt-4 pb-2">
                        <h2 class="text-xl font-bold">Home</h2>
                    </div>
                    <div class="flex">
                        <div class="flex-1 text-center text-[#e7e9ea] font-medium cursor-pointer hover:bg-[#181818] transition duration-200 py-4 relative tab-active">
                            For You
                        </div>
                        <div class="flex-1 text-center text-[#71767b] font-medium cursor-pointer hover:bg-[#181818] transition duration-200 py-4">
                            Following
                        </div>
                </div>

                <!-- Post Composer -->
                <div class="border-b border-[#2f3336] p-4">
                    <div class="flex gap-3">
                        <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=user1" alt="Your avatar" class="w-10 h-10 rounded-full object-cover flex-shrink-0">
                        <div class="flex-1">
                            <textarea placeholder="What is happening?!" class="w-full bg-transparent text-xl text-white placeholder-[#71767b] resize-none outline-none py-2 h-[52px] overflow-hidden" oninput="this.style.height = ''; this.style.height = this.scrollHeight + 'px'"></textarea>
                            <div class="mt-2 mb-1">
                                <div class="flex items-center gap-1 text-[#1d9bf0]">
                                    <span class="material-symbols-outlined text-base">globe</span>
                                    <span class="text-sm font-bold">Everyone can reply</span>
                                </div>
                            <div class="border-t border-[#2f3336] pt-3 flex justify-between items-center">
                                <div class="flex gap-1 text-[#1d9bf0]">
                                    <span class="material-symbols-outlined text-xl cursor-pointer hover:bg-[#1d9bf0] hover:bg-opacity-10 p-2 rounded-full transition duration-200">image</span>
                                    <span class="material-symbols-outlined text-xl cursor-pointer hover:bg-[#1d9bf0] hover:bg-opacity-10 p-2 rounded-full transition duration-200">gif_box</span>
                                    <span class="material-symbols-outlined text-xl cursor-pointer hover:bg-[#1d9bf0] hover:bg-opacity-10 p-2 rounded-full transition duration-200">poll</span>
                                    <span class="material-symbols-outlined text-xl cursor-pointer hover:bg-[#1d9bf0] hover:bg-opacity-10 p-2 rounded-full transition duration-200">sentiment_satisfied</span>
                                    <span class="material-symbols-outlined text-xl cursor-pointer hover:bg-[#1d9bf0] hover:bg-opacity-10 p-2 rounded-full transition duration-200">schedule</span>
                                    <span class="material-symbols-outlined text-xl cursor-pointer hover:bg-[#1d9bf0] hover:bg-opacity-10 p-2 rounded-full transition duration-200">location_on</span>
                                </div>
                                <button class="bg-[#1d9bf0] hover:bg-[#1a8cd8] text-white font-bold px-5 py-2 rounded-full transition duration-200 text-sm">
                                    Post
                                </button>
                            </div>
                    </div>

                <!-- Tweets Feed -->
                <div>
                    <!-- Tweet 1 -->
                    <div class="tweet-hover border-b border-[#2f3336] p-4 cursor-pointer transition duration-200">
                        <div class="flex gap-3">
                            <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=elon" alt="Avatar" class="w-10 h-10 rounded-full object-cover flex-shrink-0">
                            <div class="flex-1 min-w-0">
                                <div class="flex items-center justify-between">
                                    <div class="flex items-center gap-1 min-w-0">
                                        <span class="font-bold hover:underline truncate">Elon Musk</span>
                                        <span class="text-[#1d9bf0] flex-shrink-0">
                                            <svg viewBox="0 0 24 24" class="w-4 h-4 fill-current"><path d="M22.25 12c0-1.43-.88-2.67-2.19-3.34.46-1.39.2-2.9-.81-3.91s-2.52-1.27-3.91-.81c-.66-1.31-1.91-2.19-3.34-2.19s-2.67.88-3.33 2.19c-1.4-.46-2.91-.2-3.92.81s-1.26 2.52-.8 3.91c-1.31.67-2.2 1.91-2.2 3.34s.89 2.67 2.2 3.34c-.46 1.39-.21 2.9.8 3.91s2.52 1.26 3.91.81c.67 1.31 1.91 2.19 3.34 2.19s2.68-.88 3.34-2.19c1.39.45 2.9.2 3.91-.81s1.27-2.52.81-3.91c1.31-.67 2.19-1.91 2.19-3.34zm-11.71 4.2L6.8 12.46l1.41-1.42 2.26 2.26 4.8-5.23 1.47 1.36-6.2 6.77z"/></svg>
                                        </span>
                                        <span class="text-[#71767b] truncate">@elonmusk</span>
                                        <span class="text-[#71767b] flex-shrink-0">-</span>
                                        <span class="text-[#71767b] flex-shrink-0">2h</span>
                                    </div>
                                    <button class="text-[#71767b] hover:bg-[#1d9bf0] hover:bg-opacity-10 hover:text-[#1d9bf0] p-2 rounded-full transition duration-200">
                                        <span class="material-symbols-outlined text-base">more_horiz</span>
                                    </button>
                                </div>
                                <p class="mt-1 text-[15px] text-[#e7e9ea] leading-normal break-words">The future is determined by those who show up and do the work. Every great achievement starts with a single step.</p>
                                <div class="mt-3 flex justify-between text-[#71767b] text-[13px] max-w-md gap-2">
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">chat_bubble</span>
                                        <span>1.2K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#00ba7c] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#00ba7c] group-hover:bg-opacity-10 p-2 rounded-full">repeat</span>
                                        <span>5.4K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#f91880] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#f91880] group-hover:bg-opacity-10 p-2 rounded-full">favorite</span>
                                        <span>12K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">bar_chart</span>
                                        <span>1.5M</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">share</span>
                                    </div>
                            </div>
                    </div>

                    <!-- Tweet 2 -->
                    <div class="tweet-hover border-b border-[#2f3336] p-4 cursor-pointer transition duration-200">
                        <div class="flex gap-3">
                            <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=tech" alt="Avatar" class="w-10 h-10 rounded-full object-cover flex-shrink-0">
                            <div class="flex-1 min-w-0">
                                <div class="flex items-center justify-between">
                                    <div class="flex items-center gap-1 min-w-0">
                                        <span class="font-bold hover:underline truncate">Tech News Daily</span>
                                        <span class="text-[#1d9bf0] flex-shrink-0">
                                            <svg viewBox="0 0 24 24" class="w-4 h-4 fill-current"><path d="M22.25 12c0-1.43-.88-2.67-2.19-3.34.46-1.39.2-2.9-.81-3.91s-2.52-1.27-3.91-.81c-.66-1.31-1.91-2.19-3.34-2.19s-2.67.88-3.33 2.19c-1.4-.46-2.91-.2-3.92.81s-1.26 2.52-.8 3.91c-1.31.67-2.2 1.91-2.2 3.34s.89 2.67 2.2 3.34c-.46 1.39-.21 2.9.8 3.91s2.52 1.26 3.91.81c.67 1.31 1.91 2.19 3.34 2.19s2.68-.88 3.34-2.19c1.39.45 2.9.2 3.91-.81s1.27-2.52.81-3.91c1.31-.67 2.19-1.91 2.19-3.34zm-11.71 4.2L6.8 12.46l1.41-1.42 2.26 2.26 4.8-5.23 1.47 1.36-6.2 6.77z"/></svg>
                                        </span>
                                        <span class="text-[#71767b] truncate">@TechNewsDaily</span>
                                        <span class="text-[#71767b] flex-shrink-0">-</span>
                                        <span class="text-[#71767b] flex-shrink-0">4h</span>
                                    </div>
                                    <button class="text-[#71767b] hover:bg-[#1d9bf0] hover:bg-opacity-10 hover:text-[#1d9bf0] p-2 rounded-full transition duration-200">
                                        <span class="material-symbols-outlined text-base">more_horiz</span>
                                    </button>
                                </div>
                                <p class="mt-1 text-[15px] text-[#e7e9ea] leading-normal break-words">Breaking: Revolutionary AI breakthrough shows 95% accuracy in medical diagnosis. This could transform healthcare worldwide.</p>
                                <div class="mt-3 rounded-2xl overflow-hidden border border-[#2f3336]">
                                    <img src="https://images.unsplash.com/photo-1677442d019cecf16dc6e70566546cd62?w=500&h=300&fit=crop" alt="News image" class="w-full">
                                </div>
                                <div class="mt-3 flex justify-between text-[#71767b] text-[13px] max-w-md gap-2">
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">chat_bubble</span>
                                        <span>345</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#00ba7c] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#00ba7c] group-hover:bg-opacity-10 p-2 rounded-full">repeat</span>
                                        <span>2.1K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#f91880] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#f91880] group-hover:bg-opacity-10 p-2 rounded-full">favorite</span>
                                        <span>8.9K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">bar_chart</span>
                                        <span>890K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">share</span>
                                    </div>
                            </div>
                    </div>

                    <!-- Tweet 3 -->
                    <div class="tweet-hover border-b border-[#2f3336] p-4 cursor-pointer transition duration-200">
                        <div class="flex gap-3">
                            <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=prog" alt="Avatar" class="w-10 h-10 rounded-full object-cover flex-shrink-0">
                            <div class="flex-1 min-w-0">
                                <div class="flex items-center justify-between">
                                    <div class="flex items-center gap-1 min-w-0">
                                        <span class="font-bold hover:underline truncate">Programming Insight</span>
                                        <span class="text-[#71767b] truncate">@ProgInsight</span>
                                        <span class="text-[#71767b] flex-shrink-0">-</span>
                                        <span class="text-[#71767b] flex-shrink-0">6h</span>
                                    </div>
                                    <button class="text-[#71767b] hover:bg-[#1d9bf0] hover:bg-opacity-10 hover:text-[#1d9bf0] p-2 rounded-full transition duration-200">
                                        <span class="material-symbols-outlined text-base">more_horiz</span>
                                    </button>
                                </div>
                                <p class="mt-1 text-[15px] text-[#e7e9ea] leading-normal break-words">Clean code is not about writing code that the machine can understand. It is about writing code that other humans can understand. Quality matters!</p>
                                <div class="mt-3 flex justify-between text-[#71767b] text-[13px] max-w-md gap-2">
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">chat_bubble</span>
                                        <span>892</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#00ba7c] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#00ba7c] group-hover:bg-opacity-10 p-2 rounded-full">repeat</span>
                                        <span>3.2K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#f91880] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#f91880] group-hover:bg-opacity-10 p-2 rounded-full">favorite</span>
                                        <span>15K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">bar_chart</span>
                                        <span>2.1M</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">share</span>
                                    </div>
                            </div>
                    </div>

                    <!-- Tweet 4 -->
                    <div class="tweet-hover border-b border-[#2f3336] p-4 cursor-pointer transition duration-200">
                        <div class="flex gap-3">
                            <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=dev" alt="Avatar" class="w-10 h-10 rounded-full object-cover flex-shrink-0">
                            <div class="flex-1 min-w-0">
                                <div class="flex items-center justify-between">
                                    <div class="flex items-center gap-1 min-w-0">
                                        <span class="font-bold hover:underline truncate">Web Dev Pro</span>
                                        <span class="text-[#71767b] truncate">@WebDevPro</span>
                                        <span class="text-[#71767b] flex-shrink-0">-</span>
                                        <span class="text-[#71767b] flex-shrink-0">8h</span>
                                    </div>
                                    <button class="text-[#71767b] hover:bg-[#1d9bf0] hover:bg-opacity-10 hover:text-[#1d9bf0] p-2 rounded-full transition duration-200">
                                        <span class="material-symbols-outlined text-base">more_horiz</span>
                                    </button>
                                </div>
                                <p class="mt-1 text-[15px] text-[#e7e9ea] leading-normal break-words">Just launched my new portfolio website! Built with React, Tailwind, and Vite. Performance score: 98/100</p>
                                <div class="mt-3 flex justify-between text-[#71767b] text-[13px] max-w-md gap-2">
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">chat_bubble</span>
                                        <span>234</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#00ba7c] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#00ba7c] group-hover:bg-opacity-10 p-2 rounded-full">repeat</span>
                                        <span>1.8K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#f91880] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#f91880] group-hover:bg-opacity-10 p-2 rounded-full">favorite</span>
                                        <span>6.5K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">bar_chart</span>
                                        <span>750K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">share</span>
                                    </div>
                            </div>
                    </div>

                    <!-- Tweet 5 -->
                    <div class="tweet-hover border-b border-[#2f3336] p-4 cursor-pointer transition duration-200">
                        <div class="flex gap-3">
                            <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=design" alt="Avatar" class="w-10 h-10 rounded-full object-cover flex-shrink-0">
                            <div class="flex-1 min-w-0">
                                <div class="flex items-center justify-between">
                                    <div class="flex items-center gap-1 min-w-0">
                                        <span class="font-bold hover:underline truncate">Design Studio</span>
                                        <span class="text-[#1d9bf0] flex-shrink-0">
                                            <svg viewBox="0 0 24 24" class="w-4 h-4 fill-current"><path d="M22.25 12c0-1.43-.88-2.67-2.19-3.34.46-1.39.2-2.9-.81-3.91s-2.52-1.27-3.91-.81c-.66-1.31-1.91-2.19-3.34-2.19s-2.67.88-3.33 2.19c-1.4-.46-2.91-.2-3.92.81s-1.26 2.52-.8 3.91c-1.31.67-2.2 1.91-2.2 3.34s.89 2.67 2.2 3.34c-.46 1.39-.21 2.9.8 3.91s2.52 1.26 3.91.81c.67 1.31 1.91 2.19 3.34 2.19s2.68-.88 3.34-2.19c1.39.45 2.9.2 3.91-.81s1.27-2.52.81-3.91c1.31-.67 2.19-1.91 2.19-3.34zm-11.71 4.2L6.8 12.46l1.41-1.42 2.26 2.26 4.8-5.23 1.47 1.36-6.2 6.77z"/></svg>
                                        </span>
                                        <span class="text-[#71767b] truncate">@DesignStudio</span>
                                        <span class="text-[#71767b] flex-shrink-0">-</span>
                                        <span class="text-[#71767b] flex-shrink-0">10h</span>
                                    </div>
                                    <button class="text-[#71767b] hover:bg-[#1d9bf0] hover:bg-opacity-10 hover:text-[#1d9bf0] p-2 rounded-full transition duration-200">
                                        <span class="material-symbols-outlined text-base">more_horiz</span>
                                    </button>
                                </div>
                                <p class="mt-1 text-[15px] text-[#e7e9ea] leading-normal break-words">New design system released! Modern, accessible, and production-ready. Check out our documentation and start building beautiful UIs today.</p>
                                <div class="mt-3 flex justify-between text-[#71767b] text-[13px] max-w-md gap-2">
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">chat_bubble</span>
                                        <span>567</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#00ba7c] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#00ba7c] group-hover:bg-opacity-10 p-2 rounded-full">repeat</span>
                                        <span>4.2K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#f91880] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#f91880] group-hover:bg-opacity-10 p-2 rounded-full">favorite</span>
                                        <span>19K</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration-200">
                                        <span class="material-symbols-outlined text-lg group-hover:bg-[#1d9bf0] group-hover:bg-opacity-10 p-2 rounded-full">bar_chart</span>
                                        <span>3.4M</span>
                                    </div>
                                    <div class="flex items-center gap-2 hover:text-[#1d9bf0] group cursor-pointer transition duration
'''
