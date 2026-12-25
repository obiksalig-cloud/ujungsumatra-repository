# Master Brand Asset Custody & Usage — V4

**Owner authorisation:** Harry authorises operational access and use of the previously locked Master Brand Identity assets.  
**Access mode:** READ-ONLY for master source files. This permission allows inspection, reference and approved derivative use; it does not allow alteration, redraw, recolour, overwrite, re-encode or replacement of any locked master.

## 1. Canonical source hierarchy

1. brand/BRAND_SPEC.md — current repository authority, Locked Brand Specification V1.2.
2. artwork/ARTWORK_REGISTER.md — authority for the four approved RAW V8 product scenes and their object/handling rules.
3. The actual V15 logo and RAW V8 binary archives — separate controlled source packages.
4. Approved derivatives — allowed only in designated export folders and must identify source asset ID and version.

The Library contains a V13 release archive, a V13 brand OS workbook, a five-no-circle-logo contact sheet, a paper-goods concept board, and a Private Journey three-subject poster proof dated 20 December 2026. The V13 readiness report explicitly says it was simulation-only, that the five no-circle SVGs were traced from PNG references (not original artist-authored paths), that Private Journey three-subject artwork was still awaiting owner approval, and that physical merch remained concept-only. The V13 contact sheet uses Sage/Beige, which conflicts with the current V1.2/V15 Ocean Teal master. Therefore V13 is **historical evidence/reference only**, not the current master source.

Do not use older V11/V12/V13 Sage/no-circle assets as the canonical logo if they conflict with V1.2/V15. The current source specification takes precedence.

## 2. Locked identity values

- Brand: UJUNG SUMATRA.
- Tagline: WEST SIDES COASTAL.
- Master logo: V15 Primary Mountain Crown / Ocean Teal.
- Source path recorded in the brand spec: 01_BRAND_MASTER/LOGO_SVG_V15/UJUNG_SUMATRA_PRIMARY_MOUNTAIN_CROWN__OCEAN_TEAL__SAFE_LAYERED_V15.svg.
- Preserve logo geometry, custom lettering, proportions and compound paths exactly.
- Non-logo typography: Helvetica family; never recreate the logo with body fonts.
- Current palette: Ocean Teal #0B5C63; Coastal Sage #7A8F79; Sand Beige #E9D9C2; Earth Brown #9B704B; Charcoal #2D2A26.
- Preserve the raw linocut/distressed screen-print visual language and restrained, irregular Tidal Tile motif.

## 3. Immutable product artwork rules

- Four approved RAW V8 masters are immutable. Work on copies only.
- Surf Trip is the only registered source scene with a hard surfboard. Its separate poster derivative may carry only the approved small V15 mountain-crown emblem on the board deck, aligned to perspective and clear of rails, stringer, fins, hands and edges.
- Island Trip, Jungle Escape and Private Journey have no surfboard in the registered RAW V8 source. Do not invent a board or apply a board mark.
- No logo emboss, print, embroidery or patch on clothing, including T-shirts, shirts, sarung, peci and jackets.
- Do not force logos onto maps, boats, cups, bags or scenery.
- Private Journey retains the approved Aceh attire, illustrative map and wooden-boat scene; do not alter its composition or objects.
- The V13 Private Journey three-subject poster is useful reference evidence for the male + female traveller + local host concept, but the V13 report marks it "owner approval pending". It cannot be silently promoted to a V1.2 final master without matching the current artwork register and an explicit owner approval record.

## 4. Permitted derivative workflow

1. Verify source asset ID, version and file hash before use.
2. Make a working copy in the correct derivative folder.
3. Keep the source master read-only; never edit it in place.
4. Place the unmodified approved logo/scene using only allowed configuration rules.
5. Export to required target dimensions and colour profile without changing the original.
6. Record source hash, tool/version, export settings, output hash and QA result.
7. Inspect the derivative at social and print sizes.
8. Owner approval is required for any placement not explicitly authorised by the brand spec.

## 5. Asset-custody limitation

The V13 release ZIP exists in the Library (198,320,043 bytes), but it is a V13 release dated 20 December 2026, not evidence of the current V15 Ocean Teal master archive. Its companion report and contact sheets are accessible; the V15 SVG binary source and full current RAW V8 source package have not yet been identified in the current Git tree or the Library search performed in this audit.

Therefore:
- Full binary-level SHA-256 verification and direct inspection of the current V15/RAW V8 archive cannot yet be claimed.
- Do not infer a hash from a filename, register, contact sheet or historical QA report.
- Do not use a raster enlargement when production requires a true scalable vector or transparency.
- Never create replacement artwork to fill a missing source file.
- Keep the V13 ZIP intact as a historical archive; do not replace it or relabel it as V15.

## 6. Brand-lock regression

Every operations/website/marketing code change must preserve brand/ and artwork/ paths. CI fails if a pull request changes either directory unless the owner explicitly authorises a separate brand-version release and provides an approved change log. Normal business development may reference and use these assets but must not modify source directories.
