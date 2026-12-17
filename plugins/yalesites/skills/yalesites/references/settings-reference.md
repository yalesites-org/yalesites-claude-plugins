# YaleSites Sitewide Settings Reference

Sitewide settings live in the **Settings** section of the YaleSites admin menu (`/admin/yalesites`), not in the Layout Builder and not on a page's **Manage Settings** form (`/edit`), which only holds settings for that one page. They control the structural, branding, and global behavioral settings that affect the entire site.

Access path: top admin toolbar → **Settings** → **Site Settings**, **Header Settings**, **Footer Settings**, **Theme Settings**, **Search Settings**, or **Dashboard Settings**. All of these require the `yalesites manage settings` permission.

---

## Site Settings (`/admin/yalesites/settings`)

The Site Settings form is split into tabs, one per task.

| Tab | Settings |
|---|---|
| **Site basics** | **Site name** (shown in the browser tab and site header). **Site email**: the From address for automated email, including Pre-Built Form submissions. It must be an address at yale.edu, noreply.yale.edu, or elilists.yale.edu, because the platform cannot deliver mail from any other domain (including other yale.edu subdomains). |
| **Key pages** | **Homepage** (pick a page by title), **Post landing page** (default `/post`), **Events calendar page** (default `/events`), **Access denied page (403)**, **Page not found (404)** |
| **Look and feel** | **Font styles** (see Font Settings below), **Custom Favicon** (gif, png, jpg, or jpeg, at least 180x180), **Fallback teaser image** (used on event and post cards when that item has no teaser image of its own) |
| **Search and analytics** | **Google Site Verification**, and a **Configure Google Tag Manager** button for analytics |
| **Content and tagging** | **Custom Vocabulary Name** (renames the "Custom Vocab" vocabulary for the site) |
| **Advanced** | **CAS Application Name**. Visible only to user 1, so most sites never see this tab |

---

## Theme Settings (Global Theme)

The **Global Theme** ("lever") controls the site-wide color palette. This is distinct from the per-block **Component Theme** ("dial").

| Setting | Description |
|---|---|
| **Global Theme selection** | Choose from available theme variants (mapped to Yale brand palettes defined in design tokens) |
| **Header style** | Controls how the site header renders (e.g., global/local header treatment) |
| **Footer style** | Controls footer layout variant |

**How the theme system works:**
1. Design tokens (from the `tokens` repo / Figma) define color variables
2. The Global Theme maps those tokens to specific named colors (e.g., Yale Blue, New Haven Green)
3. When editing a block in Layout Builder, editors see a color swatch picker showing the color name and hex preview
4. Result: the same color slot looks different on a site with a different Global Theme

Editors cannot create custom themes. Theme variants are maintained by the YaleSites platform team.

**Section Theme (v3.0).** Sections also pick up colors from the Global Theme. In Layout Builder, Configure Section has a **Section Theme** dropdown on One column, Two column (70/30), Two column (30/70), Two column (50/50), and Three column sections, and on a page's Title and Metadata section. It offers **Default - White** plus six colors from the site's palette, each shown as its color name and hex value. Before v3.0 only the 50/50 and three-column sections had it, with five colors, and the default was labeled "Default - no color". Like block colors, the actual colors change if the site's Global Theme changes.

**Header/footer accent lines are global, not per-page.** The accent line under the navigation and the one above the footer are part of the global header/footer, controlled by Header style / Footer style under Global Theme — there is no way to target or recolor them on a per-page basis. This is a distinct setting from the per-block "Theme" color swatch picker in Layout Builder, which does apply per-block/per-page. If someone asks for a per-page accent-line color change, the accurate answer is: not possible per page, only site-wide via Theme Settings. This distinction has caused confusion before when a request used a generic word like "accents" without specifying whether it meant the header/footer lines or a block's color option.

## Font Settings

In Site Settings, on the **Look and feel** tab under **Font styles**, site admins choose the heading font and the numeral style for headings and body text separately. This replaced the single three-option Font Pairing choice in v3.0. Body text is always set in Mallory.

| Setting | Options | Default |
|---|---|---|
| **Heading font** | **Yale New** (Yale's official typeface, recommended for most sites) or **Mallory** | Yale New |
| **Heading numeral style** | **Old-Style Numerals** (numbers vary in height, Yale's brand standard) or **Lining Numerals** (numbers sit at cap height, better for data and tables) | Old-Style Numerals |
| **Body numeral style** | Same two options as above | Old-Style Numerals |

The form shows a live preview of the heading font and of each numeral style.

Font size is not configurable — it is controlled by design tokens and cannot be overridden by editors.

---

## Navigation & Menus

### Main Navigation

The primary site navigation that appears in the header.

| Setting | Description |
|---|---|
| **Menu items** | Add/edit/remove top-level and nested menu links |
| **Hierarchy** | Menus support nested items (parent → child) for dropdowns |
| **Menu link titles** | Short labels display in nav; full titles can be set separately |

**To add a page to the menu:** Go to the page's Manage Settings → Menu settings → check "Provide a menu link" → set parent and weight. Do NOT add pages to menus from the menu admin (Structure → Menus) unless managing links to external URLs.

**To take a page out of the navigation but keep it in its section (v3.0):** on a page that already has a menu link, check **Hide from menu** in Menu settings. The link is disabled rather than deleted, so the page keeps its parent, breadcrumbs, and nested web address, and the Menu settings title reads "Hidden from menu". Unchecking **Provide a menu link** instead deletes the link, which takes the page out of its section and changes its breadcrumbs and web address. On a draft, the menu change goes live only when the draft is published.

### Footer Menu

Separate menu instance for footer links. Managed same as Main Navigation but renders in the footer region.

### Utility Menu

A secondary set of links that appears in the site header (typically for things like "Give", "Directory", or "Intranet").

---

## Header Settings (`/admin/yalesites/header`)

| Setting | Description |
|---|---|
| **Header Variation** | **Basic Nav**, **Mega Nav**, or **Focus Nav** (label was "Header variation" before v3.0) |
| **Site Search** | **Enable search form** (search in the Utility Menu), **Enable All Yale Search** (adds an all-Yale results tab), and Enable CAS search |
| **Navigation Position** | Left, Center, or Right. Not available with Focus Nav |
| **Utility Navigation Dropdown** | **Dropdown button title**; enter a title to turn the drop-button utility menu on, clear it to turn it off |
| **Call to Action** | **Link text** and **Link target** for the header CTA button |
| **Full Screen Homepage Image** | **Homepage header image**, used only with Focus Nav |
| **Logo** | Sites use the Yale University identity or unit-specific lockups. Uploading custom logos must follow Yale brand guidelines and is subject to OPAC review |

---

## Footer Settings (`/admin/yalesites/footer`)

| Setting | Description |
|---|---|
| **Footer Variation** | **Basic** (social icons and Yale branding only) or **Mega** (customizable). Label was "Footer variation" before v3.0 |
| **Social Links** | Social media profile URLs (see Social Links section below) |
| **Footer Logos** | Mega only. One or more logos, each with a URL, plus a **School Logo** and **School Logo URL** |
| **Footer Content** | Mega only. **Text Content** rich text, for example copyright or contact text |
| **Footer Links** | Mega only. **Links Column 1 Heading**, **Links Column 2 Heading**, and two link columns. Every link needs both a URL and a link title, or the form will not save |

---

## Social Links

Configure social media icons/links that appear in the footer.

Supported platforms: Facebook, Instagram, X (formerly Twitter), YouTube, Weibo, LinkedIn, and Bluesky. Each entry takes a URL. Empty fields are hidden; only configured platforms display.

---

## Analytics

| Setting | Description |
|---|---|
| **Google Analytics ID** | UA or GA4 measurement ID. YaleSites supports adding the site's own GA property. Yale's central analytics may also be applied platform-wide |
| **Google Tag Manager** | GTM container ID if the site uses a tag manager instead of/in addition to direct GA |
| **Other analytics** | Depending on module configuration, other tracking pixels may be configurable |

**Note:** Adding unauthorized tracking scripts outside of these settings is not possible for editors (no custom JS injection). All analytics must go through these fields.

---

## Accessibility Settings

| Setting | Description |
|---|---|
| **Editoria11y** | Built-in accessibility checker (by Princeton). Runs after page saves; highlights issues for content editors. Configured platform-wide; individual site settings may expose suppress/ignore controls for specific rules |
| **Skip navigation** | Configured at the theme level; skip links are part of the base templates |

---

## Access & Permissions

| Setting | Description |
|---|---|
| **Site visibility** | Whether the site is publicly accessible or restricted (password protected / Yale login required). Configured via `ys_node_access` module |
| **CAS protection, per item** | The **CAS Login Required** checkbox on each item's Manage Settings form. As of v3.0, the Manage Pages, Posts, Events, Profiles, and Resources lists also have **CAS protect** and **Remove CAS protection** bulk actions. CAS protect shows the same warning as the page form and lists the selected items before anything changes; Remove CAS protection runs right away. A Contributor cannot change CAS protection on published content |
| **CAS authentication** | Login via Yale NetID using CAS. Enabled platform-wide. Login path: append `/cas` to any site URL |
| **User roles** | Site Administrator, Editor, and Contributor (see `user-roles-reference.md`). Managed at People in the top admin toolbar |

### Default User Roles

| Role | Capabilities |
|---|---|
| **Site Administrator** | Full site access: content, layout, site settings, and people (add users, assign roles, export the People list) |
| **Editor** | Create, edit, publish, and delete content, manage menus; cannot change site settings or manage people |
| **Contributor** | Create and edit content as drafts; cannot publish, delete content, or manage people |

Roles are assigned per-user in the People admin, which only Site Administrators (and platform admins) can open as of v3.0.

### People page (`/admin/people`)

- **Export to CSV** (v3.0): a button next to **Add NetId user(s)** downloads the accounts matching the current filters, with NetID, Name, Status, Roles, Member since, and Last access columns. Site Administrators and platform admins only.
- **CAS usernames are saved in lowercase** (v3.0). Accounts added through Add user or Bulk Add CAS Users are stored lowercase, and existing CAS usernames were lowercased on deploy.

---

## Content Settings

| Setting | Description |
|---|---|
| **Default front page** | Path to the node or view used as the homepage |
| **403/404 pages** | Custom pages for access denied / not found errors |
| **Comment settings** | YaleSites disables comments by default on all content types |
| **Revision settings** | Content revisions are enabled; node edit history is retained |
| **Image upload limit** | 20 MB platform-wide as of v2.26, with editor-facing help text pointing at compressing large photos |

---

## Dashboard (`/admin/yalesites/dashboard`)

Rebuilt in v2.26. The editor landing page for a site, in an accessible two-column responsive layout.

| Panel | Description |
|---|---|
| **Announcements** | Platform-wide notices published by Yale, shown across all YaleSites |
| **Latest Edits** | Recently changed content |
| **Recent Drafts** | Unpublished drafts, scoped to what the current user may see |
| **Site Editors** | Who has editorial access to this site |
| **Resources** | Existing panel, links to help and documentation |
| **Platform Version** | Existing panel, the YaleSites version this site runs |

Each panel respects the current user's access, so two editors on the same site can see different Recent Drafts. An unread announcement adds a badge to the Dashboard item in the admin menu.

**Dashboard Settings** lives separately at `/admin/yalesites/dashboard-settings` and requires the `yalesites manage settings` permission.

---

## Search Settings

Controls how site search filtering behaves.

**Renamed in v2.26** from "Views Settings". The label changed for clarity; behavior did not change. Editors who learned the old name will not find it under Views Settings any more.

---

## URL & Path Settings

| Setting | Description |
|---|---|
| **URL aliases** | Friendly paths for nodes (e.g., `/about` instead of `/node/42`). Configured per-node in Manage Settings |
| **Pathauto patterns** | Automatic URL generation based on content type and title (e.g., `/news/[node:title]`). Configured platform-wide |
| **Redirect management** | 301/302 redirects managed via the Redirect module; accessible to Admins and Site Builders |

---

## Alert Banner (`ys_alert`)

A sitewide alert bar that appears at the top of every page — used for urgent announcements.

| Setting | Description |
|---|---|
| **Alert text** | The message displayed in the alert bar |
| **Alert type** | Severity level (informational, warning, urgent) which affects color treatment |
| **Dismissible** | Whether visitors can close/dismiss the alert |
| **Active / Inactive** | Toggle to show or hide the alert without deleting the content |

---

## CAS / Authentication Settings

Yale CAS (Central Authentication Service) integration is handled by the `ys_core` and related modules.

- **Login URL:** Append `/cas` to the site URL (e.g., `https://mysite.yale.edu/cas`)
- **NetID required:** All editor/admin access requires a valid Yale NetID
- **External collaborators:** Cannot use CAS; require a Yale guest account or alternative access method
- **Auto-assign roles:** CAS login can auto-assign roles based on NetID attributes (configurable by platform admins)

---

## AI Integration (`ys_ai` — Ask Beacon)

The `ys_ai` module integrates with Yale's Ask Beacon AI assistant.

| Setting | Description |
|---|---|
| **Enable Ask Beacon** | Toggle the AI chatbot on/off for the site |
| **Placement** | Typically a floating button/widget; placement configured in module settings |

This is a platform-managed integration — sites can opt in but cannot customize the underlying AI model or responses.

---

## ServiceNow Integration (`ys_servicenow`)

Connects site forms or contact mechanisms to Yale's ServiceNow instance.

| Setting | Description |
|---|---|
| **ServiceNow endpoint** | API endpoint configuration (managed by platform admins) |
| **Form mapping** | Which site forms route to which ServiceNow queues |

This is typically configured during site setup, not by editors day-to-day.

---

## Localist Integration (`ys_localist`)

Syncs events from Yale's Localist events platform into Drupal Event nodes.

| Setting | Description |
|---|---|
| **Localist endpoint** | The Localist calendar API URL to pull events from |
| **Sync frequency** | How often the module pulls updates from Localist |
| **Group/filter** | Which Localist groups or calendars to import |

Synced events become standard Drupal Event nodes and can be used in Views like any other content.

---

## Starterkit (`ys_starterkit`)

Used during site provisioning to scaffold a new site with default content, menus, layouts, and configuration. Not used after initial site setup.
