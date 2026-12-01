# Horizon Map preview

A preview of the proposed new structure for Math Thinking Coach, published at
maththinkingcoach.org/horizon/. It is built on every site update, right after
the main site, by `horizon/build_horizon.py`, which `build/build.py` runs at
the end of its build.

- `data.py`: the curriculum: 9 routes, 6 rings each, 3-4 problems per ring with
  links, graduation rings, plans, and the AI coach prompt for every ring
- `lib.py`: where each existing post sits (on a route and ring, or on a shared shelf)
- `build_horizon.py`: turns those into the pages

The pages carry a noindex tag and aren't linked from the site menus. To remove
the preview, delete this folder and the last lines of `build/build.py` that
run it.
