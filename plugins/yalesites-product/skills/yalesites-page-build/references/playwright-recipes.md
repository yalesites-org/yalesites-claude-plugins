# Playwright recipes for yalesites.yale.edu

Each recipe below is the body of an `async page => { ... }` function for `"$RUN/pw" run-code`. Never type a recipe inline in a double-quoted shell string. The recipes use backticks, `${nid}` template literals, and `[name="..."]` selectors, and the shell would run the backticks, blank out `${nid}`, and end the string at the first inner `"`.

Instead, keep the values in a JSON file and the body in a file written with a quoted heredoc, then assemble them. `run-code` has no `require`, so this is also how HTML gets in. Run the whole block as one Bash call. The Bash tool does not keep variables or shell functions between calls, so start every call with the same `RUN=...` line from SKILL.md Step 2. Without it, `$RUN` is empty and the paths below turn into `/vars.json`, `/step.js`, and `/pw`:

```bash
RUN=~/.claude/yalesites/page-build/runs/<slug>-<YYYY-MM-DD>   # same value as Step 2
python3 -c 'import json; json.dump({"nid": 559, "HTML": open("block.html").read().strip()}, open("'"$RUN"'/vars.json", "w"))'
cat > "$RUN/step.js" <<'JS'
// recipe body goes here, unchanged
JS
code() { python3 -c 'import json,sys; v=json.load(open(sys.argv[1])); print("async page => {\n" + "".join("const %s = %s;\n" % (k, json.dumps(x)) for k, x in v.items()) + open(sys.argv[2]).read() + "}")' "$1" "$2"; }
"$RUN/pw" run-code "$(code "$RUN/vars.json" "$RUN/step.js")"
```

Every name a recipe uses in capitals or as `nid` / `uuid` (`HTML`, `WEIGHTS`, `FIELD`, `OLD`, `NEW`) goes in `vars.json`. The shell does not re-expand the output of `$(...)`, so nothing in the body or the values is touched.

Things learned the hard way:

- Prefer `page.locator('[name="..."]')` and `getByRole` over snapshot refs. Drupal form rebuilds invalidate refs.
- After a submit, wait with `page.waitForURL(u => String(u).includes('/node/<nid>/layout'))`. A plain click with no wait can return before the save, or never submit at all.
- A `waitForURL` timeout does not always mean failure. The Move form redirected somewhere unexpected but still saved. Re-read the layout before retrying anything.

## Set a CKEditor 5 field

```js
await page.waitForSelector('.ck-editor__editable');
await page.evaluate(h => document.querySelector('.ck-editor__editable').ckeditorInstance.setData(h), HTML);
```

When a form has more than one editor (Quote Callout has two), find the editor next to its textarea:

```js
await page.evaluate(([name, html]) => {
  const ta = document.querySelector(`[name="${name}"]`);
  const ed = (ta.closest('.form-item') || ta.parentElement.parentElement).querySelector('.ck-editor__editable');
  ed.ckeditorInstance.setData(html);
}, ['settings[block_form][field_caption][0][value]', HTML]);
```

The Text block editor keeps `<h2>`, `<table>` (it adds `class="table"`), lists, links, and `<strong>`. Test anything unusual with `setData` then `getData` before relying on it.

## Add an inline block

```js
await page.goto(`https://yalesites.yale.edu/layout_builder/add/block/overrides/node.${nid}/2/content/inline_block%3Atext`);
await page.waitForSelector('.ck-editor__editable');
await page.fill('[name="settings[label]"]', 'Short admin label');
await page.evaluate(h => document.querySelector('.ck-editor__editable').ckeditorInstance.setData(h), HTML);
if (await page.locator('[name=reusable]').isChecked()) await page.locator('[name=reusable]').uncheck();
await Promise.all([
  page.waitForURL(u => String(u).includes(`/node/${nid}/layout`), {timeout: 45000}),
  page.getByRole('button', {name: 'Add block', exact: true}).first().click(),
]);
```

Machine names seen in the picker: `text`, `accordion`, `divider`, `inline_message`, `pull_quote` (Quote), `quote_callout`, `tabs`, `wrapped_text_callout`, `callout`, `custom_cards`, `quick_links`, `link_grid`, `button_link`, `cta_banner` (Action Banner), `grand_hero`, `content_spotlight` (Spotlight - Landscape). Since v3.0 the picker shows one **Views** tile (Dynamic Content) instead of per-type listing tiles: it opens an I Want To Show / As step and then the form for one of 16 Views block types. A script can skip that step by going straight to the add-block URL for the bundle, `inline_block%3A<bundle>`, where the bundle is `post_card`, `post_list_item`, `post_condensed`, and the same three for `event`, `page`, `profile` and `resource`, plus `resource_portrait_grid`. The old `view`, `resource_view` and `post_list` tiles are gone. The edit form uses **Update** instead of **Add block**.

## Block form fields

| Block | Fields (`settings[block_form][...]`) |
|---|---|
| Text | `field_text` (editor), `field_style_variation` (default / emphasized), `field_padding_options` (default **no_padding**) |
| Quote Callout | `field_text` (Quote), `field_caption` (Attribution), `field_style_alignment`, `field_style_variation` (bar / quote), `field_style_color` (one to six), `field_padding_options`, optional media |
| Divider | `field_style_position` (left), `field_style_width` (100%), `field_padding_options` (default) |
| Views blocks (`post_card` and the rest) | `field_heading` (**View Heading**, use it instead of a separate Text heading), `field_heading_links` (**Header links**, shown above the results; not on the Resources bundles `resource_card`, `resource_list_item`, `resource_condensed` and `resource_portrait_grid`), then the `group_user_selection` fields below |

Padding option values: `default`, `no_top`, `no_bottom`, `no_padding`.

## Configure a Views block

Add it by bundle (for example `inline_block%3Apost_card`), since the content type and display are fixed by the bundle in v3.0. The block saves from the form fields; Params is a hidden field that `massageFormValues()` rebuilds on submit.

```js
const P = 'settings[block_form][group_user_selection]';
await page.fill('[name="settings[block_form][field_heading][0][value]"]', 'All spotlight stories');
await page.evaluate(P => {
  const pick = (n, vals) => { const s = document.querySelector(`[name="${n}"]`);
    [...s.options].forEach(o => o.selected = vals.includes(o.value));
    s.dispatchEvent(new Event('change', {bubbles: true})); };
  pick(P + '[filter_and_sort][terms_include][]', ['85']);   // Spotlight Site (Tags)
  pick(P + '[filter_and_sort][terms_exclude][]', ['21']);   // Release Notes (Tags)
  const d = document.querySelector(`[name="${P}[options][display]"]`); d.value = 'all';
}, P);
```

Look up term IDs from the include select's options (`"<id>=<name> (<vocabulary>)"`) rather than trusting the ones above. The content type and display come from the bundle you added. The other defaults include Show Teaser Image on and **Can have any term**. After saving, read the card headings in `.ys-view` on the layout page and check the count against what you expected.

## Move a block

The Move form has a weight select for every block in the region. Set the new block's weight, then bump everything that should come after it:

```js
await page.goto(`https://yalesites.yale.edu/layout_builder/move/block/overrides/node.${nid}/2/content/${uuid}`);
await page.evaluate(w => { for (const [u, v] of Object.entries(w)) {
  const s = document.querySelector(`[name="components[${u}][weight]"]`); s.value = v;
  s.dispatchEvent(new Event('change', {bubbles: true})); } }, WEIGHTS);
await Promise.all([
  page.waitForNavigation({timeout: 45000}),
  page.getByRole('button', {name: 'Move', exact: true}).first().click(),
]);
```

Wait for the navigation before anything else. A reload right after the click can cut off the submit, so the move is lost or the order you read back is stale. Any destination counts, since Move does not always land back on the layout page. Then reload `/node/<nid>/layout` and print the block order to confirm.

## Edit existing blocks by exact replace

Set `FIELD` to the textarea name of the field you mean, for example `settings[block_form][field_text][0][value]`. Do not take the first editor on the form: Quote Callout has two.

```js
const result = await page.evaluate(([name, OLD, NEW]) => {
  const ta = document.querySelector(`[name="${name}"]`);
  const ed = (ta.closest('.form-item') || ta.parentElement.parentElement).querySelector('.ck-editor__editable').ckeditorInstance;
  const before = ed.getData();
  const count = before.split(OLD).length - 1;
  if (count !== 1) return `NO CHANGE: found ${count} matches, expected exactly 1`;
  ed.setData(before.replace(OLD, () => NEW));
  return 'REPLACED';
}, [FIELD, OLD, NEW]);
if (result !== 'REPLACED') return result;
```

It refuses anything but exactly one match, so a phrase that appears twice is never half-updated. Widen `OLD` until it is unique, or run it once per match. The replacer function keeps `$&`, `$$`, and similar patterns in `NEW` from being rewritten.

Existing content carries `data-list-item-id` attributes and `&nbsp;` entities. Match against `getData()` output, not the rendered text.

## Save the layout as Draft

```js
await page.locator('[name="moderation_state[0][state]"]').selectOption('draft');
await Promise.all([page.waitForNavigation({timeout: 60000}), page.click('#edit-submit')]);
```

## Read Editoria11y results

```js
await page.goto(`https://yalesites.yale.edu/node/${nid}/latest`);
await page.waitForTimeout(2500);
return await page.evaluate(() => [...document.querySelectorAll('ed11y-element-result')]
  .map(r => ({test: r.result.test, el: r.result.element.outerHTML.slice(0, 120)})));
```

Compare each element against the blocks you touched to tell new alerts from old ones.

## Place screenshots (Step 5b)

### Upload an image to the media library

The form's own **Save** (`#edit-submit`) times out. Click the sticky header copy, as on the node form.

```js
await page.goto('https://yalesites.yale.edu/media/add/image');
await page.setInputFiles('#edit-field-media-image-0-upload', PATH);
await page.waitForSelector('[name="field_media_image[0][alt]"]', {timeout: 60000});
await page.fill('[name="field_media_image[0][alt]"]', ALT);
await Promise.all([page.waitForNavigation({timeout: 60000}), page.click('#gin-sticky-edit-submit')]);
// The media name defaults to the file name. Read the new id from the media list:
await page.goto('https://yalesites.yale.edu/admin/content/media?name=' + encodeURIComponent(FILE) + '&type=image');
const mid = await page.evaluate(() => [...document.querySelectorAll('table tbody tr a')]
  .map(a => a.getAttribute('href')).find(h => /^\/media\/\d+\/edit$/.test(h)));
```

### Set the media on an Image or Wrapped Image block form

Skip the media library dialog. Set the widget's hidden selection, then fire the hidden **Update widget** button. Drupal binds that AJAX to `mousedown`, so a plain click does nothing. To swap an existing image, fire **Remove** first:

```js
const tid = '[name="settings[block_form][field_media][selection][0][target_id]"]';
if (await page.locator(tid).count()) {
  await page.evaluate(() => jQuery('[name="field_media-0-media-library-remove-button-settings-block_form"]').trigger('mousedown'));
  await page.waitForFunction(t => !document.querySelector(t), tid);
}
await page.evaluate(m => {
  document.querySelector('[name="settings[block_form][field_media][media_library_selection]"]').value = String(m);
  jQuery('[name="field_media-media-library-update-settings-block_form"]').trigger('mousedown');
}, MID);
await page.waitForFunction(([t, m]) => document.querySelector(t)?.value === String(m), [tid, MID]);
```

Then set the caption (`field_text` on Image, `field_caption` on Wrapped Image) with the multi-editor recipe above, and submit **Update** or **Add block**.

| Field | Image | Wrapped Image |
|---|---|---|
| Caption | `field_text` (editor) | `field_caption` (editor) |
| Body text | none | `field_text` |
| Position, style | none | `field_style_position` left / right, `field_style_variation` offset / floated |
| Padding default | `no_padding` | `default` |

### Split a Text block at a marker

Parse the block HTML into its top-level elements, find the one element that holds the marker (refuse 0 or 2+ matches), and drop it with the `Alt text:` and `Caption:` lines after it. Refuse unless the hit is a `<p>` holding only the marker: a marker inside a list item or a wrapper `<div>` would take the whole list or wrapper with it, so split that one by hand:

```js
const doc = new DOMParser().parseFromString('<body>' + html + '</body>', 'text/html');
const kids = [...doc.body.children];
const hits = kids.filter(e => e.textContent.includes(MARKER));
if (hits.length !== 1) return `NO CHANGE: ${hits.length} marker matches`;
const hit = hits[0];
if (hit.tagName !== 'P' || !/^\s*\*?\[SCREENSHOT[^\]]*\]\*?\s*$/.test(hit.textContent)) return 'NO CHANGE: marker is not its own paragraph';
const mi = kids.indexOf(hit);
let end = mi;
for (const label of ['Alt text:', 'Caption:']) {
  if ((kids[end + 1]?.textContent || '').trim().startsWith(label)) end++;
}
const before = kids.slice(0, mi).map(e => e.outerHTML).join('');
const after = kids.slice(end + 1).map(e => e.outerHTML).join('');
```

Write `before` back to the block (Update), add the Image block, add a Text block with `after` (copy `field_padding_options` and `field_style_variation` from the original), then Move. For a Wrapped Image, widen the cut to the headings around the marker: the before text ends at the heading above, the Wrapped Image takes everything between the two headings, and the new Text block starts at the next heading.

Read the region order from the layout page before and after, so the new block uuids are the ones that were not there before. Set the Move form weights to the wanted order. Then read the order again and compare: a mismatch is a failure, not a warning.
