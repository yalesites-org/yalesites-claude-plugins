---
name: yalesites
description: >
  Deep expertise on YaleSites — Yale University's custom Drupal CMS platform. Use this skill for any question about building or managing a YaleSites website, including: adding or configuring blocks in the Layout Builder, choosing between page components, understanding Manage Settings vs Layout Builder, configuring sitewide settings (theme, menus, footer, analytics), working with Views, content types, taxonomy, user roles, accessibility requirements, integrations (Localist, ServiceNow, CAS), and platform eligibility. Also use when helping the Product Manager make platform decisions, evaluate feature requests, advise editors or site builders, or think through Drupal architecture choices for the platform. Use this skill whenever someone asks about trainings, office hours, the training catalog, user guide topics, or YaleSites learning resources.
---

# YaleSites Platform Skill

YaleSites is Yale University's managed Drupal CMS, hosted on Pantheon as a custom upstream. It powers 300+ Yale department and unit websites for 1,200+ editors. The platform deliberately constrains design choices to enforce brand consistency — this is intentional, not a limitation to work around.

## How to use this skill

This skill gives you deep platform context. For most questions, the information in this SKILL.md is sufficient. For deep dives, load the relevant reference file:

| Topic | Reference File |
|---|---|
| All blocks + design options | `references/blocks-reference.md` |
| Block sub-items (accordion items, cards, tiles, etc.) | `references/paragraphs-reference.md` |
| Content type field labels (Page, Post, Event, Resource, Person) | `references/content-types-reference.md` |
| Views (filters, displays, modules) | `references/views-reference.md` |
| Sitewide settings (top toolbar **Settings**: Site, Header, Footer, Theme) | `references/settings-reference.md` |
| User roles and editorial workflow | `references/user-roles-reference.md` |
| ADRs: where they live, naming, PR shape | `references/adr-conventions.md` |

For *measured* usage across the live portfolio: block adoption percentages, config trends, exemplar sites ("who uses X best"), and real page-building patterns: use the `yalesites-portfolio` skill instead of estimating.

---

## Platform Architecture

**Multi-repo structure:**
- `yalesites-project` — Drupal project (custom modules, config, Pantheon upstream)
- `atomic` — Drupal theme (connects Drupal to the component library)
- `component-library-twig` — Storybook component library (source of truth for design options)
- `tokens` — Figma design tokens (feeds the component library)

**Hosting:** Pantheon. Environment flow: Dev → Test → Live. Sites go live via a request workflow requiring OPAC (Office of Public Affairs and Communications) approval.

**Authentication:** Yale CAS (Central Authentication Service) via NetID. Editors log in by appending `/cas` to their site URL (e.g., `https://mysite.yale.edu/cas`).

---

## Admin Interface — The Two Surfaces

Understanding the split between these two surfaces prevents the most common editor confusion.

### Manage Settings (the "Edit" page, at `/edit`)
The **logistical/structural** surface. Accessed via the second toolbar → "Manage Settings." This page has two areas:
- **Main form area (left)** — content fields specific to the content type (title, body, metadata, etc.)
- **Right sidebar** — settings panels including menu placement, URL alias, publication status, and access restrictions. If the sidebar appears collapsed, use the small **settings gear icon** to reopen it.

**Key rule:** If it's about *what this page is called, where it lives, or whether it's published*, it's on Manage Settings.

### Layout Builder (the "Edit Layout and Content" page, at `/layout`)
The **visual composition** surface. Accessed via second toolbar → "Edit Layout and Content." This is where editors:
- Add, remove, and reorder blocks in the Banner area and Main content area
- Configure each block's visual design options (color, layout, etc.)
- Configure Views blocks — all Views configuration on YaleSites happens here in the block form, not in the Drupal admin toolbar

**Key rule:** If it's about *what's on the page visually and how it looks*, it's in the Layout Builder.

### Two Toolbars
1. **Top toolbar** (always visible): Content, Structure, Appearance, People, Reports, Admin — site-wide admin. Note: Content → Manage Main Menu is a shortcut to manage navigation directly.
2. **Second toolbar** (content-specific, appears when viewing a node): Manage Settings | Edit Layout and Content | View | Revisions | Translate

### Top Toolbar — Sitewide Settings Categories

The top toolbar contains all site-wide administrative settings, organized into four categories:

- **Content** — Manage all site content: pages, posts, events, resources, people. Also includes "Manage Main Menu" shortcut and access to the Media Library.
- **Settings** — Site configuration: global theme, font family, site name, footer content, social links, Google Tag Manager ID, and other sitewide preferences. This is where the Global Theme "lever" is set.
- **People** — User management: view all users, assign roles (Site Administrator, Editor, Contributor), and manage access. Only Site Administrators can access this section.
- **Reports** — Site health and status: access Editoria11y accessibility reports, recent log messages, and other diagnostic information.

---

## Content Types

YaleSites has five content types:

| Content Type | Purpose |
|---|---|
| **Page** | General content — department pages, about pages, standard site sections |
| **Post** | News/blog articles; appears in Views-powered listings |
| **Event** | Calendar events; feeds into Views; integrates with Localist |
| **Resource** | Documents, reports, publications, and reference materials |
| **Person** | Faculty, staff, and people profiles |

There is no "Basic Page" or "Landing Page" content type. All pages use the **Page** content type.

---

## Layout Builder — Block Categories

Blocks live in two regions:

**Banner Area** — full-width, above the fold. Only one banner block at a time.
- Grand Hero, Action Banner, Image Banner, Video Banner

**Main Content Area** — below the banner. Multiple blocks stacked vertically.
- Text & Content: Accordion, Callout, Inline Message, Quote Callout, Tabs, Wrapped Image, Wrapped Callout
- Spotlights: Content Spotlight Portrait, Content Spotlight Landscape
- Media: Video, Embed, Gallery
- Navigation: Link Grid, Quick Links
- Collections: Custom Cards, Tiles, Facts & Figures
- Dynamic (Views-powered): Views blocks — configured directly in the Layout Builder block form

For the full list of each block's design options, read `references/blocks-reference.md`.

---

## Layout Builder — Section Layouts

Within the Main Content Area, editors can create **sections** with different column layouts. Each section is one of five layout types an editor can choose (defined in `ys_layouts`, plus core's one-column layout):

| Layout | Machine name | Regions |
|---|---|---|
| **One column (full width)** | `layout_onecol` | `content` |
| **Two column 70/30** | `ys_layout_two_column` | `content` (70%), `sidebar` (30%) |
| **Two column 30/70** (new in v3.0) | `ys_layout_two_column_30_70` | `sidebar` (30%), `content` (70%) |
| **Two column 50/50** | `ys_layout_two_column_50_50` | `content_primary`, `content_secondary` |
| **Three column 33/33/33** | `ys_layout_three_column_33_33_33` | `content_primary`, `content_secondary`, `content_tertiary` |

Two more layouts are structural and never offered in a picker: `ys_layout_banner` (the locked Banner section) and `ys_layout_page_meta` (the Title and Metadata section). Not every content type gets every layout: posts get one column and 50/50 (below the Content Section), profiles get one column, 70/30 and 30/70.

Section padding (top/bottom spacing) is configurable per section via the section settings gear. Options: Default, No top padding, No bottom padding, No padding (top and bottom). Adjacent sections can be visually connected by removing bottom padding on the first and top padding on the second.

### Section Placement Restrictions
The platform uses `layout_builder_restrictions_by_region` to control which block types are allowed in which regions. Restrictions operate at the **block content type level** — meaning separate block content types are required if different display modes need different placement rules. Editors cannot override these restrictions.

**Current restrictions for Views listing blocks** (as of the Views Block Rework epic):

| Display Mode | Full Width | 70% col (70/30 or 30/70) | 30% sidebar | 50/50 | 33/33/33 |
|---|---|---|---|---|---|
| **Card Grid** | yes | yes | yes | yes | yes |
| **List** | yes | yes | no | no | no |
| **Condensed** | yes | yes | yes | yes | yes |
| **Portrait Grid** *(Resources only)* | yes | yes | yes | yes | yes |
| **Event Calendar** *(separate block, not a Views display mode)* | yes | no | no | no | no |

---

## The Design System — Themes and Constraints

### Global Theme ("lever")
Set at the site level in Sitewide Settings (top toolbar → Settings). Controls the overall color palette for the site — which named colors are available and what they look like. Editors cannot override this per-page.

**Available Global Themes (as of current release):**
- **Old Blues** — Yale blue-centric palette
- **New Haven Greens** — green-focused palette
- **Shoreline Summer** — warm/summer tones
- **ONHA** — Office of New Haven Affairs palette
- **It's Your Yale** — Yale community-focused palette
- **AI** — palette for AI-related sites

**Coming in the next release (not yet in production):**
- **Whitney Humanities Center** — do not recommend or promise this to editors until it ships

The full color swatches per theme are viewable at: https://yalesites-org.github.io/component-library-twig/?path=/story/tokens-colors--color-global-themes

### Per-block color picker ("Theme" field)
Each block in the Layout Builder exposes a **"Theme"** field — a color swatch picker showing named colors with hex codes (e.g., "Blue Yale #00366b", "Gray 100 #f7f7f7", "Blue Light #61a8ff"). Editors select from these named swatches. The available colors depend on the site's Global Theme.

**Important language note:** Always refer to colors by their actual displayed names (e.g., "Blue Yale", "Gray 800"). Never reference internal values like "theme one" or "color slot 3" — editors don't see those.

**Critical constraint:** The platform is intentionally prescriptive. Design options are limited to what the component library exposes — editors cannot add custom CSS, override colors arbitrarily, or inject HTML. This is by design to maintain brand consistency across 300+ Yale sites.

### What editors CAN control (per block):
- Color accent (via the color swatch picker)
- Layout variants (e.g., image left/right, column count)
- Content/text fields
- Whether optional elements appear (images, links, badges, overlays)
- Heading font and numeral style (sitewide, in Site Settings)

### What editors CANNOT control:
- Font size (set by design tokens)
- Custom colors outside the Yale-approved palette
- Arbitrary HTML injection into most blocks
- Moving blocks between Banner and Main Content regions

### Font Settings
Since v3.0, the Look and feel tab of Site Settings has three font controls (they replaced the single Font Pairing choice):
- **Heading font:** Yale New (default) or Mallory
- **Heading numeral style:** Old-Style or Lining
- **Body numeral style:** Old-Style or Lining

Body text is always Mallory. Font size is not customizable: it is set by the design token system. See `references/settings-reference.md` for details.

---

## Media Library

The Media Library (accessible via top toolbar → Content → Media, or when inserting images in a block) stores all reusable media assets on the site. There are five media types:

- **Images** — Standard images used in blocks, banners, and content. Supports alt text, focal point cropping, and reuse across multiple pages.
- **Videos** — Embedded video content (typically YouTube or Vimeo). Used in the Video block and Video Banner.
- **Background Videos** — Full-bleed autoplay videos used specifically in banner contexts.
- **Embeds** — Third-party iframe embeds (managed via `ys_embed` module). Used in the Embed block for content like maps, forms, and external tools.
- **Documents** — Uploaded files (PDFs, Word docs, etc.) for download links and the Resource content type.

**Best practice:** Upload images through the Media Library rather than one-off. This allows the image to be reused across pages and updated site-wide from a single location.

---

## Menus & Navigation

YaleSites supports three types of navigation menus:

### Basic Nav
Standard hierarchical navigation. Best for sites with straightforward information architecture and a modest number of top-level sections. Supports dropdown sub-menus.

### Mega Nav
Expanded navigation with rich content in the dropdown panels — supports images, descriptions, and grouped links. Best for large sites with many sections that benefit from visual navigation aids.

### Focus Nav
Simplified navigation designed for focused user journeys (e.g., campaign sites, event sites, single-purpose microsites). Presents fewer navigation options to reduce distraction.

**To add a page to the main menu:** Go to that page's Manage Settings (`/edit`) → right sidebar → Menu settings → enable "Provide a menu link" → select the correct menu and parent item → save.

**Shortcut for managing navigation directly:** Top toolbar → Content → Manage Main Menu. This bypasses individual page settings and lets you manage the entire menu tree in one place — drag to reorder, add custom links, disable items.

**Footer and Utility Menus** are configured in Settings → Menus.

---

## Content Collections (Secondary Navigation)

Content Collections are a secondary navigation system for sites that have sections with many related pages — a User Guide, a report series, a documentation hub. They appear as a persistent contextual nav within a defined section of the site.

**What they do:** Group a set of pages under a shared label and display navigation links between those pages automatically. When a visitor is on any page within the collection, they see the collection nav, making it easy to move between related pages.

**How to create a Content Collection:**
1. Go to top toolbar → Structure → Content Collections
2. Create a new collection with a name and optional description
3. Add pages to the collection
4. On each page that should display the collection nav, configure it via page settings

**Display options:** The collection nav can be configured to appear in the header (below the main nav) or as a sidebar element, depending on the site's layout settings.

**Menu link title (v2.26):** A page in a collection can be given its own menu link title, separate from the page title, so a long or technical page title doesn't have to be what appears in the collection nav.

**Key distinction:** Content Collections are for grouping and cross-linking related pages — NOT the same as the main menu. A page can be in both the main menu and a Content Collection; they serve different purposes.

---

## Views — How They Work on YaleSites

Views are configured **entirely within the Layout Builder**. Site Administrators do not have access to the standard Drupal "Structure → Views" admin screen. The workflow is:

1. In the Layout Builder, click "+" to add a block
2. Pick the **Views** tile under Dynamic Content
3. Choose **I Want To Show** (the content type) and **As** (the display), then click **Continue**
4. Set the heading, tags, sort, pinned items, visitor filters and item count in the block form
5. Save the block

**One Views entry (v3.0):** the block picker has a single **Views** tile under Dynamic Content. The editor answers **I Want To Show** (Posts, Events, Pages, Profiles, Resources) and **As** (a display), clicks **Continue**, and gets the form for one of 16 Views block types. All of them, Resources included, are built on `ys_views_basic`. The older `ys_views_content_resources` module and its Resource View block are no longer in the picker; existing blocks were converted in place on deploy.

**Content type labels in the Views block form:** Posts, Events, Pages, Profiles (not "Person"), Resources. These are the exact labels users see. Never refer to content types by their Drupal machine names (post, event, page, profile, resource) when helping users.

### Views Display Modes
Each content type supports specific display modes. These are editor-facing labels (not Drupal machine names):

| Content Type | Display Modes |
|---|---|
| **Posts** | Card Grid, List, Condensed |
| **Events** | Card Grid, List, Condensed (plus the separate Event Calendar block) |
| **Pages** | Card Grid, List, Condensed |
| **Profiles** | Card Grid, List, Condensed |
| **Resources** | Card Grid, List, Condensed, Portrait Grid |

The **Event Calendar** is a separate block content type (`event_calendar`) with its own picker tile. The old People **Directory** display is gone in v3.0: existing directory blocks became a Card Grid with Small cards and Department, Email and Phone turned on.

The Views block form has four tabs: General; Tags, sorting & pinned; Results & filters; Display options. Its **Header links** (up to three) show under the heading, above the results. Resources Views blocks have no Header links field.

### Views Architecture (ys_views_basic)
Internally, `ys_views_basic` uses:
- `ViewsBasicManager` — service class that builds and executes views queries; contains `ALLOWED_ENTITIES` constant defining content types, view modes, and sort options
- `ViewsBasicDefaultWidget` — the main FieldWidget that renders the block configuration form in Layout Builder
- `EventCalendarDefaultWidget` — separate widget for the calendar display mode; extends `ViewsBasicWidgetBase`
- `ViewsBasicWidgetBase` — abstract base class (being introduced in the Views Block Rework epic) containing shared form logic. Settings split three ways: shared settings live once on this base class, type-specific settings live in each type's own widget class, and mode-specific availability (e.g., a setting that only applies to Calendar mode) is controlled by a capability flag rather than duplicating the setting per type — one edit point per concern.
- The two Drupal Views scaffolds used internally: `views_basic_scaffold` (for post/page/profile) and `views_basic_scaffold_events` (for events, which requires aggregation for date handling)

See `references/views-reference.md` for the complete list of display formats, sort options, and filter options with their exact labels.

---

## Editorial Workflow

YaleSites uses a content moderation system with three states integrated into the Manage Settings right sidebar.

**Content moderation states:**
- **Draft** — default state when content is created; not publicly visible. Contributors can only save to Draft.
- **Published** — live and visible to site visitors. Editors and Site Administrators can publish.
- **Archived** — removed from public view but preserved in Drupal; content can be restored.

**The Tasks: Draft sidebar** — Editors and Site Administrators can leave notes on content during review using the moderation sidebar, providing a lightweight review workflow.

**Revision history** is available via the "Revisions" tab in the second toolbar. Editors can compare revisions and restore previous versions.

**Workflow by role:**
- Contributor creates/edits → saves as Draft → Editor reviews → publishes or requests changes
- Site Administrator has full control over all states
- Only Editors and Site Administrators can move content to Published or Archived

---

## Taxonomy & Vocabulary

Taxonomy vocabularies categorize content and power Views filters. Managed via `ys_taxonomy_manager`.

**Common vocabularies:**
- **Tags** — general-purpose content tagging; flexible, editor-defined
- **Category** — structured classification for grouping content by type or topic
- **Audience** — defines who content is intended for (e.g., students, faculty, staff, alumni)

**How taxonomy connects to Views:** When a Views block is configured in the Layout Builder, editors can filter results by taxonomy terms — for example, showing only Posts tagged "Research" or Events categorized as "Public Lecture."

**Planning advice:** Before launching a site, agree on a consistent vocabulary structure. Inconsistent tagging makes Views filters unreliable. Tags should reflect actual content topics, and Category/Audience should have a defined, finite set of terms.

---

## Accessibility

YaleSites has **Editoria11y** built in — an accessibility checker developed by Princeton that scans for WCAG violations after each page save. It highlights issues like missing alt text, empty headings, and poor link text directly on the page.

**How Editoria11y works:** After saving a page, a small indicator appears in the lower corner showing any detected accessibility issues. Clicking it reveals the specific elements and issue type. Editors can mark issues as dismissed if they are intentional or known false positives.

**Site-wide accessibility reports** are available via top toolbar → Reports → Editoria11y. This shows outstanding issues across all pages for a full site audit.

**Creating Accessible Content — key practices:**
- Provide descriptive alt text for all images; mark decorative images as decorative explicitly
- Use heading hierarchy correctly — do not skip heading levels (e.g., H2 → H4 without H3)
- Write descriptive link text — "Read more about the YaleSites platform" not "Click here"
- Avoid using color alone to convey meaning
- Include captions and transcripts for video content
- Use tables only for tabular data, not layout; include proper headers

**Siteimprove** is a related external service for ongoing accessibility and SEO monitoring. It connects to Yale's broader usability framework at usability.yale.edu.

---

## Google Tag Manager

YaleSites supports Google Tag Manager (GTM) for analytics and tracking integrations.

**Setup:** Enter the GTM container ID in Settings (top toolbar → Settings → Google Tag Manager). Once the ID is entered, GTM fires on all pages.

**What GTM enables:** Deploy tracking pixels, configure Google Analytics (GA4), set up conversion tracking, and add other marketing or analytics scripts without code changes.

**Relationship to Siteimprove:** Siteimprove is a separate analytics and accessibility platform that operates independently of GTM. Both can be active simultaneously.

**Important note:** GTM configuration happens in the Google Tag Manager interface itself — YaleSites only provides the container ID hook.

---

## Common Misconceptions

**1. "I'll just edit the layout from the Manage Settings page."**
Wrong surface. Manage Settings (`/edit`) controls page metadata, content fields, menus, and publication status. The Layout Builder (`/layout`) controls blocks and visual design. Many editors spend 10 minutes on the wrong screen.

**2. "I need to add a block every time I want new content."**
Not always. For basic text content, the body/content fields in Manage Settings may be sufficient. Layout Builder is for structured/designed components.

**3. "Why can't I pick Yale Blue in the color picker?"**
The color options shown in the block's color picker are defined by the site's Global Theme — they are already Yale-approved colors. If the color the editor wants isn't shown, it means their site's theme doesn't include it as an option, and that is intentional.

**4. "Views is just a list block I can drop on the page."**
Views is the most complex feature on the platform. It dynamically queries content based on filters, sorts, and display configurations. On YaleSites, all Views configuration happens in the Layout Builder block form — there's no separate Views admin. See `references/views-reference.md`.

**5. "Any Yale department can just get a YaleSites site."**
Not quite. Sites require OPAC approval. Yale School of Medicine (YSM) has their own separate platform and is explicitly excluded. Student organizations have a separate pathway.

**6. "I can customize the design beyond what's in the block settings."**
No. The platform is intentionally locked down. Editors cannot add custom CSS or override design tokens. Site builders can request custom components through the product roadmap process.

**7. "The menu section isn't on the Manage Settings page."**
It is — but it's in the **right sidebar**, which can be accidentally collapsed. Tell the editor to look for the small gear/settings icon to reopen the sidebar. Menu settings live there, not in the main form area.

**8. "Content Collections are just another type of menu."**
Content Collections and menus serve different purposes. Menus define primary site navigation (visible to all visitors site-wide). Content Collections create contextual secondary navigation linking related pages within a section. A page can have both a menu placement and be part of a Content Collection.

---

## Integrations & Custom Modules

Key custom modules (`web/profiles/custom/yalesites_profile/modules/custom/`):

| Module | Purpose |
|---|---|
| `ys_core` | Platform foundation, shared utilities |
| `ys_layouts` | Layout Builder regions and layout types |
| `ys_themes` | Global theme system, design tokens bridge |
| `ys_toolbar` | Custom admin toolbars |
| `ys_views_basic` | The Views block: all 16 Views block types, Resources included |
| `ys_views_content_resources` | Legacy Resources Views module; its block left the picker in v3.0 |
| `ys_localist` | Localist events integration |
| `ys_embed` | Third-party iframe embeds (via Media Library) |
| `ys_servicenow` | ServiceNow integration |
| `ys_ai` | Ask Beacon AI integration — a **visitor-facing chatbot** that answers questions using the site's published content, with citations. It is not a content-authoring or editing assistant. |
| `ys_alert` | Sitewide alert banner |
| `ys_captcha` | Form spam protection |
| `ys_migrate` | Content migration tools |
| `ys_node_access` | Content access restrictions |
| `ys_starterkit` | New site scaffolding |
| `ys_campus_groups` | Campus Groups integration |
| `ys_mail` | Email configuration |
| `ys_file_management` | File/media management |
| `ys_book` | Book (hierarchical page) content type |
| `ys_taxonomy_manager` | Taxonomy administration |
| `ys_integrations` | Shared integrations framework |

---

## Localist Integration

Localist is a third-party event management platform used by many Yale departments. Sites with the Localist integration enabled (`ys_localist` module) get automatic event syncing:

- Events created in Localist are **automatically fed into the YaleSites Drupal site** as Event content type nodes — no manual re-entry needed.
- The synced events appear in Views-powered event listings automatically, just like manually created Event nodes.
- Several fields on the Event edit form are **disabled (read-only)** when populated by Localist — Localist ID, Event Source, Event Status, Localist event URL, image URL, ICS URL, and Register enabled. Editors should not attempt to edit these.
- Editors can still create events manually in Drupal if they don't use Localist.
- The integration is enabled per-site, not globally — not every YaleSites site uses Localist.

---

## User Roles & Editorial Workflow

YaleSites has three user roles. See `references/user-roles-reference.md` for the full permissions table.

- **Site Administrator** — full control: can assign roles, publish, delete, restore content, and manage all site settings
- **Editor** — can publish, edit, create drafts, restore, and delete content; cannot assign roles
- **Contributor** — can create and edit drafts; **cannot publish** — changes must be approved by an Editor or Administrator

**Content moderation states:** Draft (default, not public) → Published (live) → Archived (hidden, preserved).

Existing users remain Site Administrators when these roles were introduced.

---

## Platform Eligibility & Lifecycle

- **Who qualifies:** Yale departments, units, and affiliated organizations with OPAC approval
- **Who doesn't:** Yale School of Medicine (separate platform); student orgs have separate pathway
- **Implementation options:** Self-service (editors build it), or assisted implementation with vendor support
- **Go-live process:** Requires OPAC sign-off → Pantheon dev environment → Test → Live
- **Scale:** 300+ active sites, 1,200+ editors as of platform documentation

---

## Training & Support Resources

YaleSites provides several learning pathways for editors and site builders. When an editor asks about training, learning the platform, or getting help, direct them here.

### Training Catalog
Browse all training offerings at: https://yalesites.yale.edu/training-catalog

Current offerings include:

- **Building with Blocks** — Live Zoom training covering the Layout Builder, how to use blocks, and how to arrange them for beautiful pages. This is the core hands-on training for new editors.
- **Auditing and Web Maintenance Webinar** — How to establish a regular audit and maintenance schedule to avoid large-scale overhauls. Covers reviewing content, checking links, and keeping sites current.
- **Conducting a Content Audit Webinar** — Step-by-step process for cataloging and analyzing all content on a site, including performance assessment.
- **Interpreting and Using Analytics Data Webinar** — How to understand website analytics: who your users are and which parts of your site are succeeding or failing.
- **Using a Content Matrix Webinar** — Content planning using a matrix tool to visualize content mix and align content with communication goals.
- **Web Writing Best Practices Webinar** — How writing for the web differs from other writing; how to reach various audiences with clear, scannable content.
- **YaleSites Office Hours** — Open Q&A format. Editors bring any questions about the platform and get answers from the YaleSites team. Also a great way to hear what other editors are working through.

### Live Trainings (Zoom)
Training sessions are offered as **live Zoom sessions** on a regular schedule. These are the in-person (virtual) trainings where editors can ask questions in real time. "Building with Blocks" is the most important starting point for new editors.

Sign up for upcoming live sessions at: https://yalesites.yale.edu/trainings

### Office Hours
A dedicated session where editors can meet with a YaleSites team member and ask any questions. No fixed agenda — it's your time to get specific help. Highly recommended for new editors and for complex questions that are hard to resolve by email.

Upcoming office hours: https://yalesites.yale.edu/upcoming-events

### Resource Library
The Resource Library (https://yalesites.yale.edu/explore-resources) contains written resources beyond the User Guide, including:
- Learn the Basics — foundational resources for new editors
- Working With Content — content strategy and management guides
- Tips and Tricks — time-saving techniques and advanced tips

### Email Support
Send questions to yalesites@yale.edu. Every email creates a ServiceNow ticket and is responded to by the YaleSites team. Best for specific issues, bug reports, or questions that need a team member's direct attention.

---

## User Guide Structure

The User Guide at https://yalesites.yale.edu/explore-resources/user-guide covers all platform features. Use this map when directing editors to self-serve documentation:

### Building Your Site
- **Content Types** — The five content types and when to use each
- **Manage Settings** — The `/edit` interface: fields, sidebar, URL alias, menu placement, publishing
- **Edit Layout and Content** — The Layout Builder (`/layout`): adding blocks, reordering, configuring sections
- **Create Powerful Page Sections** — Multi-column layouts, section padding, visual rhythm
- **Building with Blocks** — Block-by-block guide to Banner blocks and Main Content Area blocks
- **Sitewide Settings** — Top toolbar settings: global theme, font, site name, footer, GTM
- **Secondary Navigation with Content Collections** — Creating and managing Content Collections
- **Working with Images in YaleSites** — Image upload, alt text, cropping, Media Library

### Managing Site Content
- **Managing Site Content** — Content organization overview, editorial best practices
- **Building Your Menu** — Main navigation, footer menu, utility menu; Basic Nav, Mega Nav, Focus Nav
- **Editorial Workflow** — Draft/Published/Archived states; Contributor/Editor/Admin roles; moderation sidebar
- **Google Tag Manager** — Adding a GTM container ID; what GTM enables
- **Media Library** — The five media types; uploading and reusing media assets
- **Using Taxonomy and Vocabulary** — Vocabularies (Tags, Category, Audience); using taxonomy in Views filters

### Creating Accessible Content
- **Creating Accessible Content** — Yale's accessibility commitment; alt text, headings, link text, color contrast, tables
- **Accessibility with Editoria11y** — How the built-in checker works; reviewing and resolving issues; site-wide reports

### Standalone Pages
- **Term Glossary** (https://yalesites.yale.edu/term-glossary) — Definitions of YaleSites platform terminology
- **Go-Live Checklist** (https://yalesites.yale.edu/go-live-checklist) — Pre-launch checklist to catch common pitfalls

---

## Editor Support Resources

When editors need help beyond what you can provide, direct them to these resources:

- **Email support:** yalesites@yale.edu — emails create ServiceNow tickets and are responded to by the YaleSites team. Best for specific issues, bug reports, or questions that need a team member's attention.
- **Live trainings (Zoom):** https://yalesites.yale.edu/trainings — sign up for live Zoom training sessions including "Building with Blocks" and content strategy webinars.
- **Training catalog:** https://yalesites.yale.edu/training-catalog — browse all available training topics.
- **Office hours:** https://yalesites.yale.edu/upcoming-events — one hour with a YaleSites team member. Highly recommended for new editors and complex questions.
- **User guide:** https://yalesites.yale.edu/explore-resources/user-guide — comprehensive documentation covering all platform features.
- **Resource library:** https://yalesites.yale.edu/explore-resources — additional guides, tips, and resources.

---

## Answering Common User Questions

**"How do I add a block to my page?"**
1. Navigate to your page and click "Edit Layout and Content" in the second toolbar
2. In the Layout Builder, click the "+" button in the region where you want the block (Banner or Main content area)
3. Browse or search for the block type you want
4. Configure its content and design options in the block configuration panel
5. Click Save Layout when done

**"How do I change the color of a block?"**
In the Layout Builder, click the edit (pencil) icon on the block. Look for the color swatch picker — it shows the available colors with their names and hex code previews. Select the color you want and save the block.

**"My page isn't showing up in navigation."**
Go to the page's Manage Settings (`/edit`) and look at the **right sidebar**. If the sidebar is collapsed, click the gear icon to open it. Find "Menu settings," enable "Provide a menu link," select the correct menu, and save. You can also manage navigation directly at Content → Manage Main Menu in the top toolbar.

**"How do I create a news listing page?"**
In the Layout Builder, add a block and pick **Views** under Dynamic Content. Choose Posts under I Want To Show, pick a display under As, click Continue, and configure the block form. See `references/views-reference.md` for details on configuration options.

**"Why can't I change the font or colors freely?"**
Colors are limited to the Yale-approved palette in your site's theme. The heading font and numeral styles can be changed in Site Settings, but font size is locked by the design system. This is intentional to maintain Yale brand consistency.

**"Where can I get training on YaleSites?"**
The YaleSites team offers live Zoom training sessions — the best starting point is "Building with Blocks," which covers the Layout Builder hands-on. Sign up at https://yalesites.yale.edu/trainings. Browse all training topics at https://yalesites.yale.edu/training-catalog. For one-on-one help, attend Office Hours at https://yalesites.yale.edu/upcoming-events.

**"How do I add images to my site?"**
Images are managed through the Media Library. When configuring a block in the Layout Builder, look for the image field and use "Add media" to upload or select from the library. Always fill in the alt text. Mark decorative images explicitly as decorative so screen readers skip them.

**"How do I set up secondary navigation for a section of my site?"**
Use Content Collections. Go to Structure → Content Collections, create a collection, add the relevant pages, and configure which pages display the collection nav. This gives you a persistent contextual nav for that section — separate from the main menu.

**"My content is saved but visitors can't see it."**
Check the publication status. Go to Manage Settings → right sidebar → look at the moderation state. If it says "Draft," the page is not publicly visible. Change it to "Published" (if you're an Editor or Administrator) or ask an Editor to publish it (if you're a Contributor).
