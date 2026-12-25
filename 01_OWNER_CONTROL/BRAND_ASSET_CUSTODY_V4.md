# Master Brand Asset Custody & Usage — V4

**Owner authorisation:** Harry authorises operational access and use of the previously locked Master Brand Identity assets.  
**Access mode:** READ-ONLY for master source files. This permission allows inspection, reference and approved derivative use; it does not allow alteration, redraw, recolour, overwrite, re-encode or replacement of any locked master.

## 1. Canonical source hierarchy

1. brand/BRAND_SPEC.md — current repository authority, Locked Brand Specification V1.2.
2. artwork/ARTWORK_REGISTER.md — authority for the four approved RAW V8 product scenes and handling rules.
3. Actual V15 logo and RAW V8 binary archives — separate controlled source packages, not currently stored in this Git repository tree.
4. Approved derivatives — allowed only in designated export folders and must identify source asset ID and version.

Older V11/V12 brand playbooks and historical colour directions are archival references where they conflict with current V1.2. Do not use an older Sage/no-circle/colour treatment if it conflicts with the current V15 Primary Mountain Crown / Ocean Teal specification.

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

The GitHub repository currently contains the text brand specification and artwork register, but not the actual SVG/RAW V8 binary files. The register says those binaries are distributed separately. A historical QA addendum reports a ZIP integrity pass for a locked logo archive but also says certain 2048px exports were enlarged raster files with solid backgrounds, not transparent/vector masters.

Therefore:
- Full binary-level SHA-256 verification and direct inspection of the V15/RAW V8 archive cannot be claimed until the actual archive is mounted or supplied.
- Do not infer a hash from the filename, register or historical report.
- Do not use a raster enlargement when the production use requires true scalable vectors or transparency.
- Never create replacement artwork to fill a missing source file.

## 6. Brand-lock regression

Every operations/website/marketing code change must preserve brand/ and artwork/ paths. CI must fail if a pull request changes either directory unless the owner explicitly authorises a separate brand-version release and provides an approved change log. Normal business development may reference and use these assets but must not modify source directories.
