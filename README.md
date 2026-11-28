# Math Thinking Coach website

The website version of [Math Thinking Coach](https://maththinkingcoach.substack.com), by Keith Grove.

## How it updates

Every morning at about 6:15 AM Eastern, GitHub runs the job in `.github/workflows/update-site.yml`. It:

1. reads the Substack feed and copies in any new posts, plus edits to recent posts (`build/sync.py`)
2. downloads the images and files those posts use from Substack, so the site doesn't depend on Substack's servers
3. rebuilds the whole site (`build/build.py`) and publishes it with GitHub Pages

To update right away instead of waiting for the morning run: **Actions** tab → **Update site from Substack** → **Run workflow**.

## Where new posts go

A new post shows up on the home page under **Latest** and in **All posts**. Posts whose web address starts with `pillar-` or `youcubed-task-` go into their series automatically. To put any other post into a section or portal, add a line to `content/sections.json`:

```json
{
  "my-new-post": ["thinking-with-numbers", null],
  "another-post": ["test-readiness", "the-satpsat-portal"]
}
```

Sections: `thinking-with-numbers`, `thinking-with-ai`, `thinking-habits`, `test-readiness`.

## What the feed doesn't cover

Substack's feed only carries recent posts, and doesn't include pages (like Test Readiness) or the About page. For older posts or page changes, export from Substack (Settings → Import/Export), unzip it, and replace `content/posts/` and `content/posts.csv` with the new copies.

## Files

- `content/`: the posts, as Substack exported them, plus downloaded images in `content/assets/`
- `build/build.py`: turns the content into web pages; nav, home page, portals and section pages are defined here
- `build/style.css`: the design
- `build/sync.py`: the Substack feed and image downloader
