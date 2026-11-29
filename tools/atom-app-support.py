"""First-party volunteer ideas, not job openings or App Store availability claims.

Platform scope follows the public Project ATOM app directory. iPhone/iPad work is
on the companion track where a public beta or app is listed; none for Voxley/Textley.
"""
EXTRA_PLATFORMS = {"pulsecanvas": ("visionOS",)}

APPS = [
    ("OpenTalon", "opentalon", "iOS and iPadOS companion", "Improve SwiftUI board navigation and accessibility, or review device-sync states.", "Test moving tasks, finding done items and stale/offline sync in a disposable board.", "Write a start-to-finish guide for a board, a handoff and a finished task."),
    ("Inkspring", "inkspring", "iOS and iPadOS companion", "Improve the Swift editor, accessibility and draft-sync interface.", "Check draft save/reopen, time zones and preview layouts without posting to real accounts.", "Explain draft reviews, calendars and common sign-in questions."),
    ("Jotley", "jotley", "iOS and iPadOS", "Improve Swift capture controls, accessible transcripts and note navigation.", "Test mic permissions, transcript import and very long notes using sample audio.", "Write recording-permission and export guides for new users."),
    ("Glimmer", "glimmer", "iOS and iPadOS companion", "Improve Swift feed controls, captions and accessible playback.", "Test feed sorting, captions, report controls and media playback with test content.", "Welcome members and explain community, reporting and accessibility tools."),
    ("PulseCanvas Studio", "pulsecanvas", "iOS and iPadOS", "Improve Swift editing controls, audio-reactive previews and export progress.", "Test export aspect ratios, interrupted exports and sample-audio synchronization.", "Write walkthroughs for making and exporting a first visual."),
    ("Voxley", "voxley", None, "Improve Swift dictation controls, shortcuts and accessible feedback on Mac.", "Test shortcut conflicts, microphone permissions and text insertion in test documents.", "Write guides for microphone permissions and getting unstuck when dictation does not start."),
    ("Graphley", "graphley", "iOS and iPadOS companion", "Improve Swift charts, voice-readable data and paired-device snapshot views.", "Use sample metrics to test date ranges, missing data and dashboard refresh states.", "Write help for dashboards, data ranges and interpreting metrics."),
    ("Bucksley", "bucksley", "iOS and iPadOS companion", "Improve Swift dashboard accessibility, category views and import feedback.", "Use fictional financial data to test imports, categories and sync; never share bank details.", "Write plain-language guides to spending views, local privacy controls and importing sample data."),
    ("Jobley", "jobley", None, "Improve the volunteer website’s navigation and accessibility and check its Glimmer community links.", "Check the roster, family filters and Glimmer handoff in safe test sessions.", "Help people find a volunteer path and explain how to self-organize in Glimmer."),
    ("Textley", "textley", None, "Improve Swift editor navigation, tabs and accessible keyboard workflows on Mac.", "Test large sample files, Markdown, reopening tabs and folder access.", "Write keyboard, folder and getting-started guides for the Mac editor."),
]
