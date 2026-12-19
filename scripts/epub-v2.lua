-- Second-edition EPUB filter (second edition and the tiered editions).
-- 1. Drop the Markdown title and subtitle headings (everything up to the first
--    level-1 heading after the book title is the title block); the EPUB
--    carries title metadata, a cover and a generated title page. The title
--    block's paragraphs (tagline and the edition line naming the revision) are
--    kept as a short "This Edition" page before the first chapter, so a reader
--    can see which revision the file is.
-- 2. Render backtick-wrapped Scripture inside block quotes as styled text
--    (class "scripture") instead of monospace code.
local function scripture(block)
  return pandoc.walk_block(block, {
    Code = function(c) return pandoc.Span({pandoc.Str(c.text)}, {class = "scripture"}) end
  })
end

function Pandoc(doc)
  local out, edition, seen_title, started = {}, {}, false, false
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level == 1 then
      if not seen_title then
        seen_title = true
      else
        started = true
        table.insert(out, b)
      end
    elseif started then
      if b.t == "BlockQuote" then b = scripture(b) end
      table.insert(out, b)
    elseif seen_title and (b.t == "Para" or b.t == "Plain") then
      table.insert(edition, b)
    end
  end
  if #edition > 0 then
    -- Without a heading, pandoc lists this page in the contents under the book
    -- title; with one, it is listed honestly as "This Edition".
    table.insert(edition, 1, pandoc.Header(1, {pandoc.Str("This"), pandoc.Space(), pandoc.Str("Edition")},
      pandoc.Attr("this-edition", {"unnumbered"})))
    table.insert(out, 1, pandoc.Div(edition, {class = "edition"}))
  end
  doc.blocks = out
  return doc
end
