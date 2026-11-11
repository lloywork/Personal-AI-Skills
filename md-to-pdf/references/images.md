# Content-aware images

Classify images by actual information: inline symbols, decorative art, single objects, pairs, multi-panel composites, text-heavy diagrams, dense reference sheets, portraits, and covers. Use dimensions and resolution as evidence, not a substitute for looking at the image. A landscape composite with two cards, symbols, and keywords is not a single portrait card.

Inspect transparent images composited onto white before declaring them empty, black, or broken. Contact sheets help classification; small labels and potential source clipping need full-resolution inspection. The bundled `inspect` reports dimensions, mode, and hashes but does not perform visual classification.

Change display size, not original bytes. Preserve aspect ratio. Effective horizontal PPI is `pixel_width / (display_width_mm / 25.4)`. Low PPI is a review signal, not permission to redraw, sharpen, upscale destructively, or claim added detail. Readability of embedded text depends on the source and actual print size.

Use `image_rules` in configuration to supply widths and optional maximum heights for verified groups, matched by a path glob relative to the Markdown directory. A rule applies to all occurrences of that asset; contextual occurrence-specific changes belong in reviewed HTML. Later rules override earlier matching ones. Do not assume the example widths are suitable for every source.

The baseline wraps standalone images in figures and keeps them together. It deliberately does not infer captions from uppercase text, sentence length, or proximity alone. Wrap a verified caption in `figcaption` and related content in a meaningful group. Respect a group's height budget: image, caption, heading, notes, and spacing must fit the usable page height. If not, choose a readable split or a larger/landscape page rather than silently shrinking text-heavy images.

Never crop body diagrams to make them fit. Cover crop is a separate, explicit policy. Do not delete advertisements or duplicate-looking art without checking whether their occurrences have different roles.
