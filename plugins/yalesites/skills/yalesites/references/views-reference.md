# YaleSites Views Reference

Views is the most complex and powerful feature on the YaleSites platform. It dynamically queries and displays CMS content — posts, events, people, etc. — based on filters, sorts, and display configurations you set up. Understanding Views is essential for building dynamic content listings like news feeds, event calendars, staff directories, and resource libraries.

---

## How Views Works on YaleSites

**Critical difference from standard Drupal:** On YaleSites, Site Administrators do not have access to the "Structure → Views" admin screen in the top toolbar. All Views configuration happens **within the Layout Builder block form**.

The workflow is:
1. Go to the page in Layout Builder ("Edit Layout and Content")
2. Click "+" to add a block
3. Under **Dynamic Content**, select **Views** (one entry covers every content type since v3.0)
4. Answer **I Want To Show** (content type) and **As** (design), then click **Continue**
5. Configure tags, sorting, pinned items, result content, visitor filters, and display options on the block form's tabs
6. Save the block and the layout

This means Views is more accessible than in standard Drupal — editors configure it through a guided block form rather than the full Views admin UI. The tradeoff is that the options available are those surfaced by the YaleSites platform team through that form.

---

## What Views Is

Views is a core Drupal module that lets you build database queries through a UI and display the results as blocks or feeds. Think of it as a configurable content query builder with templated output.

**What you configure:**
- **What content to show** (content type, taxonomy terms, date range, author, etc.)
- **How to sort it** (newest first, alphabetically, by event date, etc.)
- **How to display it** (card grid, list, table, teaser)
- **Whether users can filter it** (exposed filters like a search box or dropdown)

---

## The Views Block (`ys_views_basic`)

Since v3.0, one module, `ys_views_basic`, serves every Views block content type: Posts, Events, Pages, Profiles, and Resources. Resources used to have their own block (`ys_views_content_resources`); v3.0 folded them into the same Views block and removed the old Resources block from the block picker. Existing Resources blocks were moved onto the new block types automatically. The old module still exists in code but editors no longer see it.

Under the hood each (content type, design) pair is its own block type (for example `post_card`, `event_list_item`, `profile_condensed`, `resource_portrait_grid`), 16 in all. Editors never pick those directly. They pick one **Views** entry and answer two questions.

The **Event Calendar** block is separate. It is not part of the Views step and keeps its own form.

---

### Step 1: Add the block and answer two questions

In Layout Builder, click **Add block**, open **Dynamic Content**, and select **Views**. A short step asks:

- **I Want To Show**: the content type
- **As**: the design

Then click **Continue** to open the block form.

| I Want To Show | As (design options) |
|---|---|
| **Posts** | Card Grid, List, Condensed |
| **Events** | Card Grid, List, Condensed |
| **Pages** | Card Grid, List, Condensed |
| **Profiles** | Card Grid, List, Condensed |
| **Resources** | Card Grid, Portrait Grid, List, Condensed |

**Region-aware options:** the step only offers designs that can go in the region you clicked. List is allowed in full-width sections and the wide (70%) column only. It is not offered in the 30% sidebar or in 50/50 or 33/33/33 columns. Card Grid, Portrait Grid, and Condensed go anywhere.

**Removed in v3.0:** the Profiles **Directory Grid** design. Existing directory blocks became Profiles Card Grid blocks with **Small** cards and Department, Email, and Phone turned on, which reproduces the old look. Design names also lost their content-type prefix ("Post Card Grid" is now "Card Grid").

---

### Step 2: The block form tabs

The block form has four tabs, in this order (v3.0 order):

1. **General**
2. **Tags, sorting & pinned**
3. **Results & filters**
4. **Display options**

The tabs work as accessible tabs: arrow keys move between them, and on/off options are announced as switches.

#### General

- Heading for the block
- **Header links** (up to three optional links, collapsed by default; not on Resources Views blocks)
- **Reusable Block** toggle and **Reusable Block title**

#### Tags, sorting & pinned

**Tag filters** (hidden from visitors, always applied):
- **Only show content tagged** with an **Any / All** switch ("Show content tagged with Any/All of these")
- **Hide content tagged** with its own **Any / All** switch. With All, only items that carry every chosen tag are hidden. With Any, items with any chosen tag are hidden. Older blocks keep hiding on Any.
- The Any/All switch turns on once two or more tags are picked.

**Sort by** (content-type specific):

| Content Type | Sort Options |
|---|---|
| Posts | Publish Date - newer first / Publish Date - older first |
| Events | Event Date - soonest first (default) / Event Date - latest first |
| Pages | Title - A-Z / Title - Z-A |
| Profiles | Last Name - A-Z / Last Name - Z-A |
| Resources | Published Date - newer first / Published Date - older first |

Events with the same start date list by title A to Z, so the order stays fixed across page loads and pager pages.

**Pinned items:**
- **Highlight pinned items**: shows a small label on each pinned item in this block.
- **Pinned-item label**: the label text. Defaults to "Pinned".
- Editors pin an item in its Manage Settings under Publishing Settings ("Pin to the beginning of list").
- For Posts, Pages, Profiles, and Resources, pinned items always come first, whether or not Highlight pinned items is checked. This is intended behavior.
- For Events, a pinned event comes first only when Highlight pinned items is checked. Otherwise events follow date order.
- Several pinned items follow the Sort by setting among themselves.

#### Results & filters

**Result content** (what shows on each result; does not change which content is pulled in):
- **Show Categories** (Profiles: **Show Affiliations**; Resources: **Show Category**)
- **Show Tags** (not on Resources Condensed)
- **Show thumbnail image** (Card Grid and List only; Resources call it **Show Teaser Image**)
- *Posts:* **Post options**: Show post teaser lead-in
- *Events:* **Event options**: Hide Add to Calendar link
- *Profiles (Card Grid and List only):* **People options**: Show Department, Show Email, Show Phone, Show Pronouns
- *Resources (not Condensed):* **Resource options**: Show Teaser Text, Show Discipline, Show Journal/Publication Name, Show Journal/Publication Issue, Show Authors, Show Publish Date

When adding a new block in the Add block dialog, an example preview card shows beside these options and updates as you change them. It does not show in the narrow side panel.

**Filters for visitors** (controls visitors use on the published page):
- **Show Search**
- **Show Category** (Profiles: **Show Affiliation**; Resources: **Show Category Filter**)
- **Show [custom vocabulary name]**
- **Show Audience**
- *Posts:* **Show Year**
- *Events:* **Show Event Type**
- *Resources:* **Show Year**, **Show Academic Year**, **Show Discipline**, **Show Areas of Study**, **Show Geographic Areas**

Filter settings:
- **Category Filter Label**: custom label for the category filter (default "Category")
- **Limit choices to**: pick a parent term so the category dropdown only offers its child terms. This does not hide any content from the list.
- **Filter by [custom vocabulary] Parent Term**: same idea for the custom vocabulary filter
- Terms the block hides with "Hide content tagged" are left out of visitor dropdowns automatically, since picking one would always return nothing.

**Keyword search** (when Show Search is on):
- Posts, Events, Pages, Profiles: **Which content fields are included in keyword search?**
  - **Fields shown in results** (default): searches the fields the block currently displays.
  - **All searchable fields**: also searches relevant fields that are not displayed. Shows a "Search hidden content" warning, because results may not show the matching text. Recommended off unless needed.
  - An **Included in search** list shows which fields are searched. The scope choice only appears when the two scopes would differ for that content type.
- Posts and Events search also matches category names. Tags (and, for Profiles, affiliations) are not searched.
- Resources: **Search Fields** checkboxes (Title, Teaser Text, Teaser Title, Journal/Publication Name, Authors). At least one is required. Authors matches profile authors and non-affiliated author names.

#### Display options

- *Events:* **Event Time Period**: Future Events (default), Past Events, All Events. Sits at the top of this tab.
- **How many items to show**: Display all items / Limit to / Pagination after
- **Items** (or **Items per Page** with pagination). Default 10.
- **Skip the first results**: hide the first N matching results
- **Card size**: Large (default) or Small. Card Grid of Posts, Events, Pages, and Profiles only (not Resources). Sets how big each card is, not a fixed count per row; the region the block sits in decides how many fit.
- **Include the current page**: when the block is on a content page, include that page in the results instead of excluding it

---

### Behavior notes (v3.0)

- **Several Views blocks on one page** each keep their own settings, filters, and pager. Paging or filtering one block does not change another.
- **Filters and pagers update without a full page reload** (AJAX), and clicking a pager link no longer jumps the reader to the top of the block.
- **Future-dated posts** stay out of Views until their Publish Date, pinned posts included. The post page itself is live once published. Since v3.0 the Publish Date field has help text explaining this, and saving a published post with a future date shows a status message: "This post is published, but it will not appear in Views until its Publish Date, [date]."
- **Reusable Views blocks:** a Views block saved with **Reusable Block** on shows under **Add block > Reusable blocks**, for all five content types. In that list, Profiles blocks show as "People" (for example "People - Card Grid View").
- **Migrated blocks:** older Post Feed, Calendar List, Directory, and earlier View blocks were converted to the new Views block types automatically. Migrated Post Feed and Calendar List blocks keep showing no pictures, as before.

---

## Anatomy of a View

Every View has these key parts:

### Display
A View can have multiple displays — each is a separate output:
- **Page display:** Creates its own URL (e.g., `/news`)
- **Block display:** Can be placed in Layout Builder as a block
- **Attachment display:** Attaches to another display (e.g., a filter panel attaches to a list)

Each display can have different settings for format, fields, filters, and sort.

### Format (View Style)
How results are rendered:
- **Unformatted list** — raw output, styled by Twig templates
- **Grid** — card grid layout
- **Table** — tabular data
- **HTML list** — `<ul>/<ol>` list

On YaleSites, the display format connects to the component library's card and collection templates.

### Fields vs. Content
- **Fields** mode shows specific fields from each node (title, date, image)
- **Content** (rendered entity) mode renders the full node teaser or view mode

For card-style listings, YaleSites typically uses rendered content (the node's "card" view mode).

### Filters
Criteria that restrict which content appears. Two types:
- **Administrative filters** — hidden from users, always applied (e.g., "content type = Post", "status = published")
- **Exposed filters** — turned into a UI element that site visitors can interact with (dropdowns, search boxes, checkboxes)

Common administrative filter patterns:
```
Content type = Post (or Event, or Person)
Published = Yes
```

Common exposed filter patterns:
```
Taxonomy term (Category, Tags, Audience) = user-selectable dropdown
Date (for Events) = date range picker
Full-text search = search box
```

### Sort Criteria
Determines the order results appear:
- Post date (descending) — newest first
- Title (ascending) — A to Z
- Event start date (ascending) — upcoming first
- Sticky/Featured (descending) — pinned content first, then by date

Multiple sort criteria can be stacked — e.g., "sticky first, then newest."

**On YaleSites Views blocks:** pinned (sticky) items always come first for Posts, Pages, Profiles, and Resources. Events only put pinned items first when **Highlight pinned items** is checked. See the Tags, sorting & pinned tab above.

### Pager
Controls how many results show and whether there's pagination:
- **Display a specified number of items** — show exactly N (no pagination)
- **Paged output** — standard pagination (Next/Prev links)
- **Infinite scroll / Load more** — if configured via module
- **Mini pager** — compact page number display

**On YaleSites Views blocks** the choices are **Display all items**, **Limit to**, and **Pagination after** (full pager). Pager links load the next page in place (AJAX) without scrolling the reader to the top, and each block on a page pages on its own.

---

## Common Views Patterns on YaleSites

### Recent News Block

**Used for:** Homepage news teaser, department news sidebar

**In the Layout Builder block form:**
- I Want To Show: **Posts**
- As: **Card Grid** (List is not offered in a 30% sidebar; use Card Grid or Condensed there)
- Sort: **Publish Date - newer first**
- How many items to show: **Limit to** 3 or 6

### Upcoming Events Listing

**Used for:** Events page, homepage events section

**In the Layout Builder block form:**
- I Want To Show: **Events**
- As: **Card Grid** or **List**
- Sort: **Event Date - soonest first** (the default for new Events blocks since v3.0)
- Event Time Period: **Future Events** (default, on the Display options tab)
- Optionally turn on **Show Category** or **Show Event Type** for visitor filtering

**Note:** The `ys_localist` module can sync external Localist events into Drupal Event nodes, which then appear in the Events View automatically.

### Staff / Profiles Directory

**Used for:** People, faculty, and staff listing pages

**In the Layout Builder block form:**
- I Want To Show: **Profiles**
- As: **Card Grid**, **List**, or **Condensed**. Directory Grid was removed in v3.0. For a directory look, use Card Grid with **Card size** Small and turn on Show Department, Show Email, and Show Phone under People options.
- Sort: **Last Name - A-Z**
- Optionally turn on **Show Affiliation** (not "Category". For Profiles, the filter is called Affiliation and uses the `affiliation` taxonomy vocabulary)

### Resource Library

**Used for:** Publications, reports, tools — any tagged document library

**In the Layout Builder block form (same Views block as other types since v3.0):**
- I Want To Show: **Resources**
- As: **Card Grid**, **Portrait Grid**, **List**, or **Condensed**
- Sort: **Published Date - newer first**
- Optionally turn on Search (pick its **Search Fields**), Category, Audience, Custom Vocabulary, Year, Academic Year, Discipline, Areas of Study, and/or Geographic Areas filters

---

## Taxonomy and Views

Taxonomy is the primary way to filter Views. The relationship is:
1. Create vocabulary (e.g., "Category") in Structure → Taxonomy
2. Add a taxonomy field to your content type (e.g., "Category" field on Post)
3. Tag your content with terms
4. In Views, add a filter for that taxonomy field
5. Optionally expose it so users can filter by category

**Best practice:** Plan your taxonomy vocabulary structure before building Views. Changing taxonomy structures mid-site is disruptive to existing Views filters and any hardcoded term IDs.

---

## Exposed Filters

Exposed filters turn View filters into user-facing controls. In YaleSites:

- **Dropdown select** — most common for taxonomy; user picks one term
- **Checkboxes** — allows multi-select (good for "show me posts tagged X or Y")
- **Text search** — full-text search of specified fields
- **Date picker** — for Events, filter by a date range

**Exposed filter form placement:** By default, Drupal renders exposed filters above the results. On YaleSites, the placement is templated — typically above the content grid. The form submits with a page reload (standard Drupal) unless AJAX is enabled.

**AJAX mode:** When enabled, filters update results without a full page reload. All Views block types (Posts, Events, Pages, Profiles, Resources) have AJAX on. Since v3.0, filtering one Views block no longer carries its filter values into another Views block on the same page, and a block's own selections can be cleared.

**Event Calendar auto-refresh (bespoke, not standard Views AJAX):** The Event Calendar block's `/events-calendar` display auto-refreshes on search-as-you-type (debounced ~500ms, needs 3+ characters) and on month-navigation clicks. This is implemented via a bespoke JS + custom `/events-calendar` AJAX controller, not the standard Views exposed-filter AJAX pipeline the other view blocks use — don't assume taxonomy/select-filter behavior confirmed on other displays automatically carries over here without checking.

**Accessibility note (WCAG 3.2.2 On Input):** Any filter that submits or updates results automatically when someone changes a select/dropdown — without a separate submit action — is exactly the scenario WCAG 3.2.2 exists for, and is a Level A violation unless users get advance notice of that behavior. When scoping auto-submit or "remove the Apply button" changes to any filter UI (standard Views AJAX or the bespoke Event Calendar controller), acceptance criteria should include: advance notice near the filters that changing a selection updates results, `aria-live` announcement of the new result count, and no unexpected focus jumps.

---

## Views and Layout Builder Integration

A Views block display can be placed in the Layout Builder like any other block:

1. In Layout Builder, click "+"
2. Under **Dynamic Content**, select **Views**
3. Answer **I Want To Show** and **As**, then click **Continue**
4. Configure the block form

**Per-placement settings:** each YaleSites Views block stores its own settings (tags, sort, filters, display options), so a "Posts tagged A" block and a "Posts tagged B" block are just two Views blocks with different tag filters. Each renders in isolation, so several Views blocks on one page do not affect each other. Standard Drupal Views block displays placed from Structure → Views do not work this way; their filters are global to the display.

---

## Contextual Filters

Contextual filters (called "arguments" in older Drupal) allow a View to pull its filter value from context — the URL, the current node's field values, or a relationship — rather than a hardcoded value.

**Example:** A "Related Posts" block that automatically shows posts sharing the same category as the current page:
- Contextual filter: Taxonomy term ID from the current node's Category field
- This single View display can serve every page without per-page configuration

Contextual filters are advanced Drupal configuration and typically require a developer or experienced site builder.

---

## Relationships

Relationships in Views allow you to join data from related entities. For example:
- Show a Person node's name alongside the Department taxonomy term it belongs to
- Show an Event node with its Location reference's address field

Adding relationships increases query complexity. Use sparingly on large datasets.

---

## Performance Considerations

Views can be slow if misconfigured on large datasets:

- **Avoid exposed full-text search on large databases** — use a dedicated search module instead
- **Cache Views output** where possible (Drupal's render cache + Views result cache)
- **Limit the number of exposed filters** — each adds a query condition
- **Use indexed taxonomy fields** — Drupal automatically indexes these for efficient filtering
- **Pager instead of "all items"** — never display an unlimited number of results

---

## Common Editor Mistakes with Views

1. **Expecting a Views block to auto-update when content is added:** It will, but cached pages may not reflect changes immediately. Clear caches or check cache max-age settings.

2. **Confusing Views pages with Drupal pages/nodes:** A Views page has its own URL but is not a node. It won't appear in the Content admin list. Manage it at Structure → Views.

3. **Setting a "Show all items" pager on a large content set:** This can result in hundreds of cards rendered at once, killing page performance. Set a reasonable pager limit.

4. **Using the wrong display for a Layout Builder placement:** Only Block displays can be placed in Layout Builder. Page displays cannot.

5. **Not setting the Published filter:** Without it, unpublished drafts will appear in the listing. Always add `Published = Yes` as an administrative filter.

---

## Manage Content Admin Views

Separate from the Views *blocks* editors place in the Layout Builder, each content type has a Manage screen under `/admin/content/manage-*` (Pages, Posts, Events, Profiles, Resources). Two v2.26 changes apply to all five.

**CAS Protected column and filters.** Every Manage view now shows a CAS Protected column beside Published, and exposes filters for Tags, Audience, Custom Vocab, and that type's own category field. This makes login-restricted content auditable without opening each item.

**Export to CSV.** Each Manage screen has an Export to CSV action at `/admin/content/manage-<type>/export`, requiring the `yalesites manage settings` permission. **The export honours the filters applied on screen**, so it exports the filtered set, not the whole content type.

Column order:

| Position | Column |
|---|---|
| 1 | Title |
| 2 | Date column, Events only (Dates) and Resources only (Resource Publication Date) |
| 3 | URL |
| 4 | Published |
| 5 | CAS Protected |
| 6 | Tags, Audience, Custom Vocab |
| 7 | Type-specific: Category (Page, Post), Event Category, Resource Category, Affiliation (Profile) |

**Future-dated Posts (v2.26 fix):** Posts with a publish date in the future no longer appear in Post feeds or View blocks before that date. Posts dated today still show. Events are unaffected by this change. Since v3.0 the Publish Date field explains this and saving a published post with a future date shows a status message (see Behavior notes above).

**CSV Import (v3.0) ⚠️:** Manage Posts and Manage Events gained a **CSV Import** button (with preview and a sample CSV), importing as drafts. The Posts export gained a Publish Date column after Title, and the Events export gained Start, End, and event content columns, so the column table above is not exact for those two types. Source: PR descriptions, not checked against the export config.

---

## Views Configuration Path on YaleSites

All Views configuration for site editors and administrators happens in the Layout Builder:

1. Navigate to a page and click "Edit Layout and Content" in the second toolbar
2. Click "+" to add a block
3. Under **Dynamic Content**, select **Views**, answer **I Want To Show** and **As**, and click **Continue**
4. Configure the View's options on the block form tabs (General; Tags, sorting & pinned; Results & filters; Display options)
5. Save the block and the layout

**Platform administrators** (Drupal super-admins, not typical site admins) do have access to the standard Views admin at Structure → Views for platform-level maintenance. But this is not the configuration path for editors or typical site builders on YaleSites.
