# YaleSites Block Reference

All blocks available in the YaleSites Layout Builder, with their **verified Drupal field labels** sourced directly from the platform's Drupal config YAML files (`field.field.block_content.*.yml`, `web/profiles/custom/yalesites_profile/config/sync/`). These are the exact labels editors see in the "Configure block" form in the Layout Builder.

**All blocks verified:** All field labels and select options in this reference are sourced directly from Drupal config YAML files (`config/sync/`) and `ys_themes.component_overrides.yml`.

**Color picker ("Theme" field):** Most blocks include a "Theme" field — a color swatch picker displaying named colors with hex codes (e.g., "Blue Yale #00366b", "Gray 100 #f7f7f7"). The available colors depend on the site's Global Theme setting. The Theme field includes options labeled One through Five internally, which map to actual named colors. Some blocks also include a "Default - No Color" option. Always refer to colors by their displayed name (e.g., "Blue Yale"), never as "theme one."

**Padding Options field:** Most blocks include a "Padding Options" field with these choices:
- Padding on both top and bottom *(default)*
- No top padding
- No bottom padding
- No padding (removes both top and bottom padding)

---

## Block Actions in the Layout Builder

Available from a placed block's contextual menu, separate from the block's own fields.

| Action | What it does |
|---|---|
| **Clone** | Added in v2.26. Duplicates a block in place, including nested paragraph sub-items. The copy lands directly after the original with all settings intact. |
| **Make non-reusable** | Added in v2.26. Converts a reusable block into a standalone block *for that placement only*. The original reusable block, and every other page using it, is untouched. Editing the detached copy no longer affects anywhere else. |

The Clone action here is not the same as **Clone this Draft** in the moderation sidebar, which copies a whole node.

---

## Banner Area Blocks

Only one banner block can be placed at a time in the Banner region.

---

### ✅ Grand Hero

The largest, most prominent banner. Full-width with a background image or video and optional overlay content.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title (editors only) |
| **Heading** | Required. 50-character recommended length. |
| **Heading Level** | Select: "H1: Use as the page's main heading (when the page title is hidden)" / "H2: Section heading (default)". Option wording updated in v3.0. |
| **Replace heading with image** | Checkbox — swap the text heading for an image |
| **Text** | Rich text body. 90-character recommended length. |
| **Theme** | Color swatch picker (named colors with hex codes) |
| **Overlay Position** | Select: Full / Floating Box / Floating Box Narrow |
| **Media Size** | Select: Tall / Short / Mini |
| **Media** | Image or background video upload |
| **Video Playback** | Select: Loop continuously *(default)* / Play once and stop. Added in v3.0. Sits directly under Media. Applies only when the media is a background video; Play once and stop holds the video on its last frame, and visitors can press play to watch it again. |
| **Banner Overlay PNG** | Optional PNG image overlay (appears over the background) |
| **Link** | Primary CTA — URL + link text |
| **Link Two** | Secondary CTA — URL + link text |
| **Banner Width** | Select: Contained *(default)* / Full Width. Added in v2.26. Full Width only differs from Contained above 2400px (a maximized 2560px or 4K window); on typical screens they look identical. The Layout Builder preview always shows a difference because of the editing frame, so don't judge it there. |
| **Padding Options** | See above |

---

### ✅ Action Banner

A prominent banner designed for calls to action. Supports two CTAs and a configurable content layout. Drupal machine name: `cta_banner`.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Image** | Required background image |
| **Action Banner Heading** | Required. Max 50 characters. |
| **Action Banner Content** | Rich text body. Max 90 characters. |
| **Call-to-action** | Primary CTA — URL + link text |
| **Call-to-action Two** | Secondary CTA — URL + link text |
| **Theme** | Color swatch picker — One through Five |
| **Layout** | Select: Bottom / Left / Right — position of text/CTA over the image |
| **Heading Level** | Select: "H1: Use as the page's main heading (when the page title is hidden)" / "H2: Section heading (default)". Option wording updated in v3.0. |
| **Overlay Background Image** | Optional additional overlay image. Capitalized in v3.0 (was "Overlay background image"). |
| **Banner Width** | Select: Contained *(default)* / Full Width. Added in v2.26. Full Width only differs from Contained above 2400px (a maximized 2560px or 4K window); on typical screens they look identical. The Layout Builder preview always shows a difference because of the editing frame, so don't judge it there. |
| **Button Style** | Select: Both Filled / Both Outline / Filled, Outline *(default)* / Outline, Filled. Added in v3.0. The first word sets the first button, the second word sets the second; with one link only the first style applies. Same options as the Button Link block. Last field in the form. |
| **Padding Options** | See above |

---

### ✅ Image Banner

A simpler banner — primarily image-driven with minimal content controls.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Media** | Image or background video. Renamed in v3.0 (was "Image"). |
| **Video Playback** | Select: Loop continuously *(default)* / Play once and stop. Added in v3.0. Applies only when the media is a background video. |
| **Image Caption** | Rich text caption |
| **Media Size** | Select: Tall / Short |
| **Banner Width** | Select: Contained *(default)* / Full Width. Added in v2.26. Full Width only differs from Contained above 2400px (a maximized 2560px or 4K window); on typical screens they look identical. The Layout Builder preview always shows a difference because of the editing frame, so don't judge it there. |
| **Padding Options** | See above |

---

### ✅ Video Banner

A full-width banner driven by an embedded or background video.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Video** | Video media entity |
| **Video Width** | Select: Contained / Full Width |
| **Padding Options** | See above |

---

## Main Content Area Blocks — Text & Content

---

### ✅ Text

A basic rich-text content block. The Drupal field for the body text is labeled **"Content"** in this block (not "Text" — this differs from other blocks like Grand Hero).

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Content** | Rich text body field |
| **Text Style Variation** | Select: Default / Emphasized |
| **Padding Options** | See above |

**Math notation (v2.26):** Editors can write LaTeX-style math directly in the Content field, for example `\(E=mc^2\)`, and it renders as properly typeset, accessible notation. The supporting library loads only on pages that actually contain math, so it costs nothing elsewhere.

---

### ✅ Accordion

Collapsible content sections. Each accordion item has its own heading and body. Ideal for FAQs.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Accordion Component Title** | Heading displayed above the accordion group |
| **Accordion Item(s)** | Paragraph sub-items — each has its own heading and content |
| **Theme** | Color swatch picker — includes "Default - No Color" option |
| **Padding Options** | See above |

---

### ✅ In-Line Message

An informational or marketing callout that appears inline within the content flow. The block type label is **In-Line Message**, with hyphen.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Heading** | Block heading |
| **Content** | Rich text body |
| **Link** | CTA link — URL + link text |
| **Icon** | Select. Added in v2.26 — previously the icon was fixed. Draws from the same icon set as Facts and Figures. Defaults to the info circle; choose "- None -" for a text-only message. Icons are decorative, so they should reinforce the text rather than carry meaning on their own. |
| **Theme** | Color swatch picker |
| **Padding Options** | See above |

---

### ✅ Quote Callout

A styled pull-quote block with optional image and multiple style variants.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Quote** | Rich text — the quote content |
| **Attribution** | Rich text — quote author/source |
| **Image** | Optional portrait image (entity reference) |
| **Theme** | Color swatch picker |
| **Style** | Select: Bar / Quote |
| **Alignment** | Select: Left / Right |
| **Padding Options** | See above |

---

### ✅ Tabs

A tabbed interface where each tab contains independently authored content.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Tabs** | Paragraph sub-items — each tab has its own heading and content |
| **Padding Options** | See above |

*Note: No "Theme" field on Tabs.*

---

### ✅ Callout

A visually distinct callout block — good for highlighting a key message or CTA. Uses paragraph sub-items for the callout content. Drupal machine name: `callout`.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Callout Item(s)** | Paragraph sub-items — each item contains the callout content |
| **Theme** | Color swatch picker — One through Five |
| **Alignment** | Select: Left / Center |
| **Overlay Background Image** | Optional background overlay image. Capitalized in v3.0 (was "Overlay background image"). |
| **Link Style** | Select: Button *(default)* / Text link. Added in v3.0. Sets how the link in every callout item looks. |
| **Padding Options** | See above |

---

### ✅ Text with Wrapped Image

Inline image alongside running text. Drupal machine name: `wrapped_image`.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Content** | Rich text — the main body text that wraps around the image |
| **Image** | Required image entity |
| **Caption** | Optional image caption. Max 150 characters. |
| **Image Position** | Select: Image Left / Image Right. Renamed in v3.0 (was "Position"). |
| **Image Style** | Select: Inline (image within column) / Offset (image shifts outside column). Renamed in v3.0 (was "Style"). |
| **Image Size** | Select: Large *(default)* / Small. Added in v3.0. Large is the size Wrapped Image always used; Small suits headshots, book covers, and other narrow photos. On phones both sizes fill the screen width. |
| **Padding Options** | See above |

---

### ✅ Text with Wrapped Callout

A styled callout box that floats alongside body text. Drupal machine name: `wrapped_text_callout`.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Callout Content** | Rich text — the content inside the floating callout box |
| **Wrapped Content** | Rich text — the main body text that wraps around the callout |
| **Callout Position** | Select: Left / Right |
| **Theme** | Color swatch picker — One through Five |
| **Padding Options** | See above |

---

### ✅ Divider

A horizontal line that separates content. Drupal machine name: `divider`.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Divider Position** | Select: Left *(default)* / Center |
| **Divider Width** | Select: 100% *(default)* / 75% / 50% / 25%. Options shown with a percent sign as of v3.0 (previously 100 / 75 / 50 / 25). |
| **Divider Thickness** | Select: 1px *(default)* / 2px / 4px / 8px. Added in v3.0. 1px is the thin line every divider had before. |
| **Padding Options** | See above |

---

### ✅ Office Hours

Added in v3.0. Shows weekly opening hours as a table with today marked, a live "Open now" / "Closed now" status line, and holiday or one-off exceptions. Drupal machine name: `office_hours`. In the picker under **Text & Content**. Placeable in every content region, including narrow columns, but not the Banner region.

| Drupal Field Label | Notes |
|---|---|
| **Hours** | One row per day, Sunday to Saturday. Each day takes a From / To time (30-minute steps), up to two time slots, an **All day** or **Closed** checkbox, and an optional **Comment**. A day left blank is not shown. Row actions include Add time slot, Copy previous day, and Clear. **Add exception** sets different hours (or a closure) for a single date, with an optional comment. |
| **Administrative label** | Internal block title. Visitors never see it. |
| **Theme** | Color swatch picker: Default - No Color *(default)* plus the site's six theme colors |

Notes:
- No Padding Options field, and no heading field: the block renders no heading on the page. Put a Text block with the heading directly above it.
- Exceptions inside the next seven days replace that day's usual row and show an "Exception" tag. Below the table, "Upcoming changes" lists the next three later exceptions. Exceptions up to 180 days ahead show; past ones drop off on their own.
- The status line uses the site's time zone (Eastern) and needs JavaScript; the table still shows without it.
- A block with no days filled in shows nothing on the public page.
- To show the same hours on several pages, make it a reusable block.

---

## Main Content Area Blocks — Spotlights

Spotlight blocks feature a single piece of content prominently — often a person, story, or featured item — with an image and text side by side.

**Reference Card vs. Spotlight:** For featuring an existing node (a Person profile, a Post, an Event), a **Reference Card** is usually better — it pulls the node's title, image, and metadata automatically. Use Spotlights when you want full editorial control over custom copy and layout for a bespoke feature.

---

### ✅ Content Spotlight Portrait

Image and text side by side with a portrait (square or tall) image. Drupal machine name: `content_spotlight_portrait`, display label: "Spotlight - Portrait".

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Overline** | Optional. Added in v3.0. A few words shown in capital letters above the heading. Plain text, no character counter. |
| **Heading** | Optional. Max 50 characters. |
| **Heading Level** | Select: "H1: Use as the page's main heading (when the page title is hidden)" / "H2: Section heading (default)". Option wording updated in v3.0. |
| **Image** | Required image entity |
| **Caption** | Optional image caption. Max 90 characters. |
| **Subheading** | Optional. Max 50 characters. |
| **Content** | Required rich text body. Max 650 characters. |
| **Link** | Primary CTA — URL + link text |
| **Secondary Link** | Secondary CTA — URL + link text |
| **Theme** | Color swatch picker — Default - No Color / One through Five |
| **Image Position** | Select: Image Left / Image Right |
| **Image Style** | Select: Inline / Offset |
| **Vertical Alignment** | Select: Top / Middle / Bottom |
| **Padding Options** | See above |

---

### ✅ Content Spotlight Landscape

Like Portrait but with a wide landscape image. Drupal machine name: `content_spotlight`, display label: "Spotlight - Landscape".

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Overline** | Optional. Added in v3.0. A few words shown in capital letters above the heading. Plain text, no character counter. First field after Administrative label. |
| **Heading** | Optional. Max 80 characters. |
| **Heading Level** | Select: "H1: Use as the page's main heading (when the page title is hidden)" / "H2: Section heading (default)". Option wording updated in v3.0. |
| **Subheading** | Optional. Max 50 characters. |
| **Content** | Required rich text body. Max 600 characters. |
| **Caption** | Optional image caption. Max 90 characters. |
| **Image** | Required image entity |
| **Call-to-action** | Primary CTA — URL + link text |
| **Call-to-action Two** | Secondary CTA — URL + link text |
| **Theme** | Color swatch picker — Default - No Color / One through Five |
| **Image Position** | Select: Image Left / Image Right |
| **Image Size** | Select: Large / Medium |
| **Image Style** | Select: Inline / Offset |
| **Focus** | Select: Equal Focus / Image Focus |
| **Vertical Alignment** | Select: Top / Middle / Bottom |
| **Padding Options** | See above |

**Difference from Portrait:** Landscape has Image Size and Focus options; Portrait does not. Portrait is better for headshots; Landscape for editorial/story content.

---

### ✅ Reference Card

Dynamically pulls content from an existing node and displays it as a styled card. Best for featuring an existing Person, Post, Event, Page, or Resource without re-entering content.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Reference source** | Entity reference — select a node (event, page, post, profile, resource) |
| **Show teaser lead-in** | Checkbox — show the content's teaser/lead-in text |
| **Style** | Select: Featured / Non-featured |
| **Padding Options** | See above |

---

## Main Content Area Blocks — Media

---

### ✅ Video

An embedded video block (YouTube, Vimeo, or other oEmbed-supported platforms).

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Video Component Title** | Optional heading above the video |
| **Video Description** | Rich text description/caption |
| **Video** | Video media entity (via Media Library) |
| **Alignment** | Select: Left / Center |
| **Padding Options** | See above |

---

### ✅ Audio Player

An accessible audio player for a single audio file. Added in v2.26. Audio previously had to be worked around through the Video or Embed block.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Audio file** | Required. Audio media entity via the Media Library. Accepts `mp3`, `wav`, `aac`, up to 20 MB. |
| **Audio label** | Optional text shown above the player. Defaults to "Listen to this content". |
| **Transcription** | Optional rich text. Added in v3.0. The full text of the audio (what is said, who is speaking, meaningful sounds) so people who cannot hear it still get the content. Visitors open it with a Transcript button below the player. |

Flat form, no tabs. Unlike most blocks it has **no Theme and no Padding Options** field.

---

### ⚠️ Embed

An iframe embed block for third-party tools — forms, maps, calendars, audio players. *Field labels unverified, but the workflow is confirmed.*

**How it works:** Editors add embed content through the **Media Library** — they paste in an embed code or URL, which is saved as a media entity. The Embed block then references that media entity from the Library. Editors do not directly configure width, loading behavior, or type in the block form — those are applied automatically based on the embed type.

**What editors do:** (1) Add an embed code via the Media Library. (2) Place the Embed block in the Layout Builder and select the media entity.

**Accessibility note:** Bluesky, Instagram, and Localist embeds render as `blockquote`/`script` markup rather than an `<iframe>`, so they bypass `embed-wrapper.html.twig` — the one place that currently sets a title attribute for iframe-based embeds. These non-iframe embed types need their own accessible-title handling; don't assume the standard Embed block's title-attribute behavior applies to them. (Tracked in yalesites-org/YaleSites-Internal#1349.)

**Datawrapper embeds:** Accessibility here is creator-dependent, not automatic — alt text/descriptions must be set manually by whoever builds the chart or map in Datawrapper (its auto-generated fallback description is weaker for maps than for line/scatter charts). When advising on a Datawrapper embed, tell editors to set custom alt text in Datawrapper before publishing rather than relying on the default.

**SoundCloud:** As of v2.26 the Embed block accepts SoundCloud **playlist** URLs, not just individual tracks. For a single self-hosted audio file, use the Audio Player block instead.

**For guidance on supported embed types:** https://yalesites.yale.edu/community/requests/supporting-embedded-content-on-the-yalesites-platform

**Important:** Yale no longer supports Qualtrics embeds. Do not recommend it. For surveys, direct editors to Yale-approved alternatives.

---

### ✅ Gallery (Media Grid)

An interactive image grid that opens images in a lightbox/modal when clicked.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Gallery Component Title** | Heading above the gallery grid |
| **Images** | Paragraph sub-items — each is an image with caption |
| **Padding Options** | See above |

As of v2.26, image uploads are capped at **20 MB** platform-wide, and gallery thumbnails and lightbox images load lazily at sized derivatives rather than loading full-size originals up front. Editors uploading large photos should compress them first.

---

## Main Content Area Blocks — Navigation

---

### ✅ Link Grid

A grid of links — useful for "quick access" navigation sections or topic indexes.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Link Grid Component Title** | Heading above the grid |
| **Link Lists** | Paragraph sub-items — each is a list of links |
| **Line Treatment** | Select: Default / All Strong Lines / All Light Lines / No Lines |
| **Theme** | Color swatch picker |
| **Padding Options** | See above |

---

### ✅ Quick Links

A compact, scannable list of links — often used as a "related links" or sidebar section.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Quick Links Component Title** | Heading above the links |
| **Quick Link Content** | Rich text description |
| **Links** | Multiple link fields (URL + link text) |
| **Image** | Optional image entity reference |
| **Padding Options** | See above |

---

### ✅ Button Link

A standalone button or pair of buttons. Useful for adding a prominent CTA without a full content block.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Button Link** | Link field — URL + link text |
| **Button Alignment** | Select: Left / Center / Right |
| **Button Style** | Select: Both Filled / Both Outline / Filled+Outline / Outline+Filled |
| **Padding Options** | See above |

---

## Main Content Area Blocks — Collections

---

### ✅ Facts & Figures

A structured block for statistics, metrics, or key data points. Each item is a number + descriptor.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Facts and Figures Block Title** | Heading above the collection |
| **Content** | Rich text body/description |
| **Image** | Optional image |
| **Facts and Figures Items** | Paragraph sub-items — each has a number and label |
| **Theme** | Color swatch picker |
| **Alignment** | Select: Left / Center |
| **Columns** | Select: Two / Three / Four — grid column count |
| **Padding Options** | See above |

---

### ✅ Custom Cards

The platform's custom card collection block. Displays a set of manually authored cards. Drupal machine name: `custom_cards`, display label: "Custom Cards". **Note:** There is no separate "Card Collection" block type — this is the only card block.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Custom Cards Component Title** | Optional heading above the cards. Max 50 characters. |
| **Cards** | Paragraph sub-items — each card is a `custom_card` paragraph |
| **Card size** | Select: Small *(default)* / Large. Added in v3.0. Small is the size Custom Cards always used; Large gives bigger cards. |
| **Padding Options** | See above |

*No Theme/color field on this block — card styling is determined by the individual card paragraph items.*

---

### ✅ Tiles

A grid of icon/image + label tiles — useful for navigation or feature categories. Drupal machine name: `tiles`.

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Tiles** | Paragraph sub-items — each tile is a `tile` paragraph |
| **Columns** | Select: Two / Three / Four — grid column count |
| **Alignment** | Select: Left / Center / Right |
| **Content Position** | Select: Top / Bottom — position of text relative to tile image |
| **Enable Animation** | Checkbox — enables entrance animation |
| **Padding Options** | See above |

---

## Dynamic Views Blocks

Views blocks are configured entirely in the Layout Builder — site administrators do not have access to the standard Drupal "Structure → Views" admin. See `references/views-reference.md` for the full configuration guide.

---

### ✅ Views

Reworked in v3.0. The single legacy "View" block, and the older Calendar List, Post feed, Profile Directory, and Resource View picker tiles, are gone from the picker. They are replaced by one Views block type per content type and display, all opened from a single **Views** entry under **Dynamic Content** in the block picker.

**How editors add one:** Add block, then **Views** (Dynamic Content). A first step asks two questions, **I Want To Show** (content type) and **As** (display), then **Continue** opens the configure form for the matching block. The form's title names the block, for example "Create Posts - Card Grid View".

| I Want To Show | As | Block type label (machine name) |
|---|---|---|
| Posts | Card Grid / List / Condensed | Posts - Card Grid View (`post_card`), Posts - List View (`post_list_item`), Posts - Condensed View (`post_condensed`) |
| Events | Card Grid / List / Condensed | Events - Card Grid View (`event_card`), Events - List View (`event_list_item`), Events - Condensed View (`event_condensed`) |
| Pages | Card Grid / List / Condensed | Pages - Card Grid View (`page_card`), Pages - List View (`page_list_item`), Pages - Condensed View (`page_condensed`) |
| Profiles | Card Grid / List / Condensed | People - Card Grid View (`profile_card`), People - List View (`profile_list_item`), People - Condensed View (`profile_condensed`) |
| Resources | Card Grid / Portrait Grid / List / Condensed | Resources - Card Grid View (`resource_card`), Resources - Portrait Grid View (`resource_portrait_grid`), Resources - List View (`resource_list_item`), Resources - Condensed View (`resource_condensed`) |

The display is fixed by the block type, so there is no display-mode choice inside the configure form. To change from Card Grid to List, add a new block.

Every Views block shares this form:

| Drupal Field Label | Notes |
|---|---|
| **Instructions** | Read-only help text at the top of the form |
| **Administrative label** | Internal block title |
| **View Heading** | Optional. Shown above the list. Leave blank for no heading. 50-character recommended length. |
| **Header links** | Optional. Up to three link rows (Link 1 to Link 3) shown under the heading, above the results, for example "View all news." Not on Resources Views blocks. |
| **View Parameters** | The Views settings, on four tabs: General; Tags, sorting & pinned; Results & filters; Display options. Card size is on Display options for Card Grid blocks. See `references/views-reference.md`. |
| **Padding Options** | See above |

**Placement:** Card Grid, Portrait Grid, and Condensed go in any content region. List goes only in wide regions (full width, or the 70% column of a two-column section), not the 30% sidebar or 50/50 and 33/33/33 columns. If nothing can be placed in a region, the step says "No Views blocks can be placed in this region." Listing blocks can be made reusable and appear in the Reusable blocks list.

**Existing content:** a deploy step moved existing View, Post feed, Calendar List, Profile Directory, and Resource View blocks onto the matching new block type in place. Profile Directory blocks became People - Card Grid View with small cards and department, email, and phone switched on.

---

### ✅ Event Calendar

A calendar-style event display block (distinct from the Views block for events).

| Drupal Field Label | Notes |
|---|---|
| **Administrative label** | Internal block title |
| **Event Calendar Title** | Heading above the calendar |
| **Links** | Up to three link rows (Link 1 to Link 3). As of v3.0 these are plain link rows instead of "Add paragraph" sub-items. |
| **Basic params** | Custom field: stores event calendar filter configuration |

**Implementation note:** This block's search-as-you-type and month-navigation refresh are driven by a bespoke JS + custom `/events-calendar` AJAX controller, not the standard Views exposed-filter AJAX pipeline used by the other View block modules. See `references/views-reference.md` → Exposed Filters for the accessibility implication.

---

### Resource View (removed from the picker in v3.0)

The old Resource View block (`resource_view`) is no longer in the block picker. Use **Views** with I Want To Show: Resources instead. A v3.0 deploy step moved existing Resource View blocks onto the matching Resources Views block, and every option it offered kept the same label. The block type still exists in config as a safety net until a later cleanup.
