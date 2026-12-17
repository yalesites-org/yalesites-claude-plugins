# YaleSites Content Types Field Reference

Field labels verified from `config/sync/` (develop branch; Event, Post, and Resource re-checked at the v3.0.0 tag). Fields listed in form display order. Fields common to all content types are listed once in the shared section below.

---

## Fields Shared by All 5 Content Types

These fields appear on every content type's Manage Settings form:

| Field Label | Notes |
|---|---|
| **Title** | Required. The page/content title. |
| **Audience** | Taxonomy (audience vocabulary). Filters content in Views. |
| **Custom Vocab** | Taxonomy (custom_vocab vocabulary). Site-specific custom categorization. |
| **Tags** | Taxonomy (tags vocabulary). General-purpose tagging. |
| **URL alias** | Path alias for the page URL. |
| **URL redirects** | Set up redirects from old URLs to this page. |
| **Metadata** | SEO meta tags (title, description, Open Graph, etc.). In the sidebar. Uses the `metatag_firehose` widget — this is identical across all 5 content types (Event, Page, Post, Profile, Resource); there is no "simple" vs. "complex" metatag split by content type. `metatag_simple_widget` is not installed/used anywhere on the platform. If a content type appears to show fewer metatag groups in the live UI than another, that's not explained by a config difference at the widget/field level — treat it as unverified UI behavior, not a documented distinction. |
| **CAS Login Required** | Boolean. Restrict this page to CAS-authenticated (Yale NetID) users only. |
| **Pin to the beginning of list** | Boolean. Pins content to the top of Views listings. |
| **External Source** | Link field. When set, clicking this content in listings redirects to an external URL instead of this page. Bypasses the Layout Builder. |
| **Simple XML Sitemap** | Controls whether this content appears in the XML sitemap. |

**Teaser fields** (also shared by all — used in card/feed displays):

| Field Label | Notes |
|---|---|
| **Teaser Title** | Overrides the node Title in card and feed displays. |
| **Teaser Text** | Short description for cards. Max 150 characters. |
| **Teaser Media** | Image used in card displays. Falls back to the content's main image if not set. |

---

## Page

General department pages, about pages, and standard site sections.

| Field Label | Required | Notes |
|---|---|---|
| **Title** | Yes | |
| **Category** | No | Taxonomy (page_category vocabulary). As of v2.26 the vocabulary ships with a description and six starter terms: Featured, About, Research, Academics, Contact, Landing Page. Before that the dropdown was empty on new sites. Site admins can still add their own terms. |
| **Audience** | No | *(shared)* |
| **Custom Vocab** | No | *(shared)* |
| **Tags** | No | *(shared)* |
| **Teaser** fieldset | — | Teaser Title, Teaser Text, Teaser Media |
| **Collection Navigation Display** | **Yes** | Select: "In Content Section" / "In Site Header" — controls where secondary nav appears |
| *(Sidebar)* **CAS Login Required** | No | *(shared)* |
| *(Sidebar)* **Pin to the beginning of list** | No | *(shared)* |
| *(Sidebar)* **External Source** | No | *(shared)* |
| **URL alias** | No | *(shared)* |
| **Metadata** | No | *(shared)* |

**Metatag groups (v2.26):** Post and Resource were showing extra metatag groups in Manage Settings. Both now show Basic Tags plus AI Meta data only, matching Page.

**Note:** "Collection Navigation Display" is a required field unique to Page — it determines whether the secondary/collection navigation renders inside the content area or in the site header.

---

## Post

News articles and blog posts. Appears in Views-powered news listings.

| Field Label | Required | Notes |
|---|---|---|
| **Title** | Yes | |
| **Associated Profile** | No | Entity reference to a Profile node — links the post to an author Profile for sorting |
| **Author** | No | Free-text author name string — displayed in post metadata |
| **Publish Date** | **Yes** | Date/time. Defaults to the current date/time. Used for sorting in Views. A published post with a future Publish Date stays out of Views (pinned posts included) until that date, though the post page itself works right away. As of v3.0 the field's help text says so, and saving such a post shows a green message: "This post is published, but it will not appear in Views until its Publish Date, [date]." |
| **Category** | No | Taxonomy (post_category vocabulary) |
| **Tags** | No | *(shared)* |
| **Audience** | No | *(shared)* |
| **Custom Vocab** | No | *(shared)* |
| **Teaser** fieldset | — | Teaser Lead-In (short eyebrow text), Teaser Title, Teaser Text, Teaser Media |
| *(Sidebar)* **Show Social Media Sharing Links** | No | Boolean. Default off. Shows social sharing buttons on the post. |
| *(Sidebar)* **Show Read Time** | No | Boolean. Shows estimated read time. |
| *(Sidebar)* **CAS Login Required** | No | *(shared)* |
| *(Sidebar)* **Pin to the beginning of list** | No | *(shared)* |
| *(Sidebar)* **External Source** | No | *(shared)* |
| **URL alias** | No | *(shared)* |
| **Metadata** | No | *(shared)* |

**Post-specific Teaser field:** Posts have an additional "Teaser Lead-In" field — a short eyebrow/label text displayed above the title in card views.

**Post layout (v3.0):** in Layout Builder, posts can now add One column and Two column (50/50) sections below the Content Section, for example a row of two images under the text. The Title and Metadata section stays locked, and nothing can be added above the Content Section.

---

## Event

Calendar events. Uses a tabbed form interface. Integrates with the Localist platform.

The event form is organized into **5 tabs** plus persistent sidebar fields.

### Tab 1: Basic Info

| Field Label | Required | Notes |
|---|---|---|
| **Title** | Yes | Event name |
| **Description** | No | Rich text body |
| **Event Website** | No | Link field with title — for Register/RSVP links |
| *Location* fieldset: **Event Experience** | No | Taxonomy (event_type vocab): e.g. In-Person, Online, Hybrid |
| *Location* fieldset: **Location details** | No | **New in v3.0.** Rich text (restricted_html) for extra details such as a building entrance, directions, or an address that is not in the Yale Location list. Editable on every event, Localist or not. Virtual meeting links go in Stream URL instead. On deploy, any Room text on non-Localist events was moved into this field. |
| **Dates** | No | Smart Date field — supports single and recurring events |
| **Recurring Event** | No | Boolean — marks event as recurring |
| *Stream information* fieldset: **Stream URL** | No | Link to livestream. Read-only on events that come from Localist (v3.0) |
| *Stream information* fieldset: **Stream embed code** | No | Embed code for inline streaming. Read-only on events that come from Localist (v3.0) |

**Moved in v3.0:** **Yale Location** and **Room** are no longer in Basic Info. They now sit on the Localist Data tab and are always read-only (see Tab 5). Editors who used Room for addresses should use Location details.

### Tab 2: Teaser

| Field Label | Required | Notes |
|---|---|---|
| **Teaser Title** | No | *(shared)* |
| **Teaser Text** | No | *(shared — max 150 chars)* |
| **Teaser Media** | No | *(shared)* |

### Tab 3: Taxonomies

| Field Label | Required | Notes |
|---|---|---|
| **Tags** | No | *(shared)* |
| **Event Category** | No | Taxonomy (event_category vocab) |
| **Audience** | No | *(shared)* |
| **Custom Vocab** | No | *(shared)* |

### Tab 4: Tickets

| Field Label | Required | Notes |
|---|---|---|
| **Ticket cost** | No | Free text — e.g. "Free", "$25" |
| **Ticket registration URL** | No | Link to ticket/registration page |

### Tab 5: Localist Data

These fields are **populated automatically** by the Localist integration and are disabled (read-only) when set. Editors should not edit them manually.

| Field Label | Notes |
|---|---|
| **Localist ID** | Auto-populated from Localist |
| **Event ID** | External source event ID |
| **Event Source** | Taxonomy (event_sources vocab) |
| **Event status** | Taxonomy (event_status vocab) |
| **Localist event URL** | Link back to the Localist event |
| **Localist event image URL** | Source image URL from Localist |
| **Localist ICS URL** | Calendar subscription link |
| **Localist Register enabled** | Whether registration is enabled in Localist |
| **Yale Location** | Taxonomy (event_place vocab), Yale building/venue. Moved here from Basic Info in v3.0 and always read-only, with a "Set by Localist" note. The Localist import now creates a missing Yale Location term from the event's location data instead of dropping it. |
| **Room** | Free text room/space name. Moved here from Basic Info in v3.0 and always read-only. Shown on the event page only for Localist events. |

On the event page, the Location section shows Yale Location, then Room (Localist events only), then Location details.

### Persistent sidebar/bottom fields (outside tabs)

| Field Label | Required | Notes |
|---|---|---|
| **CAS Login Required** | No | *(shared)* |
| **Pin to the beginning of list** | No | *(shared)* |
| **External Source** | No | *(shared)* |
| **URL alias** | No | *(shared)* |
| **Metadata** | No | *(shared)* |

---

## Resource

Documents, reports, publications, and reference materials. Requires a file, video, or image attachment. As of v2.22, the Resource content type includes full publication support for journal articles, working papers, and scholarly content.

The Resource form is organized into four tabs: **Basic Info**, **Teaser**, **Publication Info**, and **Taxonomies** (verified at v3.0.0).

### Basic Info tab

| Field Label | Required | Notes |
|---|---|---|
| **Title** | Yes | |
| **Description** | No | Rich text body (restricted_html format) |
| **Resource Media** | **Yes** | Document, video, or image media entity, the primary file or media item |
| **Related Content** | No | Entity reference to related content (chosen through a Views-based picker); renders in a minimal title + date view mode. (Earlier versions of this reference called it "Related Resources".) |

### Publication Info tab

| Field Label | Required | Notes |
|---|---|---|
| **Resource Publication Date** | No | Date/time. Full date required even if only the year will display. |
| **Date Format** | No | Select: **Year** / **Month/Year** / **Month/Day/Year** (default: Month/Day/Year): controls how the date displays publicly |
| **Affiliated Authors** | No | Entity reference to Profile nodes: links the resource to Yale-affiliated authors. Displays as linked names. (Previously labeled "Authors") |
| **Non-Affiliated Authors** | No | Unlimited double field (First Name + Last Name columns) for authors without a Profile node. Displays as plain text. Both author lists are merged and sorted alphabetically on display. |
| **Document Control Number(s)** | No | The DCN field. Multi-value; each row has a **DCN Type** (ISBN, ISPS ID, Ref) and a **DCN Identifier**. As of v3.0 the help text reads: choose the DCN type, then enter the identifier. |
| **Abstract** | No | Rich text summary of the publication (restricted_html format) |
| **Citation** | No | Formatted citation text (restricted_html; supports `<sub>` and `<sup>` tags for academic formatting) |
| **Journal Publication Name** | No | Name of the journal or publication venue |
| **Journal Publication Issue** | No | Issue, volume, or edition identifier |

### Taxonomies tab

| Field Label | Required | Notes |
|---|---|---|
| **Resource Category** | No | Taxonomy (resource_category vocabulary). Moved from Basic Info tab in v2.22. Accessible to site admins via Manage Taxonomies. |
| **Audience** | No | *(shared)* |
| **Custom Vocab** | No | *(shared)* |
| **Affiliation** | No | Taxonomy (affiliation vocabulary) |
| **Discipline** | No | Taxonomy (new Discipline vocabulary, added v2.22) |
| **Academic Years** | No | Taxonomy (new Academic Years vocabulary, added v2.22; pre-populated with year terms) |
| **Areas of Study** | No | Taxonomy (new Areas of Study vocabulary, added v2.22) |
| **Geographic Areas** | No | Taxonomy (new Geographic Areas vocabulary, added v2.22) |
| **Tags** | No | *(shared)* |

### Teaser / Sidebar fields

| Field Label | Required | Notes |
|---|---|---|
| **Teaser** fieldset | — | Teaser Title, Teaser Text, Teaser Media |
| *(Sidebar)* **CAS Login Required** | No | *(shared)* |
| *(Sidebar)* **Pin to the beginning of list** | No | *(shared)* |
| *(Sidebar)* **External Source** | No | *(shared)* |
| **URL alias** | No | *(shared)* |
| **Metadata** | No | *(shared)* |

**Note on authors:** Affiliated Authors (Profile node references) and Non-affiliated Authors (plain-text first/last name) are grouped under an "Authors" section on the form. On the published page, both lists are merged and sorted last-name-first alphabetically. Affiliated authors render as links to their Profile pages; non-affiliated render as plain text.

**Note on Revision Date:** A Revision Date field exists in the database but is intentionally hidden from the editor-facing form.

**New taxonomy vocabularies (v2.22):** Academic Years, Areas of Study, Discipline, Geographic Areas. Editors and site admins can manage terms in these vocabularies via Manage Taxonomies in the top toolbar.

---

## Profile

Faculty, staff, and people profiles. Used in directory and profile Views.

The form has two main fieldsets: **General Information** and **Contact Information**.

### General Information fieldset

| Field Label | Required | Notes |
|---|---|---|
| **Title** | Yes | Full display name |
| **First Name** | No | Used for display; last name drives A-Z sorting in Views |
| **Last Name** | No | Primary sort field for profile directories |
| **Prefix** | No | Honorific — e.g. Dr., Prof. |
| **Pronouns** | No | Free text |
| **Position** | No | Job title or primary role |
| **Subtitle** | No | Secondary title or additional role (supports inline HTML) |
| **Department** | No | Department name (free text) |
| **Affiliation** | No | Taxonomy (affiliation vocabulary) — used as the filter in Views directory listings |
| **Audience** | No | *(shared)* |
| **Custom Vocab** | No | *(shared)* |
| **Tags** | No | *(shared)* |

### Contact Information fieldset

| Field Label | Required | Notes |
|---|---|---|
| **Email** | No | Email address |
| **Phone** | No | Phone number (free text) |
| **Address** | No | Long text — supports inline HTML |

### Main form (outside fieldsets)

| Field Label | Required | Notes |
|---|---|---|
| **Profile Image** | No | Image from Media Library — used in directory cards and profile pages |
| **Teaser** fieldset | — | Teaser Title, Teaser Text, Teaser Media |
| *(Sidebar)* **CAS Login Required** | No | *(shared)* |
| *(Sidebar)* **Pin to the beginning of list** | No | *(shared)* |
| *(Sidebar)* **External Source** | No | *(shared)* |
| **URL alias** | No | *(shared)* |
| **Metadata** | No | *(shared)* |

**Note on sorting in directory Views:** The Views sort option "Last Name - A-Z" sorts on `field_last_name`. Editors should always populate Last Name for profiles that will appear in directory listings, even if Title is the display name.

---

## Bulk CSV Import and Export

Each Manage Content list (Manage Pages, Posts, Events, Profiles, Resources) has an **Export to CSV** button, and four of them have a **CSV Import** link. Each import form has a sample CSV to download, a 10MB file limit, and a dry-run option that shows what would be created without saving.

| Content type | CSV Import | Notes |
|---|---|---|
| **Page** | No | Export only. |
| **Post** | **Yes, new in v3.0** | Title and Publish Date are required. Imported as drafts unless "Publish imported posts" is checked. Category, Tags, Audience, and Custom Vocab accept only terms that already exist. Teaser images are not imported. Rows whose title and Publish Date match an existing post are skipped by default. |
| **Event** | **Yes, new in v3.0** | Title and Start are required. One date per row, read as Eastern time; recurring events cannot be imported (import the first date, then add the repeat rule). Description keeps headings, links, lists, and tables, but not images, video, or embeds. Taxonomy columns accept only existing terms. Imported events get the "CSV import" event source and the Localist sync never changes them, but Localist does not check for imported copies, so do not import events Localist already has. |
| **Profile** | Yes | |
| **Resource** | Yes | Only Title is required. Imported as drafts. Resource Media cannot be set from a CSV, so rows without an External Source need media attached by hand (the import summary lists them). A file from Export to CSV on Manage Resources can be uploaded as is (v3.0). |

**Export to CSV:** downloads whatever the list currently shows, with its filters and search applied, published and unpublished. Columns include Title, URL, Published, CAS Protected, the type's date column, Tags, Audience, Custom Vocab, and the type's category (Affiliation for Profiles). As of v3.0 the Event and Post exports use the same columns and headers their CSV imports read, and the last row reports how many rows were exported (for example "Export complete: 48 of 50 rows exported"); if that row is missing, the download was cut short.

The **People** page has its own Export to CSV for user accounts (Site Administrators only); see `settings-reference.md`.
