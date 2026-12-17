# YaleSites User Roles & Editorial Workflow Reference

Source: https://yalesites.yale.edu/editorial-workflow

---

## The Three User Roles

YaleSites has three user roles. Users who were already on the platform before these roles were introduced remain **Site Administrators**.

### Site Administrator
Full control over the site — content, layout, configuration, and users.

### Editor
Can create, edit, publish, and delete content. Cannot assign roles, manage people, or change site-wide settings. As of v3.0, Editors can no longer open the People page or other users' account forms.

### Contributor
Can create and edit content but **cannot publish or delete it**. When a Contributor edits already-published content, an unpublished draft is created that must be approved and published by an Editor or Site Administrator. As of v3.0, Contributors can no longer delete content or open the People page, and the bulk Publish and Unpublish actions on the content list refuse their selections. Contributors can still add and remove blocks in Layout Builder.

---

## Permissions by Role

| Task | Site Administrator | Editor | Contributor |
|---|---|---|---|
| Assign roles | ✓ | | |
| Open People, add users, edit other users' accounts | ✓ | | |
| Export the People list to CSV | ✓ | | |
| Publish pages | ✓ | ✓ | |
| Edit pages | ✓ | ✓ | ✓ |
| Create new draft | ✓ | ✓ | ✓ |
| View any unpublished content | ✓ | ✓ | ✓ |
| View latest version | ✓ | ✓ | ✓ |
| Restore pages | ✓ | ✓ | |
| Restore to draft | ✓ | ✓ | |
| Delete pages | ✓ | ✓ | |

**To change a user's role:** Top toolbar → People → Edit (for the user) → update their role.

**Changed in v3.0:** before v3.0, Editors and Contributors held the Drupal `administer users` permission, so they could open People and edit any account, including administrators', and Contributors could delete content. Both were removed so the roles match this table. Every user can still edit their own account.

---

## Content Moderation States

| State | Visible to public? | Notes |
|---|---|---|
| **Draft** | No | Default state for all new content and new revisions |
| **Published** | Yes | Content is live on the site |
| **Archived** | No | Content is hidden but preserved — recommended over deleting |

---

## Moderation Controls Sidebar

On unpublished content, a sidebar appears (access via the "Tasks: Draft" button in the second toolbar). Available options depend on role:

- **View Live Content** — if the page has a published version, view it
- **Edit the Draft** — go to Manage Settings to edit
- **Delete the Draft**: remove the draft (Editors and Admins only; Contributors lost content delete in v3.0)
- **Publish this Draft** — make the draft live (Editors and Admins only)
- **Add a Log Message** — annotate the revision history
- **Show Revisions** — view the full revision history
- **Layout Builder** — edit the draft's layout and content
- **Clone this Draft** — create a copy of the draft

---

## Dashboard Visibility (v2.26)

The rebuilt Dashboard at `/admin/yalesites/dashboard` is access-aware rather than showing the same thing to everyone. **Recent Drafts only lists drafts the current user is allowed to see**, so two editors on the same site can see different panels. Don't treat the Dashboard as an authoritative list of everything in flight on a site when advising an editor, and don't assume an editor sees what a Site Administrator sees.

Announcements on the Dashboard are published by Yale platform administrators and appear across all YaleSites. Site Administrators cannot publish them for their own site. `Dashboard Settings` at `/admin/yalesites/dashboard-settings` requires the `yalesites manage settings` permission.

---

## Practical Implications for Common Scenarios

**"Why can't I see the Publish button?"**
The user is likely a Contributor. They can save drafts but cannot publish. An Editor or Administrator must publish on their behalf.

**"I edited a published page and now it looks unpublished."**
When a Contributor edits a published page, a new draft is created — the published version is still live. An Editor or Admin needs to review and publish it.

**"How do I add someone to my site?"**
Top toolbar → People → Add user (or **Add NetId user(s)**). Then set their role. Only Site Administrators can open People and assign roles. NetIDs are saved in lowercase as of v3.0, whatever case you type.

**"I'm an Editor and I get Access denied on People."**
Expected as of v3.0. Only Site Administrators can open People, add users, or edit other users' accounts. Ask a Site Administrator.

**"Where did Delete go?"** (Contributor)
Contributors cannot delete content as of v3.0, and the Archive transition has never been available to them. Ask an Editor or Site Administrator to delete or archive it.

**"My page is archived — can I get it back?"**
Yes. Go to the content list (Content in the top toolbar), find the archived item, and change its moderation state back to Draft or Published.
