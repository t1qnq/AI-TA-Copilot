<!-- Design System -->
<!DOCTYPE html>

<html class="light" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Recap AI Hub - EduMonitor</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com" rel="preconnect"/>
<link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
          darkMode: "class",
          theme: {
            extend: {
              "colors": {
                      "outline": "#757684",
                      "secondary-fixed": "#e1e0ff",
                      "on-secondary-fixed-variant": "#2f2ebe",
                      "inverse-surface": "#2d3133",
                      "on-primary-fixed-variant": "#293ca0",
                      "on-primary": "#ffffff",
                      "inverse-primary": "#bac3ff",
                      "surface": "#f7f9fb",
                      "primary-container": "#3f51b5",
                      "on-secondary-fixed": "#07006c",
                      "secondary-container": "#6063ee",
                      "outline-variant": "#c5c5d4",
                      "on-secondary-container": "#fffbff",
                      "secondary": "#4648d4",
                      "background": "#f7f9fb",
                      "primary": "#24389c",
                      "surface-container-lowest": "#ffffff",
                      "surface-tint": "#4355b9",
                      "tertiary-fixed-dim": "#ffb784",
                      "tertiary-container": "#8f4700",
                      "surface-container-low": "#f2f4f6",
                      "on-primary-fixed": "#00105c",
                      "surface-variant": "#e0e3e5",
                      "on-primary-container": "#cacfff",
                      "on-tertiary-fixed-variant": "#713700",
                      "tertiary": "#6c3400",
                      "inverse-on-surface": "#eff1f3",
                      "surface-container-highest": "#e0e3e5",
                      "surface-dim": "#d8dadc",
                      "on-tertiary-container": "#ffc7a2",
                      "error": "#ba1a1a",
                      "on-tertiary-fixed": "#301400",
                      "on-background": "#191c1e",
                      "on-surface-variant": "#454652",
                      "secondary-fixed-dim": "#c0c1ff",
                      "error-container": "#ffdad6",
                      "surface-container-high": "#e6e8ea",
                      "surface-container": "#eceef0",
                      "on-secondary": "#ffffff",
                      "primary-fixed": "#dee0ff",
                      "on-error": "#ffffff",
                      "primary-fixed-dim": "#bac3ff",
                      "on-tertiary": "#ffffff",
                      "on-surface": "#191c1e",
                      "tertiary-fixed": "#ffdcc6",
                      "surface-bright": "#f7f9fb",
                      "on-error-container": "#93000a"
              },
              "borderRadius": {
                      "DEFAULT": "0.25rem",
                      "lg": "0.5rem",
                      "xl": "0.75rem",
                      "full": "9999px"
              },
              "spacing": {
                      "sm": "12px",
                      "xl": "32px",
                      "sidebar_width": "260px",
                      "md": "16px",
                      "base": "4px",
                      "container_gutter": "24px",
                      "lg": "24px",
                      "xs": "8px"
              },
              "fontFamily": {
                      "h3": ["Inter"],
                      "label-sm": ["Inter"],
                      "body-lg": ["Inter"],
                      "body-md": ["Inter"],
                      "h2": ["Inter"],
                      "h1": ["Inter"]
              },
              "fontSize": {
                      "h3": ["16px", {"lineHeight": "24px", "fontWeight": "600"}],
                      "label-sm": ["12px", {"lineHeight": "16px", "fontWeight": "500"}],
                      "body-lg": ["16px", {"lineHeight": "24px", "fontWeight": "400"}],
                      "body-md": ["14px", {"lineHeight": "20px", "fontWeight": "400"}],
                      "h2": ["20px", {"lineHeight": "28px", "letterSpacing": "-0.01em", "fontWeight": "600"}],
                      "h1": ["24px", {"lineHeight": "32px", "letterSpacing": "-0.02em", "fontWeight": "600"}]
              }
            }
          }
        }
    </script>
<style>
        /* Level 1 ambient shadow definition */
        .ambient-shadow {
            box-shadow: 0px 4px 15px rgba(36, 56, 156, 0.04);
        }
        /* AI subtle gradient highlight */
        .ai-gradient-bg {
            background: linear-gradient(135deg, rgba(225, 224, 255, 0.4) 0%, rgba(247, 249, 251, 1) 100%);
        }
    </style>
</head>
<body class="bg-background font-body-md text-body-md text-on-surface antialiased">
<!-- SideNavBar (Shared Component) -->
<nav class="bg-surface-container-lowest fixed left-0 top-0 h-full w-sidebar_width border-r border-outline-variant shadow-sm flex flex-col p-container_gutter transition-all duration-200 ease-in-out z-50">
<!-- Header -->
<div class="mb-xl flex flex-col">
<h2 class="font-h2 text-h2 text-primary">EduMonitor</h2>
<span class="font-body-md text-body-md text-on-surface-variant">TA Dashboard</span>
</div>
<!-- Main Navigation -->
<div class="flex-1 flex flex-col gap-xs">
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface transition-colors px-sm py-xs hover:bg-surface-container-high rounded-lg" href="#">
<span class="material-symbols-outlined">monitoring</span>
<span class="font-body-md text-body-md">Monitoring</span>
</a>
<!-- Active State Navigation -->
<a class="flex items-center gap-sm bg-secondary-container text-on-secondary-container font-h3 text-h3 rounded-lg px-sm py-xs transition-all duration-200 ease-in-out" href="#">
<span class="material-symbols-outlined">psychology</span>
<span>Recap AI</span>
</a>
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface transition-colors px-sm py-xs hover:bg-surface-container-high rounded-lg" href="#">
<span class="material-symbols-outlined">campaign</span>
<span class="font-body-md text-body-md">Announcements</span>
</a>
</div>
<!-- Footer Navigation -->
<div class="mt-auto flex flex-col gap-xs pt-md border-t border-outline-variant/50">
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface transition-colors px-sm py-xs hover:bg-surface-container-high rounded-lg" href="#">
<span class="material-symbols-outlined">settings</span>
<span class="font-body-md text-body-md">Settings</span>
</a>
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface transition-colors px-sm py-xs hover:bg-surface-container-high rounded-lg" href="#">
<span class="material-symbols-outlined">logout</span>
<span class="font-body-md text-body-md">Log Out</span>
</a>
</div>
</nav>
<!-- TopAppBar (Shared Component) -->
<header class="fixed top-0 right-0 z-40 bg-surface/80 backdrop-blur-md border-b border-outline-variant/30 shadow-sm flex justify-between items-center h-[72px] px-lg w-[calc(100%-260px)] ml-[260px]"><div class="flex items-center gap-sm">
<h1 class="font-h1 text-h1 text-primary">Recap AI Hub</h1>
</div>
<div class="flex items-center gap-md">
<div class="flex items-center gap-xs">
<button class="w-[40px] h-[40px] rounded-full flex items-center justify-center text-on-surface-variant hover:bg-surface-container-low active:scale-95 transition-transform cursor-pointer">
<span class="material-symbols-outlined">help</span>
</button>
<button class="w-[40px] h-[40px] rounded-full flex items-center justify-center text-on-surface-variant hover:bg-surface-container-low active:scale-95 transition-transform cursor-pointer">
<span class="material-symbols-outlined">refresh</span>
</button>
</div>
<div class="w-[40px] h-[40px] rounded-full bg-primary-container flex items-center justify-center overflow-hidden border border-outline-variant/30 cursor-pointer">
<img alt="TA Profile" class="w-full h-full object-cover" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAaCbBS_-GhUzJC_CmfBmR5nQRIX7XUQE_FvipQhNaikJa1NRbwO-OPKncG5GvYoxZXLxPNBihREP2jr62owZ6yKbMMVwO79z9JCkv7A2_Fj6swthvemdSyIzUJuS3G-234SorA2gTp-FcekI5_QOJ-eCDKgK-20hukexG-kUoUj1l_a2xXC3i-UvcgaVtc-rU81jaUfKg1ucqgvoXEKAo1mPQIBNukt-I6gvdpsI52BTu7nobbTi3ODjLHoafhJF52Oem43YsXcKM"/>
</div>
</div></header>
<!-- Main Content Area -->
<main class="ml-sidebar_width mt-[72px] p-container_gutter min-h-[calc(100vh-72px)]">
<!-- Page Header -->
<div class="mb-lg flex flex-col gap-base">
<h2 class="font-h2 text-h2 text-on-surface flex items-center gap-xs">
<span class="material-symbols-outlined text-primary" style="font-variation-settings: 'FILL' 1;">psychology</span>
                Recap AI Hub
            </h2>
<p class="font-body-md text-body-md text-on-surface-variant">Synthesize course materials, generate intelligent summaries, and schedule distributions.</p>
</div>
<!-- 12-Column Grid Layout -->
<div class="grid grid-cols-1 lg:grid-cols-12 gap-container_gutter items-start">
<!-- Left Column: Data Sources (3 cols) -->
<div class="lg:col-span-3 flex flex-col gap-md">
<div class="bg-surface-container-lowest rounded-[16px] border border-outline-variant ambient-shadow p-lg flex flex-col gap-md h-full">
<div class="flex items-center justify-between">
<h3 class="font-h3 text-h3 text-on-surface">Data Sources</h3>
<button class="w-[32px] h-[32px] rounded-full flex items-center justify-center hover:bg-surface-container-low text-on-surface-variant transition-colors">
<span class="material-symbols-outlined text-[20px]">add</span>
</button>
</div>
<!-- Drag & Drop Zone -->
<div class="border-2 border-dashed border-primary-fixed rounded-lg p-md flex flex-col items-center justify-center gap-sm bg-surface-bright cursor-pointer hover:bg-surface-container-low transition-colors text-center">
<span class="material-symbols-outlined text-primary text-[32px]">cloud_upload</span>
<div class="flex flex-col gap-base">
<span class="font-label-sm text-label-sm text-primary">Click or drag files here</span>
<span class="font-label-sm text-label-sm text-on-surface-variant text-[10px]">PDF, DOCX, TXT, MP4 (Max 50MB)</span>
</div>
</div>
<!-- Uploaded Materials List -->
<div class="flex flex-col gap-sm mt-xs">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Processing Queue</span>
<!-- Item: Processing -->
<div class="flex items-center gap-sm p-sm rounded-lg bg-surface-container-low border border-outline-variant/50">
<span class="material-symbols-outlined text-tertiary-container">description</span>
<div class="flex flex-col flex-1 min-w-0">
<span class="font-label-sm text-label-sm text-on-surface truncate">Lecture_4_Transcript.pdf</span>
<span class="font-label-sm text-label-sm text-on-surface-variant text-[10px]">Analyzing content...</span>
</div>
<div class="bg-tertiary-fixed/30 text-tertiary px-[8px] py-[2px] rounded-full flex items-center gap-[4px]">
<span class="material-symbols-outlined text-[12px] animate-spin">sync</span>
<span class="font-label-sm text-[10px] font-semibold">AI</span>
</div>
</div>
<!-- Item: Done -->
<div class="flex items-center gap-sm p-sm rounded-lg bg-surface-container-lowest border border-outline-variant/50">
<span class="material-symbols-outlined text-outline">slideshow</span>
<div class="flex flex-col flex-1 min-w-0">
<span class="font-label-sm text-label-sm text-on-surface truncate">Week4_Slides_Deck.pptx</span>
<span class="font-label-sm text-label-sm text-on-surface-variant text-[10px]">Ready</span>
</div>
<span class="material-symbols-outlined text-primary text-[16px]">check_circle</span>
</div>
</div>
</div>
</div>
<!-- Center Column: AI Summary Preview (6 cols) -->
<div class="lg:col-span-6 flex flex-col gap-md">
<div class="bg-surface-container-lowest rounded-[16px] border border-outline-variant ambient-shadow flex flex-col overflow-hidden h-[calc(100vh-220px)] min-h-[600px]">
<!-- Header & Toolbar -->
<div class="border-b border-outline-variant p-md flex flex-col gap-sm bg-surface-bright">
<div class="flex items-center justify-between">
<h3 class="font-h3 text-h3 text-on-surface flex items-center gap-xs">
<span class="material-symbols-outlined text-primary-container">auto_awesome</span>
                                AI Summary Preview
                            </h3>
<div class="flex items-center gap-xs">
<span class="font-label-sm text-label-sm text-on-surface-variant">Last saved: 2 mins ago</span>
</div>
</div>
<!-- Rich Text Toolbar -->
<div class="flex items-center gap-xs bg-surface-container-low rounded-md p-[4px] border border-outline-variant/50 w-fit">
<button class="w-[28px] h-[28px] rounded flex items-center justify-center hover:bg-surface-container-highest text-on-surface"><span class="material-symbols-outlined text-[18px]">format_bold</span></button>
<button class="w-[28px] h-[28px] rounded flex items-center justify-center hover:bg-surface-container-highest text-on-surface"><span class="material-symbols-outlined text-[18px]">format_italic</span></button>
<div class="w-[1px] h-[16px] bg-outline-variant/50 mx-[4px]"></div>
<button class="w-[28px] h-[28px] rounded flex items-center justify-center hover:bg-surface-container-highest text-on-surface"><span class="material-symbols-outlined text-[18px]">format_list_bulleted</span></button>
<button class="w-[28px] h-[28px] rounded flex items-center justify-center hover:bg-surface-container-highest text-on-surface"><span class="material-symbols-outlined text-[18px]">format_list_numbered</span></button>
<div class="w-[1px] h-[16px] bg-outline-variant/50 mx-[4px]"></div>
<button class="w-[28px] h-[28px] rounded flex items-center justify-center hover:bg-surface-container-highest text-on-surface"><span class="material-symbols-outlined text-[18px]">link</span></button>
</div>
</div>
<!-- Editor Content Area -->
<div class="flex-1 p-lg overflow-y-auto flex flex-col gap-lg bg-surface-container-lowest">
<!-- Generated Recap -->
<div class="flex flex-col gap-sm">
<h4 class="font-h3 text-h3 text-primary">Lecture 4 Recap: Advanced Machine Learning Models</h4>
<p class="font-body-lg text-body-lg text-on-surface leading-relaxed">
                                This session covered the foundational differences between supervised and unsupervised learning algorithms. The core focus was on understanding Support Vector Machines (SVMs) and their application in high-dimensional spaces. We also touched upon the concept of 'kernel trick' for non-linear data separation.
                            </p>
</div>
<!-- AI Highlight Box: Key Takeaways -->
<div class="ai-gradient-bg rounded-lg border border-primary-fixed p-md flex flex-col gap-sm relative overflow-hidden">
<div class="absolute top-0 left-0 w-[4px] h-full bg-primary-container"></div>
<h4 class="font-h3 text-h3 text-on-primary-fixed flex items-center gap-xs">
                                Key Takeaways
                                <span class="bg-primary-container/10 text-primary-container px-[6px] py-[2px] rounded-full font-label-sm text-[10px]">AI Extracted</span>
</h4>
<ul class="list-disc pl-md font-body-md text-body-md text-on-surface-variant flex flex-col gap-xs">
<li>SVMs are highly effective in finding the optimal hyperplane for classification.</li>
<li>The choice of kernel (linear, polynomial, RBF) significantly impacts model performance.</li>
<li>Overfitting remains a risk if hyperparameters (like C and gamma) are not carefully tuned via cross-validation.</li>
</ul>
</div>
<!-- Suggested Quiz Questions -->
<div class="flex flex-col gap-sm">
<h4 class="font-h3 text-h3 text-on-surface">Suggested Quiz Questions</h4>
<div class="bg-surface-container border border-outline-variant/50 rounded-lg p-sm flex flex-col gap-xs">
<p class="font-body-md text-body-md text-on-surface font-medium">Q1: What is the primary purpose of the 'kernel trick' in SVMs?</p>
<p class="font-body-md text-body-md text-on-surface-variant pl-md border-l-2 border-outline-variant/30">A: To compute the dot product of data points in a higher-dimensional space without explicitly transforming them, allowing for non-linear classification.</p>
</div>
<div class="bg-surface-container border border-outline-variant/50 rounded-lg p-sm flex flex-col gap-xs">
<p class="font-body-md text-body-md text-on-surface font-medium">Q2: How does a high value of 'C' affect the margin in an SVM?</p>
<p class="font-body-md text-body-md text-on-surface-variant pl-md border-l-2 border-outline-variant/30">A: A high C value creates a smaller-margin hyperplane, aiming to classify all training examples correctly, which may lead to overfitting.</p>
</div>
</div>
</div>
<!-- Footer Actions -->
<div class="border-t border-outline-variant p-md bg-surface-bright flex items-center justify-between">
<button class="inline-flex items-center gap-xs font-label-sm text-label-sm text-primary hover:bg-primary-fixed/50 px-sm py-xs rounded-lg transition-colors cursor-pointer">
<span class="material-symbols-outlined text-[18px]">refresh</span>
                            Regenerate with AI
                        </button>
<div class="flex gap-sm">
<button class="border border-outline-variant text-on-surface-variant hover:text-on-surface hover:bg-surface-container-low rounded-lg px-lg py-sm font-label-sm transition-colors cursor-pointer">
                                Discard
                            </button>
<button class="bg-surface-container-low text-primary border border-primary/20 hover:bg-surface-container-high rounded-lg px-lg py-sm font-label-sm transition-colors cursor-pointer">
                                Save Draft
                            </button>
</div>
</div>
</div>
</div>
<!-- Right Column: Distribution Settings (3 cols) -->
<div class="lg:col-span-3 flex flex-col gap-md">
<div class="bg-surface-container-lowest rounded-[16px] border border-outline-variant ambient-shadow p-lg flex flex-col gap-lg h-full">
<h3 class="font-h3 text-h3 text-on-surface border-b border-outline-variant/50 pb-sm">Distribution Settings</h3>
<!-- Schedule Section -->
<div class="flex flex-col gap-sm">
<label class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Publish Timing</label>
<div class="flex flex-col gap-xs">
<div class="relative w-full">
<span class="material-symbols-outlined absolute left-sm top-1/2 -translate-y-1/2 text-outline">calendar_today</span>
<input class="w-full h-[48px] pl-[40px] pr-sm rounded border border-outline-variant bg-surface-container-lowest text-body-md text-on-surface focus:ring-2 focus:ring-primary focus:border-transparent outline-none" type="date"/>
</div>
<div class="relative w-full">
<span class="material-symbols-outlined absolute left-sm top-1/2 -translate-y-1/2 text-outline">schedule</span>
<input class="w-full h-[48px] pl-[40px] pr-sm rounded border border-outline-variant bg-surface-container-lowest text-body-md text-on-surface focus:ring-2 focus:ring-primary focus:border-transparent outline-none" type="time"/>
</div>
</div>
</div>
<!-- Target Channels Section -->
<div class="flex flex-col gap-sm">
<label class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Target Channels</label>
<div class="flex flex-col gap-xs bg-surface-container p-sm rounded-lg border border-outline-variant/30">
<label class="flex items-center gap-sm cursor-pointer p-xs hover:bg-surface-container-high rounded transition-colors">
<input checked="" class="w-[18px] h-[18px] rounded-sm border-outline text-primary focus:ring-primary" type="checkbox"/>
<span class="font-body-md text-body-md text-on-surface flex items-center gap-xs">
<span class="material-symbols-outlined text-[18px] text-primary">groups</span>
                                    CS101 General Board
                                </span>
</label>
<label class="flex items-center gap-sm cursor-pointer p-xs hover:bg-surface-container-high rounded transition-colors">
<input checked="" class="w-[18px] h-[18px] rounded-sm border-outline text-primary focus:ring-primary" type="checkbox"/>
<span class="font-body-md text-body-md text-on-surface flex items-center gap-xs">
<span class="material-symbols-outlined text-[18px] text-tertiary">forum</span>
                                    Week 4 Study Group
                                </span>
</label>
<label class="flex items-center gap-sm cursor-pointer p-xs hover:bg-surface-container-high rounded transition-colors">
<input class="w-[18px] h-[18px] rounded-sm border-outline text-primary focus:ring-primary" type="checkbox"/>
<span class="font-body-md text-body-md text-on-surface flex items-center gap-xs">
<span class="material-symbols-outlined text-[18px] text-outline">campaign</span>
                                    Canvas Announcement
                                </span>
</label>
</div>
</div>
<!-- Notification Toggle -->
<div class="flex items-center justify-between py-sm border-t border-outline-variant/50 mt-auto">
<div class="flex flex-col">
<span class="font-body-md text-body-md text-on-surface">Notify Students</span>
<span class="font-label-sm text-label-sm text-on-surface-variant">Send push alert upon publish</span>
</div>
<!-- Custom Toggle Switch (CSS only approach) -->
<label class="relative inline-flex items-center cursor-pointer">
<input checked="" class="sr-only peer" type="checkbox"/>
<div class="w-11 h-6 bg-surface-variant peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-primary"></div>
</label>
</div>
<!-- Final Action -->
<button class="w-full bg-primary text-on-primary rounded-lg h-[48px] font-body-md font-medium hover:bg-surface-tint transition-colors flex items-center justify-center gap-sm shadow-sm cursor-pointer mt-sm">
<span class="material-symbols-outlined text-[20px]">send</span>
                        Schedule Post
                    </button>
</div>
</div>
</div>
</main>
</body></html>

<!-- image.png -->
<!DOCTYPE html>

<html lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>EduMonitor - Student Monitoring</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    "colors": {
                        "outline": "#757684",
                        "secondary-fixed": "#e1e0ff",
                        "on-secondary-fixed-variant": "#2f2ebe",
                        "inverse-surface": "#2d3133",
                        "on-primary-fixed-variant": "#293ca0",
                        "on-primary": "#ffffff",
                        "inverse-primary": "#bac3ff",
                        "surface": "#f7f9fb",
                        "primary-container": "#3f51b5",
                        "on-secondary-fixed": "#07006c",
                        "secondary-container": "#6063ee",
                        "outline-variant": "#c5c5d4",
                        "on-secondary-container": "#fffbff",
                        "secondary": "#4648d4",
                        "background": "#f7f9fb",
                        "primary": "#24389c",
                        "surface-container-lowest": "#ffffff",
                        "surface-tint": "#4355b9",
                        "tertiary-fixed-dim": "#ffb784",
                        "tertiary-container": "#8f4700",
                        "surface-container-low": "#f2f4f6",
                        "on-primary-fixed": "#00105c",
                        "surface-variant": "#e0e3e5",
                        "on-primary-container": "#cacfff",
                        "on-tertiary-fixed-variant": "#713700",
                        "tertiary": "#6c3400",
                        "inverse-on-surface": "#eff1f3",
                        "surface-container-highest": "#e0e3e5",
                        "surface-dim": "#d8dadc",
                        "on-tertiary-container": "#ffc7a2",
                        "error": "#ba1a1a",
                        "on-tertiary-fixed": "#301400",
                        "on-background": "#191c1e",
                        "on-surface-variant": "#454652",
                        "secondary-fixed-dim": "#c0c1ff",
                        "error-container": "#ffdad6",
                        "surface-container-high": "#e6e8ea",
                        "surface-container": "#eceef0",
                        "on-secondary": "#ffffff",
                        "primary-fixed": "#dee0ff",
                        "on-error": "#ffffff",
                        "primary-fixed-dim": "#bac3ff",
                        "on-tertiary": "#ffffff",
                        "on-surface": "#191c1e",
                        "tertiary-fixed": "#ffdcc6",
                        "surface-bright": "#f7f9fb",
                        "on-error-container": "#93000a"
                    },
                    "borderRadius": {
                        "DEFAULT": "0.25rem",
                        "lg": "0.5rem",
                        "xl": "0.75rem",
                        "full": "9999px"
                    },
                    "spacing": {
                        "sm": "12px",
                        "xl": "32px",
                        "sidebar_width": "260px",
                        "md": "16px",
                        "base": "4px",
                        "container_gutter": "24px",
                        "lg": "24px",
                        "xs": "8px"
                    },
                    "fontFamily": {
                        "h3": ["Inter"],
                        "label-sm": ["Inter"],
                        "body-lg": ["Inter"],
                        "body-md": ["Inter"],
                        "h2": ["Inter"],
                        "h1": ["Inter"]
                    },
                    "fontSize": {
                        "h3": ["16px", { "lineHeight": "24px", "fontWeight": "600" }],
                        "label-sm": ["12px", { "lineHeight": "16px", "fontWeight": "500" }],
                        "body-lg": ["16px", { "lineHeight": "24px", "fontWeight": "400" }],
                        "body-md": ["14px", { "lineHeight": "20px", "fontWeight": "400" }],
                        "h2": ["20px", { "lineHeight": "28px", "letterSpacing": "-0.01em", "fontWeight": "600" }],
                        "h1": ["24px", { "lineHeight": "32px", "letterSpacing": "-0.02em", "fontWeight": "600" }]
                    }
                }
            }
        }
    </script>
<style>
        .shadow-soft { box-shadow: 0 4px 15px rgba(36, 56, 156, 0.04); }
        .shadow-popover { box-shadow: 0 8px 30px rgba(36, 56, 156, 0.08); }
    </style>
</head>
<body class="bg-background text-on-background font-body-md min-h-screen">
<!-- SideNavBar -->
<nav class="fixed left-0 top-0 h-full w-sidebar_width bg-surface-container-lowest border-r border-outline-variant shadow-sm flex flex-col p-container_gutter z-50">
<div class="flex items-center gap-sm mb-xl">
<div class="w-10 h-10 rounded-lg bg-primary text-on-primary flex items-center justify-center font-bold text-lg">EM</div>
<div>
<h1 class="font-h2 text-h2 text-primary">EduMonitor</h1>
<p class="font-label-sm text-label-sm text-on-surface-variant">TA Dashboard</p>
</div>
</div>
<div class="flex flex-col gap-xs flex-grow">
<a class="flex items-center gap-sm bg-secondary-container text-on-secondary-container font-h3 text-h3 rounded-lg px-sm py-xs transition-all duration-200 ease-in-out" href="#">
<span class="material-symbols-outlined">monitoring</span>
                Monitoring
            </a>
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-colors px-sm py-xs rounded-lg font-body-md text-body-md transition-all duration-200 ease-in-out" href="#">
<span class="material-symbols-outlined">psychology</span>
                Recap AI
            </a>
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-colors px-sm py-xs rounded-lg font-body-md text-body-md transition-all duration-200 ease-in-out" href="#">
<span class="material-symbols-outlined">campaign</span>
                Announcements
            </a>
</div>
<div class="flex flex-col gap-xs mt-auto pt-lg border-t border-outline-variant/50">
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-colors px-sm py-xs rounded-lg font-body-md text-body-md transition-all duration-200 ease-in-out" href="#">
<span class="material-symbols-outlined">settings</span>
                Settings
            </a>
<a class="flex items-center gap-sm text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-colors px-sm py-xs rounded-lg font-body-md text-body-md transition-all duration-200 ease-in-out" href="#">
<span class="material-symbols-outlined">logout</span>
                Log Out
            </a>
</div>
</nav>
<!-- TopAppBar -->
<header class="fixed top-0 right-0 z-40 bg-surface/80 backdrop-blur-md flex justify-between items-center h-[72px] px-lg w-[calc(100%-260px)] ml-[260px] border-b border-outline-variant/30 shadow-sm">
<div class="flex items-center gap-lg">
<h2 class="font-h1 text-h1 text-primary">Monitoring</h2>
</div>
<div class="flex items-center gap-md">
<button class="p-xs text-on-surface-variant hover:bg-surface-container-low rounded-full active:scale-95 transition-transform">
<span class="material-symbols-outlined">refresh</span>
</button>
<button class="p-xs text-on-surface-variant hover:bg-surface-container-low rounded-full active:scale-95 transition-transform">
<span class="material-symbols-outlined">help_outline</span>
</button>
<div class="w-10 h-10 rounded-full bg-primary-fixed overflow-hidden border border-outline-variant">
<img alt="TA Profile" class="w-full h-full object-cover" data-alt="A professional headshot of a female teaching assistant with glasses, smiling softly. The lighting is bright and evenly distributed, casting a gentle, welcoming glow. The background is a clean, out-of-focus light gray office setting, perfectly matching the modern, minimalist aesthetic of the dashboard UI. Colors are natural but lean towards a cool, sophisticated palette." src="https://lh3.googleusercontent.com/aida-public/AB6AXuAu9U5gcbW7-_IAtSI_zofG4lL0oTy_7rRogc2VKSVpINuvzHCwquL1uOgqCSJ46AXHZwt8TzGWmupP-Ja4OF-A1ZX5rTB8oRlxyC2RBxl0aKHR6oXx2-8otc4FztfpWYqEc6HE8Zf-U0YB-eQRiOseHbRsnoWGAlkZ6hFjvmXULk_dnd3D-BwtFeOJLAOFdJGznKVBkm7nBZ1KL2CnlzBDWgOPAQhb_cLrTR74wPyu8lBY2tywqkWtzCXvRH3vALFXztz4EuSxQls"/>
</div>
</div>
</header>
<!-- Main Content Area -->
<main class="pt-[96px] pl-[284px] pr-lg pb-xl grid grid-cols-12 gap-container_gutter min-h-screen">
<!-- Left Column: Metrics & Data Table -->
<div class="col-span-12 xl:col-span-9 flex flex-col gap-container_gutter">
<!-- KPI Cards Row -->
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-sm">
<!-- Card 1 -->
<div class="bg-surface-container-lowest rounded-xl p-md shadow-soft border border-outline-variant/30 flex flex-col justify-between">
<div class="flex justify-between items-start mb-sm">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Critical Alerts</span>
<div class="p-xs bg-error-container rounded-md text-error">
<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">warning</span>
</div>
</div>
<div>
<h3 class="font-h1 text-h1 text-on-background">12</h3>
<p class="font-body-md text-body-md text-error flex items-center gap-1 mt-1">
<span class="material-symbols-outlined text-[16px]">trending_up</span> +3 this week
                        </p>
</div>
</div>
<!-- Card 2 -->
<div class="bg-surface-container-lowest rounded-xl p-md shadow-soft border border-outline-variant/30 flex flex-col justify-between">
<div class="flex justify-between items-start mb-sm">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">High Risk</span>
<div class="p-xs bg-tertiary-fixed rounded-md text-tertiary">
<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">person_alert</span>
</div>
</div>
<div>
<h3 class="font-h1 text-h1 text-on-background">45</h3>
<p class="font-body-md text-body-md text-on-surface-variant flex items-center gap-1 mt-1">
<span class="material-symbols-outlined text-[16px]">horizontal_rule</span> Steady
                        </p>
</div>
</div>
<!-- Card 3 -->
<div class="bg-surface-container-lowest rounded-xl p-md shadow-soft border border-outline-variant/30 flex flex-col justify-between">
<div class="flex justify-between items-start mb-sm">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Avg Engagement</span>
<div class="p-xs bg-primary-fixed rounded-md text-primary">
<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">analytics</span>
</div>
</div>
<div>
<h3 class="font-h1 text-h1 text-on-background">78%</h3>
<p class="font-body-md text-body-md text-primary flex items-center gap-1 mt-1">
<span class="material-symbols-outlined text-[16px]">trending_up</span> +5% vs last week
                        </p>
</div>
</div>
<!-- Card 4 -->
<div class="bg-surface-container-lowest rounded-xl p-md shadow-soft border border-outline-variant/30 flex flex-col justify-between relative overflow-hidden">
<div class="absolute right-0 top-0 w-32 h-32 bg-secondary-fixed/50 rounded-full blur-2xl -mr-10 -mt-10"></div>
<div class="flex justify-between items-start mb-sm relative z-10">
<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">AI ROI (Time Saved)</span>
<div class="p-xs bg-secondary-container rounded-md text-on-secondary-container">
<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">psychology</span>
</div>
</div>
<div class="relative z-10">
<h3 class="font-h1 text-h1 text-on-background">14h 20m</h3>
<p class="font-body-md text-body-md text-secondary flex items-center gap-1 mt-1">
                            Based on drafted emails
                        </p>
</div>
</div>
</div>
<!-- Data Table Module -->
<div class="bg-surface-container-lowest rounded-xl shadow-soft border border-outline-variant/30 overflow-hidden flex-grow flex flex-col">
<div class="p-lg border-b border-outline-variant/30 flex justify-between items-center">
<h3 class="font-h2 text-h2 text-on-background">Student Risk Register</h3>
<div class="flex gap-sm">
<button class="px-md py-sm border border-outline-variant rounded-lg font-body-md text-body-md text-on-surface-variant hover:bg-surface-container-low transition-colors flex items-center gap-xs">
<span class="material-symbols-outlined text-[18px]">filter_list</span> Filter
                        </button>
<button class="px-md py-sm bg-primary text-on-primary rounded-lg font-body-md text-body-md hover:bg-surface-tint transition-colors shadow-sm">
                            Export List
                        </button>
</div>
</div>
<div class="overflow-x-auto">
<table class="w-full text-left border-collapse">
<thead>
<tr class="bg-surface-container-low border-b border-outline-variant/30">
<th class="p-sm font-label-sm text-label-sm text-on-surface-variant font-medium pl-lg">Student</th>
<th class="p-sm font-label-sm text-label-sm text-on-surface-variant font-medium">Status</th>
<th class="p-sm font-label-sm text-label-sm text-on-surface-variant font-medium">Risk Signal</th>
<th class="p-sm font-label-sm text-label-sm text-on-surface-variant font-medium">Engagement</th>
<th class="p-sm font-label-sm text-label-sm text-on-surface-variant font-medium">Last Active</th>
<th class="p-sm font-label-sm text-label-sm text-on-surface-variant font-medium pr-lg text-right">Actions</th>
</tr>
</thead>
<tbody class="font-body-md text-body-md text-on-background">
<!-- Row 1 -->
<tr class="border-b border-outline-variant/20 hover:bg-surface/50 transition-colors">
<td class="p-sm pl-lg">
<div class="flex items-center gap-sm">
<div class="w-8 h-8 rounded-full bg-primary-fixed text-primary flex items-center justify-center font-bold text-xs">JD</div>
<span class="font-semibold text-on-background">Jane Doe</span>
</div>
</td>
<td class="p-sm">
<span class="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-error-container text-error">Critical</span>
</td>
<td class="p-sm text-on-surface-variant">Missed 3 assignments</td>
<td class="p-sm">
<div class="flex items-center gap-2">
<div class="w-16 h-2 bg-surface-variant rounded-full overflow-hidden">
<div class="h-full bg-error w-[20%]"></div>
</div>
<span class="text-xs text-on-surface-variant">20%</span>
</div>
</td>
<td class="p-sm text-on-surface-variant">5 days ago</td>
<td class="p-sm pr-lg text-right">
<div class="flex justify-end gap-xs">
<button class="px-3 py-1 bg-secondary-fixed text-on-secondary-fixed text-xs font-medium rounded hover:bg-secondary-fixed-dim transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">edit_document</span> AI Draft
                                        </button>
<button class="px-3 py-1 border border-outline-variant text-on-surface-variant text-xs font-medium rounded hover:bg-surface-container-low transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">check</span> Resolve
                                        </button>
</div>
</td>
</tr>
<!-- Row 2 -->
<tr class="border-b border-outline-variant/20 hover:bg-surface/50 transition-colors">
<td class="p-sm pl-lg">
<div class="flex items-center gap-sm">
<div class="w-8 h-8 rounded-full bg-tertiary-fixed text-tertiary flex items-center justify-center font-bold text-xs">AS</div>
<span class="font-semibold text-on-background">Alex Smith</span>
</div>
</td>
<td class="p-sm">
<span class="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-tertiary-fixed text-tertiary">At Risk</span>
</td>
<td class="p-sm text-on-surface-variant">Low quiz scores</td>
<td class="p-sm">
<div class="flex items-center gap-2">
<div class="w-16 h-2 bg-surface-variant rounded-full overflow-hidden">
<div class="h-full bg-tertiary w-[45%]"></div>
</div>
<span class="text-xs text-on-surface-variant">45%</span>
</div>
</td>
<td class="p-sm text-on-surface-variant">2 days ago</td>
<td class="p-sm pr-lg text-right">
<div class="flex justify-end gap-xs">
<button class="px-3 py-1 bg-secondary-fixed text-on-secondary-fixed text-xs font-medium rounded hover:bg-secondary-fixed-dim transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">edit_document</span> AI Draft
                                        </button>
<button class="px-3 py-1 border border-outline-variant text-on-surface-variant text-xs font-medium rounded hover:bg-surface-container-low transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">check</span> Resolve
                                        </button>
</div>
</td>
</tr>
<!-- Row 3 -->
<tr class="border-b border-outline-variant/20 hover:bg-surface/50 transition-colors">
<td class="p-sm pl-lg">
<div class="flex items-center gap-sm">
<div class="w-8 h-8 rounded-full bg-surface-variant text-on-surface-variant flex items-center justify-center font-bold text-xs">MJ</div>
<span class="font-semibold text-on-background">Michael Johnson</span>
</div>
</td>
<td class="p-sm">
<span class="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-surface-variant text-on-surface-variant">Improving</span>
</td>
<td class="p-sm text-on-surface-variant">Submitted late work</td>
<td class="p-sm">
<div class="flex items-center gap-2">
<div class="w-16 h-2 bg-surface-variant rounded-full overflow-hidden">
<div class="h-full bg-primary w-[65%]"></div>
</div>
<span class="text-xs text-on-surface-variant">65%</span>
</div>
</td>
<td class="p-sm text-on-surface-variant">Today</td>
<td class="p-sm pr-lg text-right">
<div class="flex justify-end gap-xs">
<button class="px-3 py-1 bg-secondary-fixed text-on-secondary-fixed text-xs font-medium rounded hover:bg-secondary-fixed-dim transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">edit_document</span> AI Draft
                                        </button>
<button class="px-3 py-1 border border-outline-variant text-on-surface-variant text-xs font-medium rounded hover:bg-surface-container-low transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">check</span> Resolve
                                        </button>
</div>
</td>
</tr>
<!-- Row 4 -->
<tr class="hover:bg-surface/50 transition-colors">
<td class="p-sm pl-lg">
<div class="flex items-center gap-sm">
<div class="w-8 h-8 rounded-full bg-primary-fixed text-primary flex items-center justify-center font-bold text-xs">EW</div>
<span class="font-semibold text-on-background">Emily White</span>
</div>
</td>
<td class="p-sm">
<span class="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-tertiary-fixed text-tertiary">At Risk</span>
</td>
<td class="p-sm text-on-surface-variant">No login 7 days</td>
<td class="p-sm">
<div class="flex items-center gap-2">
<div class="w-16 h-2 bg-surface-variant rounded-full overflow-hidden">
<div class="h-full bg-tertiary w-[30%]"></div>
</div>
<span class="text-xs text-on-surface-variant">30%</span>
</div>
</td>
<td class="p-sm text-on-surface-variant">7 days ago</td>
<td class="p-sm pr-lg text-right">
<div class="flex justify-end gap-xs">
<button class="px-3 py-1 bg-secondary-fixed text-on-secondary-fixed text-xs font-medium rounded hover:bg-secondary-fixed-dim transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">edit_document</span> AI Draft
                                        </button>
<button class="px-3 py-1 border border-outline-variant text-on-surface-variant text-xs font-medium rounded hover:bg-surface-container-low transition-colors flex items-center gap-1">
<span class="material-symbols-outlined text-[14px]">check</span> Resolve
                                        </button>
</div>
</td>
</tr>
</tbody>
</table>
</div>
</div>
</div>
<!-- Right Column: Recent Activity Log -->
<div class="col-span-12 xl:col-span-3">
<div class="bg-surface-container-lowest rounded-xl p-md shadow-soft border border-outline-variant/30 h-full flex flex-col">
<div class="flex justify-between items-center mb-md pb-sm border-b border-outline-variant/30">
<h3 class="font-h3 text-h3 text-on-background">Activity Log</h3>
<button class="text-primary hover:text-primary-fixed-dim transition-colors text-sm">View All</button>
</div>
<div class="flex flex-col gap-md overflow-y-auto pr-1">
<!-- Log Item 1 -->
<div class="flex gap-sm">
<div class="mt-1">
<div class="w-2 h-2 rounded-full bg-secondary-container"></div>
<div class="w-px h-full bg-outline-variant/50 ml-[3px] mt-1"></div>
</div>
<div class="pb-md">
<p class="font-body-md text-body-md text-on-background"><span class="font-medium">AI Drafted Email</span> to Jane Doe</p>
<p class="font-label-sm text-label-sm text-on-surface-variant mt-1">Regarding missed assignments.</p>
<span class="font-label-sm text-label-sm text-outline mt-2 block">10 mins ago</span>
</div>
</div>
<!-- Log Item 2 -->
<div class="flex gap-sm">
<div class="mt-1">
<div class="w-2 h-2 rounded-full bg-primary"></div>
<div class="w-px h-full bg-outline-variant/50 ml-[3px] mt-1"></div>
</div>
<div class="pb-md">
<p class="font-body-md text-body-md text-on-background"><span class="font-medium">Resolved Alert</span> for Michael J.</p>
<p class="font-label-sm text-label-sm text-on-surface-variant mt-1">Student submitted late work.</p>
<span class="font-label-sm text-label-sm text-outline mt-2 block">2 hours ago</span>
</div>
</div>
<!-- Log Item 3 -->
<div class="flex gap-sm">
<div class="mt-1">
<div class="w-2 h-2 rounded-full bg-error"></div>
<div class="w-px h-full bg-outline-variant/50 ml-[3px] mt-1"></div>
</div>
<div class="pb-md">
<p class="font-body-md text-body-md text-on-background"><span class="font-medium">Critical Alert</span> generated</p>
<p class="font-label-sm text-label-sm text-on-surface-variant mt-1">System flagged Jane Doe.</p>
<span class="font-label-sm text-label-sm text-outline mt-2 block">Yesterday, 4:30 PM</span>
</div>
</div>
<!-- Log Item 4 -->
<div class="flex gap-sm">
<div class="mt-1">
<div class="w-2 h-2 rounded-full bg-outline"></div>
</div>
<div>
<p class="font-body-md text-body-md text-on-background"><span class="font-medium">Weekly Report</span> exported</p>
<span class="font-label-sm text-label-sm text-outline mt-2 block">Oct 24, 9:00 AM</span>
</div>
</div>
</div>
</div>
</div>
</main>
</body></html>

<!-- Recap AI Hub (Unified) -->
<!DOCTYPE html>

<html class="light" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>AI Announcement Hub</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    "colors": {
                        "outline": "#757684",
                        "secondary-fixed": "#e1e0ff",
                        "on-secondary-fixed-variant": "#2f2ebe",
                        "inverse-surface": "#2d3133",
                        "on-primary-fixed-variant": "#293ca0",
                        "on-primary": "#ffffff",
                        "inverse-primary": "#bac3ff",
                        "surface": "#f7f9fb",
                        "primary-container": "#3f51b5",
                        "on-secondary-fixed": "#07006c",
                        "secondary-container": "#6063ee",
                        "outline-variant": "#c5c5d4",
                        "on-secondary-container": "#fffbff",
                        "secondary": "#4648d4",
                        "background": "#f7f9fb",
                        "primary": "#24389c",
                        "surface-container-lowest": "#ffffff",
                        "surface-tint": "#4355b9",
                        "tertiary-fixed-dim": "#ffb784",
                        "tertiary-container": "#8f4700",
                        "surface-container-low": "#f2f4f6",
                        "on-primary-fixed": "#00105c",
                        "surface-variant": "#e0e3e5",
                        "on-primary-container": "#cacfff",
                        "on-tertiary-fixed-variant": "#713700",
                        "tertiary": "#6c3400",
                        "inverse-on-surface": "#eff1f3",
                        "surface-container-highest": "#e0e3e5",
                        "surface-dim": "#d8dadc",
                        "on-tertiary-container": "#ffc7a2",
                        "error": "#ba1a1a",
                        "on-tertiary-fixed": "#301400",
                        "on-background": "#191c1e",
                        "on-surface-variant": "#454652",
                        "secondary-fixed-dim": "#c0c1ff",
                        "error-container": "#ffdad6",
                        "surface-container-high": "#e6e8ea",
                        "surface-container": "#eceef0",
                        "on-secondary": "#ffffff",
                        "primary-fixed": "#dee0ff",
                        "on-error": "#ffffff",
                        "primary-fixed-dim": "#bac3ff",
                        "on-tertiary": "#ffffff",
                        "on-surface": "#191c1e",
                        "tertiary-fixed": "#ffdcc6",
                        "surface-bright": "#f7f9fb",
                        "on-error-container": "#93000a"
                    },
                    "borderRadius": {
                        "DEFAULT": "0.25rem",
                        "lg": "0.5rem",
                        "xl": "0.75rem",
                        "full": "9999px"
                    },
                    "spacing": {
                        "sm": "12px",
                        "xl": "32px",
                        "sidebar_width": "260px",
                        "md": "16px",
                        "base": "4px",
                        "container_gutter": "24px",
                        "lg": "24px",
                        "xs": "8px"
                    },
                    "fontFamily": {
                        "h3": ["Inter"],
                        "label-sm": ["Inter"],
                        "body-lg": ["Inter"],
                        "body-md": ["Inter"],
                        "h2": ["Inter"],
                        "h1": ["Inter"]
                    },
                    "fontSize": {
                        "h3": ["16px", { "lineHeight": "24px", "fontWeight": "600" }],
                        "label-sm": ["12px", { "lineHeight": "16px", "fontWeight": "500" }],
                        "body-lg": ["16px", { "lineHeight": "24px", "fontWeight": "400" }],
                        "body-md": ["14px", { "lineHeight": "20px", "fontWeight": "400" }],
                        "h2": ["20px", { "lineHeight": "28px", "letterSpacing": "-0.01em", "fontWeight": "600" }],
                        "h1": ["24px", { "lineHeight": "32px", "letterSpacing": "-0.02em", "fontWeight": "600" }]
                    }
                }
            }
        }
    </script>
<style>
        body { font-family: 'Inter', sans-serif; }
    </style>
</head>
<body class="bg-background text-on-surface min-h-screen">
<!-- TopAppBar -->
<header class="fixed top-0 right-0 z-40 flex justify-between items-center h-[72px] px-lg w-[calc(100%-260px)] ml-[260px] bg-surface/80 dark:bg-surface-dim/80 backdrop-blur-md shadow-sm border-b border-outline-variant/30 dark:border-outline/30 text-primary dark:text-primary-fixed-dim font-h1 text-h1 transition-transform active:scale-95 hidden md:flex">
<div>Announcement Hub</div>
<div class="flex items-center gap-md"><button class="p-xs text-on-surface-variant hover:bg-surface-container-low dark:hover:bg-surface-container-high rounded-full transition-colors">
<span class="material-symbols-outlined text-[24px]">help_outline</span>
</button>
<button class="p-xs text-on-surface-variant hover:bg-surface-container-low dark:hover:bg-surface-container-high rounded-full transition-colors">
<span class="material-symbols-outlined text-[24px]">refresh</span>
</button>
<div class="w-10 h-10 rounded-full bg-surface-container-high overflow-hidden border border-outline-variant/30">
<img alt="TA Profile" class="w-full h-full object-cover" src="https://lh3.googleusercontent.com/aida-public/AB6AXuCJqWNb06VhiHlCtE_c4VFGl614S6IjH537ms6Vxy3priOZCS3KMvmXeoGi5ZiMGxEXiNt9h_QWpvD16iC_n2fcz_r7hbuh90lfGwLDhdx4co_yMciHPmroEeRRxKdz81kdbB9s7YJPu4oz-nI6-2n2cgA2LZ8cJcDGKdXY6yDSMhnhpK5u3zPxCdtbz_VZ1lkD6oWbPZVKKf9IrmuVoT2GNec1LGlzSfOh2kw8_zosaoP78TJs3WT1_t77OndQ8cjTGCpF07iHRyk"/>
</div></div>
</header>
<!-- SideNavBar -->
<nav class="fixed left-0 top-0 h-full w-sidebar_width bg-surface-container-lowest dark:bg-surface-container-low text-primary dark:text-primary-fixed-dim font-body-md text-body-md border-r border-outline-variant dark:border-outline shadow-sm dark:shadow-none transition-all duration-200 ease-in-out flex flex-col p-container_gutter z-50 hidden md:flex">
<div class="flex items-center gap-sm mb-xl font-h2 text-h2 text-primary dark:text-primary-fixed">
<div class="w-8 h-8 rounded bg-primary-container text-on-primary-container flex items-center justify-center">
<span class="material-symbols-outlined" style="font-variation-settings: 'FILL' 1;">monitor</span>
</div>
<div>
                EduMonitor
                <div class="font-label-sm text-label-sm text-on-surface-variant font-normal">TA Dashboard</div>
</div>
</div>
<div class="flex flex-col gap-xs flex-grow">
<a class="flex items-center gap-sm px-sm py-xs rounded-lg text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high dark:hover:bg-surface-container-highest transition-colors" href="#">
<span class="material-symbols-outlined text-[20px]">monitoring</span>
                Monitoring
            </a>
<a class="flex items-center gap-sm px-sm py-xs rounded-lg text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high dark:hover:bg-surface-container-highest transition-colors" href="#">
<span class="material-symbols-outlined text-[20px]">psychology</span>
                Recap AI
            </a>
<a class="flex items-center gap-sm px-sm py-xs rounded-lg bg-secondary-container text-on-secondary-container font-h3 transition-colors" href="#">
<span class="material-symbols-outlined text-[20px]" style="font-variation-settings: 'FILL' 1;">campaign</span>
                Announcements
            </a>
</div>
<div class="flex flex-col gap-xs mt-auto pt-md border-t border-outline-variant/30">
<a class="flex items-center gap-sm px-sm py-xs rounded-lg text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high dark:hover:bg-surface-container-highest transition-colors" href="#">
<span class="material-symbols-outlined text-[20px]">settings</span>
                Settings
            </a>
<a class="flex items-center gap-sm px-sm py-xs rounded-lg text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high dark:hover:bg-surface-container-highest transition-colors" href="#">
<span class="material-symbols-outlined text-[20px]">logout</span>
                Log Out
            </a>
</div>
</nav>
<!-- Main Content Canvas -->
<main class="md:ml-[260px] md:pt-[72px] min-h-screen p-container_gutter">
<div class="max-w-[1400px] mx-auto">
<div class="mb-lg flex justify-between items-end">
<div>
<h1 class="font-h1 text-h1 text-on-surface mb-xs">AI Announcement Hub</h1>
<p class="font-body-lg text-body-lg text-on-surface-variant">Draft, target, and schedule communications across all cohorts.</p>
</div>
<div class="flex gap-sm">
<button class="px-md py-xs rounded-lg border border-primary text-primary font-h3 text-h3 hover:bg-surface-container-low transition-colors">
                        View History
                    </button>
<button class="px-md py-xs rounded-lg bg-primary text-on-primary font-h3 text-h3 flex items-center gap-xs hover:bg-surface-tint transition-colors shadow-sm">
<span class="material-symbols-outlined text-[20px]">send</span>
                        Publish Now
                    </button>
</div>
</div>
<!-- Bento Grid Layout -->
<div class="grid grid-cols-1 xl:grid-cols-12 gap-container_gutter">
<!-- Left Column (Composer & Grid) -->
<div class="xl:col-span-8 flex flex-col gap-container_gutter">
<!-- Write with AI Composer -->
<div class="bg-surface-container-lowest rounded-xl shadow-[0_4px_15px_rgba(0,16,92,0.04)] border border-outline-variant/30 p-lg relative overflow-hidden">
<!-- AI Gradient Decorator -->
<div class="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-secondary-container via-primary to-inverse-primary opacity-50"></div>
<div class="flex items-center justify-between mb-md">
<div class="flex items-center gap-sm text-primary">
<span class="material-symbols-outlined text-[24px]">auto_awesome</span>
<h2 class="font-h2 text-h2">Write with AI</h2>
</div>
<div class="flex gap-xs">
<button class="p-xs text-on-surface-variant hover:bg-surface-container-low rounded-lg transition-colors border border-outline-variant/50">
<span class="material-symbols-outlined text-[20px]">format_clear</span>
</button>
<button class="p-xs text-on-surface-variant hover:bg-surface-container-low rounded-lg transition-colors border border-outline-variant/50">
<span class="material-symbols-outlined text-[20px]">history</span>
</button>
</div>
</div>
<!-- Composer Inputs -->
<div class="space-y-md">
<div class="grid grid-cols-2 gap-md">
<div>
<label class="block font-label-sm text-label-sm text-on-surface-variant mb-base">Purpose</label>
<select class="w-full bg-surface-container-low border border-outline-variant rounded-lg px-sm py-sm font-body-md text-body-md focus:ring-2 focus:ring-primary focus:border-transparent appearance-none">
<option>Upcoming Deadline Reminder</option>
<option>Exam Prep Guidelines</option>
<option>General Course Update</option>
<option>Office Hours Change</option>
</select>
</div>
<div>
<label class="block font-label-sm text-label-sm text-on-surface-variant mb-base">Tone</label>
<div class="flex bg-surface-container-low rounded-lg p-base gap-base">
<button class="flex-1 py-[6px] rounded bg-surface-container-lowest shadow-sm text-primary font-body-md text-body-md text-center">Urgent</button>
<button class="flex-1 py-[6px] rounded text-on-surface-variant font-body-md text-body-md text-center hover:bg-surface-container-lowest/50 transition-colors">Encouraging</button>
<button class="flex-1 py-[6px] rounded text-on-surface-variant font-body-md text-body-md text-center hover:bg-surface-container-lowest/50 transition-colors">Formal</button>
</div>
</div>
</div>
<div>
<label class="block font-label-sm text-label-sm text-on-surface-variant mb-base">Key Points (Optional)</label>
<textarea class="w-full h-[100px] bg-surface-container-lowest border border-outline-variant rounded-lg p-sm font-body-md text-body-md focus:ring-2 focus:ring-primary focus:border-transparent resize-none" placeholder="e.g., Mention the mid-term on Friday, remind about the study guide in Module 4..."></textarea>
</div>
<div class="flex justify-between items-center pt-sm border-t border-outline-variant/30">
<div class="flex items-center gap-xs text-on-surface-variant font-label-sm text-label-sm">
<span class="material-symbols-outlined text-[16px]">info</span>
                                    AI draft will replace current content
                                </div>
<button class="px-md py-xs rounded-lg bg-secondary-container text-on-secondary-container font-h3 text-h3 flex items-center gap-xs hover:bg-secondary transition-colors">
<span class="material-symbols-outlined text-[20px]">magic_button</span>
                                    Generate Draft
                                </button>
</div>
</div>
</div>
<!-- Pending & Scheduled Grid -->
<div class="bg-surface-container-lowest rounded-xl shadow-[0_4px_15px_rgba(0,16,92,0.04)] border border-outline-variant/30 p-lg">
<div class="flex justify-between items-center mb-md">
<h2 class="font-h2 text-h2 text-on-surface">Pending &amp; Scheduled</h2>
<button class="text-primary font-label-sm text-label-sm hover:underline">View All</button>
</div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-md">
<!-- Card 1 -->
<div class="border border-outline-variant/50 rounded-lg p-md hover:bg-surface-container-low/50 transition-colors cursor-pointer group">
<div class="flex justify-between items-start mb-sm">
<span class="px-xs py-base bg-tertiary-container/10 text-tertiary font-label-sm text-label-sm rounded inline-flex items-center gap-base">
<span class="material-symbols-outlined text-[14px]">schedule</span>
                                        Scheduled: Tomorrow, 9AM
                                    </span>
<button class="text-on-surface-variant opacity-0 group-hover:opacity-100 transition-opacity">
<span class="material-symbols-outlined text-[20px]">more_vert</span>
</button>
</div>
<h3 class="font-h3 text-h3 text-on-surface mb-xs">Mid-Term Logistics Reminder</h3>
<p class="font-body-md text-body-md text-on-surface-variant line-clamp-2">Please ensure you have downloaded the secure browser before arriving at the testing center. Arrive 15 minutes early.</p>
<div class="mt-md flex items-center gap-sm text-outline font-label-sm text-label-sm">
<span class="material-symbols-outlined text-[16px]">group</span>
                                    All CS101 Students
                                </div>
</div>
<!-- Card 2 -->
<div class="border border-outline-variant/50 rounded-lg p-md hover:bg-surface-container-low/50 transition-colors cursor-pointer group">
<div class="flex justify-between items-start mb-sm">
<span class="px-xs py-base bg-secondary-container/10 text-secondary font-label-sm text-label-sm rounded inline-flex items-center gap-base">
<span class="material-symbols-outlined text-[14px]">draft</span>
                                        Draft
                                    </span>
<button class="text-on-surface-variant opacity-0 group-hover:opacity-100 transition-opacity">
<span class="material-symbols-outlined text-[20px]">more_vert</span>
</button>
</div>
<h3 class="font-h3 text-h3 text-on-surface mb-xs">Extra Office Hours This Week</h3>
<p class="font-body-md text-body-md text-on-surface-variant line-clamp-2">I'll be hosting an extra session on Thursday evening to go over the practice problem set. Come with questions!</p>
<div class="mt-md flex items-center gap-sm text-outline font-label-sm text-label-sm">
<span class="material-symbols-outlined text-[16px]">group</span>
                                    At-Risk Cohort (CS101)
                                </div>
</div>
</div>
</div>
</div>
<!-- Right Column (Audience & Preview) -->
<div class="xl:col-span-4 flex flex-col gap-container_gutter">
<!-- Audience Targeting -->
<div class="bg-surface-container-lowest rounded-xl shadow-[0_4px_15px_rgba(0,16,92,0.04)] border border-outline-variant/30 p-lg">
<div class="flex items-center gap-sm mb-md text-on-surface">
<span class="material-symbols-outlined text-[24px]">target</span>
<h2 class="font-h2 text-h2">Audience Targeting</h2>
</div>
<div class="space-y-sm">
<div>
<label class="block font-label-sm text-label-sm text-on-surface-variant mb-base">Course</label>
<select class="w-full bg-surface-container-lowest border border-outline-variant rounded-lg px-sm py-[10px] font-body-md text-body-md focus:ring-2 focus:ring-primary focus:border-transparent">
<option>CS101: Intro to Computer Science</option>
<option>CS202: Data Structures</option>
</select>
</div>
<div>
<label class="block font-label-sm text-label-sm text-on-surface-variant mb-base">Specific Groups</label>
<div class="space-y-xs border border-outline-variant/50 rounded-lg p-sm bg-surface-container-low/30">
<label class="flex items-center gap-sm cursor-pointer">
<input checked="" class="rounded text-primary focus:ring-primary w-4 h-4 border-outline-variant" type="checkbox"/>
<span class="font-body-md text-body-md text-on-surface">All Enrolled Students (342)</span>
</label>
<label class="flex items-center gap-sm cursor-pointer">
<input class="rounded text-primary focus:ring-primary w-4 h-4 border-outline-variant" type="checkbox"/>
<span class="font-body-md text-body-md text-on-surface">At-Risk Students (18)</span>
</label>
<label class="flex items-center gap-sm cursor-pointer">
<input class="rounded text-primary focus:ring-primary w-4 h-4 border-outline-variant" type="checkbox"/>
<span class="font-body-md text-body-md text-on-surface">Missed Last Assignment (45)</span>
</label>
</div>
</div>
</div>
</div>
<!-- Live Preview -->
<div class="bg-surface-container-lowest rounded-xl shadow-[0_4px_15px_rgba(0,16,92,0.04)] border border-outline-variant/30 flex flex-col flex-grow min-h-[400px]">
<div class="p-md border-b border-outline-variant/30 flex justify-between items-center bg-surface-container-low/50 rounded-t-xl">
<div class="flex items-center gap-sm text-on-surface">
<span class="material-symbols-outlined text-[20px]">preview</span>
<h2 class="font-h3 text-h3">Live Preview</h2>
</div>
<div class="flex gap-xs">
<button class="text-primary font-label-sm text-label-sm hover:underline">Web</button>
<span class="text-outline-variant">|</span>
<button class="text-on-surface-variant font-label-sm text-label-sm hover:text-primary transition-colors">Email</button>
</div>
</div>
<div class="p-lg flex-grow bg-[#F8FAFC]">
<!-- Mock Announcement Card -->
<div class="bg-white rounded-lg shadow-sm border border-outline-variant/20 p-md">
<div class="flex items-center gap-sm mb-md">
<div class="w-10 h-10 rounded-full bg-primary-container text-on-primary-container flex items-center justify-center font-h3 text-h3">
                                        TA
                                    </div>
<div>
<div class="font-h3 text-h3 text-on-surface">Teaching Assistant Team</div>
<div class="font-label-sm text-label-sm text-on-surface-variant">Just now • CS101</div>
</div>
</div>
<div class="prose prose-sm max-w-none text-on-surface font-body-md">
<h4 class="font-h2 text-h2 mb-sm text-error flex items-center gap-xs">
                                        🚨 Urgent: Mid-Term Logistics
                                    </h4>
<p class="mb-sm">Hello class,</p>
<p class="mb-sm">This is a reminder that the mid-term is <strong>this Friday at 9:00 AM</strong> in Room 404.</p>
<ul class="list-disc pl-md mb-sm space-y-xs">
<li>Bring your student ID.</li>
<li>Download the secure browser beforehand.</li>
<li>Calculators are <em>not</em> permitted.</li>
</ul>
<p>Good luck studying! 📚 Let us know if you have questions.</p>
</div>
<div class="mt-md pt-sm border-t border-outline-variant/20 flex gap-sm">
<button class="flex items-center gap-xs text-on-surface-variant hover:text-primary transition-colors font-label-sm text-label-sm">
<span class="material-symbols-outlined text-[16px]">thumb_up</span>
                                        Like
                                    </button>
<button class="flex items-center gap-xs text-on-surface-variant hover:text-primary transition-colors font-label-sm text-label-sm">
<span class="material-symbols-outlined text-[16px]">comment</span>
                                        Comment
                                    </button>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
</main>
</body></html>