# Changelog

## [2.4.0](https://github.com/omega-pcf/02-odd-zeta/compare/v2.3.0...v2.4.0) (2026-12-10)

### Features

* **deposit:** add the Figshare mirror dataplane (SPEC-006 phase 2) ([9b9e293](https://github.com/omega-pcf/02-odd-zeta/commit/9b9e293dc95c4d89c50977401cf68bc8ef22753d))
* **deposit:** source the Dataverse contact email from package.json ([8c21d10](https://github.com/omega-pcf/02-odd-zeta/commit/8c21d1035258f2c88f4ebcbaefb7d19255096d1c))

### Bug Fixes

* **deposit:** pin the live catalog hosts in the test ([0f7a326](https://github.com/omega-pcf/02-odd-zeta/commit/0f7a32644dfecfa975cae4ebdc717ba05f8729cb))
* **deposit:** point Harvard at omega-pcf and Recherche at its entrepot host ([4d12399](https://github.com/omega-pcf/02-odd-zeta/commit/4d12399ed39e99fe3b44b7bbad55eead02f41871))
* **deposit:** read the Dataverse upload response in its real shape ([07f2e02](https://github.com/omega-pcf/02-odd-zeta/commit/07f2e026953c2284fd02ea6e4b3e8dac6b0e7b25))
* **deposit:** tolerate gated Dataverse endpoints instead of failing ([818b85f](https://github.com/omega-pcf/02-odd-zeta/commit/818b85ffd3160ce463eba91cea680ee577875dd5))
* **release:** guard the pyproject bump and relock uv.lock ([dc496f6](https://github.com/omega-pcf/02-odd-zeta/commit/dc496f6340df8e37431233e28b54f855fad6618f))

## [2.3.0](https://github.com/omega-pcf/02-odd-zeta/compare/v2.2.0...v2.3.0) (2026-12-08)

### Features

* **dataplane:** adopt the one-way data model (SPEC-006 phase 0) ([94fc1c9](https://github.com/omega-pcf/02-odd-zeta/commit/94fc1c9181d540eade5302221f36dbf68922b106))
* **release:** guard the published artifacts against the tag, locally ([e38117c](https://github.com/omega-pcf/02-odd-zeta/commit/e38117cd3a6abe94552354727ff12c510656ec4a))

### Bug Fixes

* **manifest:** validate the exclusion registry and name the whole family ([8f017f9](https://github.com/omega-pcf/02-odd-zeta/commit/8f017f953cabdbffd03cf3fba76de18d957ade6f))
* **paper:** date the page from the first Zenodo deposit ([61b8a2f](https://github.com/omega-pcf/02-odd-zeta/commit/61b8a2f2667287ea2f7290332d3b2cfe2433213b))
* **release:** run non-interactive by design and keep the config loadable ([32ad9eb](https://github.com/omega-pcf/02-odd-zeta/commit/32ad9eb14f4fa067d450887fde6eb946e49f681a))
* **typography:** keep the scope note of a witness block out of the mark's colour ([f03c784](https://github.com/omega-pcf/02-odd-zeta/commit/f03c7843da3e71b16a58606492de80c849e60cb8))

## [2.2.0](https://github.com/omega-pcf/02-odd-zeta/compare/v2.1.0...v2.2.0) (2026-12-04)

### Features

* **build:** date the document by the last change to its sources ([765978d](https://github.com/omega-pcf/02-odd-zeta/commit/765978d0880a7b5c0476e88d79e0cf955da98148))

### Bug Fixes

* **release:** date the release artifact by the release commit ([776dc9d](https://github.com/omega-pcf/02-odd-zeta/commit/776dc9d585b3eefb859825a4b7f36c23c79a6507))

## [2.1.0](https://github.com/omega-pcf/02-odd-zeta/compare/v2.0.2...v2.1.0) (2026-12-04)

### Features

* **build:** add pnpm run build:cleanup for on-demand artifact purging ([2c0a9ea](https://github.com/omega-pcf/02-odd-zeta/commit/2c0a9ea665094156afa8ba5b84ca9ed421180c1c))
* **build:** derive the dev identifier from the source content ([364ce10](https://github.com/omega-pcf/02-odd-zeta/commit/364ce1052f3a7155b65ba29d4eb750d2a8307446))
* **build:** derive the epoch from the source content ([4b0a216](https://github.com/omega-pcf/02-odd-zeta/commit/4b0a21672fc5ab34afe976a96a4dc98ae0f4c542))
* **build:** extend build:cleanup to the derived release files ([55e2aaf](https://github.com/omega-pcf/02-odd-zeta/commit/55e2aafaad179104bafd641912b7c9af262cd6d8))
* **build:** skip csl validation when no csl file exists ([268912b](https://github.com/omega-pcf/02-odd-zeta/commit/268912bc62420d72086180978f24a14a001efe6f))
* **build:** skip the preprint notes when no csl file exists ([f1f1f05](https://github.com/omega-pcf/02-odd-zeta/commit/f1f1f05812906e3581f8c83be304009076024e77))
* **build:** swap the pdf atomically after a successful compile ([8ada025](https://github.com/omega-pcf/02-odd-zeta/commit/8ada025a2e48e3ade2b224d475ec0eb1da91cd37))
* **build:** validate the csl data against the official schema ([949f648](https://github.com/omega-pcf/02-odd-zeta/commit/949f6482462c356d1dd04b1975effd5c044061d2))
* **keywords:** declare the printed keyword line and gate it against main.tex ([32cf9a9](https://github.com/omega-pcf/02-odd-zeta/commit/32cf9a9b991e44ada794c9fc802b5fc5b23c2bda))
* **paper:** mark the verified zones of chapter four ([057a0db](https://github.com/omega-pcf/02-odd-zeta/commit/057a0db811c3e13ccfb07fdea9d14793fbeedf3f))
* **release:** write the preprint version into the csl notes ([b0ed38b](https://github.com/omega-pcf/02-odd-zeta/commit/b0ed38bb90d0251e908969f2389e17303fbf39a0))
* **typography:** add the witnessblock form ([094a676](https://github.com/omega-pcf/02-odd-zeta/commit/094a676e8d201f1daaac5443e7691f85696caa50))
* **typography:** port the witnessblock form to the family ([353f596](https://github.com/omega-pcf/02-odd-zeta/commit/353f596016a930b0625ca26d80d0075161d1caaa))

### Bug Fixes

* **build:** derive the printed date from the content epoch ([6a00930](https://github.com/omega-pcf/02-odd-zeta/commit/6a0093096f43109ca56a1bfdc18f4dad6e9bbd69))
* **build:** find docker when the shell PATH has lost the system directories ([816f19c](https://github.com/omega-pcf/02-odd-zeta/commit/816f19c7210ca542b19a3a9d80679d013067c8e0))
* **build:** retry a spawn-level latexmk failure and name its cause ([fe2e6cc](https://github.com/omega-pcf/02-odd-zeta/commit/fe2e6cc1aaf60a3e08ed17b84c72edea01b58252))
* **citations:** normalize the notes of our own preprints ([5470dfa](https://github.com/omega-pcf/02-odd-zeta/commit/5470dfa88bb14d0c32567983d405d7c3d94e10a9))
* **citations:** repair the entries the schema flags ([1e85820](https://github.com/omega-pcf/02-odd-zeta/commit/1e858203647229655f614b2a307baceb7d928681))
* **citations:** retire the unverifiable granularity entry ([50c24e0](https://github.com/omega-pcf/02-odd-zeta/commit/50c24e0fcab0636fff902c54565ef9e19a5f208a))
* **citations:** use article for preprints per csl appendix iii ([fea2651](https://github.com/omega-pcf/02-odd-zeta/commit/fea2651a62be5f16a9dcb31985d7a70fc21eedf8))
* **citations:** use the registered title of the crystalline worldsheet ([b9e8fe3](https://github.com/omega-pcf/02-odd-zeta/commit/b9e8fe3403201eb06b11d519a9396698f357e395))
* **frontmatter:** restore the clean version token ([1d2d02d](https://github.com/omega-pcf/02-odd-zeta/commit/1d2d02d580fd5fa65905b60eca4a8c88e6a99726))
* **lean:** rename uncited spanish declarations ([6d4e12d](https://github.com/omega-pcf/02-odd-zeta/commit/6d4e12d2a196d18d9d1cd02225a2df2a9977abc2))
* **paper:** carry the check identifier in the abstract ([c99a8a4](https://github.com/omega-pcf/02-odd-zeta/commit/c99a8a4d8e13360432dde78865312c14956acd5b))
* **paper:** drop the code mention beside the span witness ([a3454a3](https://github.com/omega-pcf/02-odd-zeta/commit/a3454a3e0a1f8ad3fc52d6119e3ea1ab51a44a35))
* **paper:** drop the retired corpus map from the appendix source table ([3cabdf6](https://github.com/omega-pcf/02-odd-zeta/commit/3cabdf6aebb079bf970d5affcf7934b7b0ec16cc))
* **paper:** replace script names by their test references ([8fdfc59](https://github.com/omega-pcf/02-odd-zeta/commit/8fdfc5949fc54b12146ee5988494d3c33a0ce1fa))
* **paper:** rewrite the verb uses of the evidence marks ([3fc5983](https://github.com/omega-pcf/02-odd-zeta/commit/3fc5983aedef2c20f784e0653e0b02e71ea49f99))
* **paper:** state P as a certificate of derivation in the tally sentence ([0c9dc9e](https://github.com/omega-pcf/02-odd-zeta/commit/0c9dc9e1d1719bef8d5046c6027f8abaa2e58ace))
* **paper:** state the certification instead of proving in lean ([dc8e376](https://github.com/omega-pcf/02-odd-zeta/commit/dc8e376766cccdd1fa41ac9981fd762bed2b4762))
* **paper:** state the derivation certificate in the four-requirements sentence ([9438bc0](https://github.com/omega-pcf/02-odd-zeta/commit/9438bc09058c5e4748a068d2fdc9b77c8d23775b))
* **paper:** update the preamble error message ([18391dd](https://github.com/omega-pcf/02-odd-zeta/commit/18391dd98ecc1db2a0e7275a6366deb3f13d9acf))
* **release:** point the preprint notes at the canonical citation keys ([85e1c79](https://github.com/omega-pcf/02-odd-zeta/commit/85e1c7912d81f15c148ca76995078992421764cd))
* **typography:** certify the registry labels ([99c82e7](https://github.com/omega-pcf/02-odd-zeta/commit/99c82e7949ef735aeee2a5c531264953f753885f))
* **typography:** fold the own-line witnesses into one box ([f2f4902](https://github.com/omega-pcf/02-odd-zeta/commit/f2f49026b8c049358accd9cfa56fd3a989b76837))
* **typography:** fold the single-id witness notes as well ([fe4e144](https://github.com/omega-pcf/02-odd-zeta/commit/fe4e1447419f5e653c511efcc957fd2a66348887))
* **typography:** restore the note of the proposition in place ([36f943c](https://github.com/omega-pcf/02-odd-zeta/commit/36f943c33fa1ab01092b34ba15a27e9bd329dbdc))
* **witness:** execute beta option A ([2488719](https://github.com/omega-pcf/02-odd-zeta/commit/24887194bc16d678c0101139610404672c2e2f32))
* **witness:** merge the duplicate marks ([f7904f5](https://github.com/omega-pcf/02-odd-zeta/commit/f7904f53942589d510b859a40b267fb4baa2505c))
* **witness:** retarget tags ([56f0e1b](https://github.com/omega-pcf/02-odd-zeta/commit/56f0e1bca4491f3fdaf0880f313841dcbd761aa3))
* **witness:** retarget tags and prose to the english names ([b32a0c9](https://github.com/omega-pcf/02-odd-zeta/commit/b32a0c9fb60c72db3d1be983e328993c6ae2c8b7))
* **witness:** retarget the loose ids ([ea054b4](https://github.com/omega-pcf/02-odd-zeta/commit/ea054b4ec6ee7c2364feeb111e23a98660f215f0))
* **witness:** split the packed test references ([6c4013e](https://github.com/omega-pcf/02-odd-zeta/commit/6c4013e6782f43419c7e5917dec386bb5ea86175))

## [2.0.2](https://github.com/omega-pcf/02-odd-zeta/compare/v2.0.1...v2.0.2) (2026-11-29)

### Bug Fixes

* **witness:** adjudicate the bare marks ([41875ef](https://github.com/omega-pcf/02-odd-zeta/commit/41875ef23845f438818af1d72e8d44280bcf2137))
* **witness:** remove the duplication and script filenames ([246f076](https://github.com/omega-pcf/02-odd-zeta/commit/246f076fdc238c6c54d477bb60ab04356c812ab3))
* **witness:** stop using marks as verbs ([4c26698](https://github.com/omega-pcf/02-odd-zeta/commit/4c2669854a19e323782ee7d88733540b80e220e5))

## [2.0.1](https://github.com/omega-pcf/02-odd-zeta/compare/v2.0.0...v2.0.1) (2026-11-28)

### Bug Fixes

* **build:** sync the abstract with the metadata source ([86d3b69](https://github.com/omega-pcf/02-odd-zeta/commit/86d3b693ba3b0c9c35249bc2f238feddbe594013))
* **witness:** reform the dagger passages and bare ids ([1226392](https://github.com/omega-pcf/02-odd-zeta/commit/12263924a4125bf5c8eb815a67bdddb6368a5465))

## [2.0.0](https://github.com/omega-pcf/02-odd-zeta/compare/v1.7.2...v2.0.0) (2026-11-28)

### ⚠ BREAKING CHANGES

* **paper:** new title, substantially expanded manuscript, complete new sections (major 1.7.2 -> 2.0.0)

### Features

* **build:** add the shared-file manifest gate ([0a3fe54](https://github.com/omega-pcf/02-odd-zeta/commit/0a3fe54fcea1a4f65e845450b05a92627221df42))
* **build:** generate the counts the living documents state ([f7453b1](https://github.com/omega-pcf/02-odd-zeta/commit/f7453b13ef31ecb4a7c9da870bfcb03cd7903ac4))
* **build:** sync the count regions before the render and pin build.ts ([d279c78](https://github.com/omega-pcf/02-odd-zeta/commit/d279c78f963470ca62da913f4e2dda3a83551919))
* **citation:** import the v168 reference set ([f09f532](https://github.com/omega-pcf/02-odd-zeta/commit/f09f532b5892e92d8c942c9a8859bbb2ef68b223))
* **citation:** port the selfcitations pipeline with the two-tier version token ([a72df89](https://github.com/omega-pcf/02-odd-zeta/commit/a72df897d5ca35e5c4fae1b587384dea35682623))
* **lean:** import the v168 unified development ([db849c6](https://github.com/omega-pcf/02-odd-zeta/commit/db849c6c3a0d56a1cceab43fa1632d5bb11a9de9))
* **paper:** add the Kind column to the status ledger ([e345009](https://github.com/omega-pcf/02-odd-zeta/commit/e3450095496364541f08f232bd2ceab68fd20d45))
* **paper:** port the F1_v168 manuscript into the shell chapters ([1fff369](https://github.com/omega-pcf/02-odd-zeta/commit/1fff36928f7b1c467dd29a34e178e9cb63b554fc))
* **paper:** port the N[ids] witness tag and supplement six numerical claims ([c87fed1](https://github.com/omega-pcf/02-odd-zeta/commit/c87fed1e0b055dbf4a47c18f1e8ae4a6f59a89aa))
* **paper:** state the archimedean window crossings with their basis ([19e98b5](https://github.com/omega-pcf/02-odd-zeta/commit/19e98b57250b688558a5851da6bb80960fc22f0b))
* **preamble:** port the own-line witness macro from 05-kkgt ([1f67ab0](https://github.com/omega-pcf/02-odd-zeta/commit/1f67ab04e679976fb863e7cf7c645be33f8d55a7))
* **scripts:** generate the witness census and gate it in validate ([949128c](https://github.com/omega-pcf/02-odd-zeta/commit/949128c10cc66244d6bedbb6d0dd4976e89bfa60))
* **scripts:** import the hipotesis/pruebas corpus from the v168 author pass ([9a16c41](https://github.com/omega-pcf/02-odd-zeta/commit/9a16c41cd34341300cc8e6d9a0e416ff15fba9db))
* **scripts:** port the deferred D7 script corpus from the v168 complete package ([a475748](https://github.com/omega-pcf/02-odd-zeta/commit/a475748ccca15c903169bd300ac3b9459720843b))

### Bug Fixes

* **build:** commit the clean version token and inject the dev suffix at build time ([952a969](https://github.com/omega-pcf/02-odd-zeta/commit/952a9691db33d4100f8837c43c998c5b030fc428))
* **build:** emit ReleaseConfig from the types generator ([181dd88](https://github.com/omega-pcf/02-odd-zeta/commit/181dd88bbcd418877d8b6b32d3a38d6f104c1588))
* **build:** refresh the counts ledger after the orphan removal ([623c20a](https://github.com/omega-pcf/02-odd-zeta/commit/623c20a203e3aec6582cb1de5e6865f354e9b563))
* **citation:** cite the signed Universidad del Tolima degree work in its repository original ([e3f0c69](https://github.com/omega-pcf/02-odd-zeta/commit/e3f0c691a8627de438f12eaf0dbb03a1d3f43747))
* **citation:** drop the duplicated doi from the note fields ([03fdc56](https://github.com/omega-pcf/02-odd-zeta/commit/03fdc566a6d6234993f84c28a60388cc845e1a10))
* **citation:** stamp dates in the project timezone ([d25ee93](https://github.com/omega-pcf/02-odd-zeta/commit/d25ee936445589d83aafa42583e71d0717481370))
* **citation:** typeset the version token in monospace ([a64ad10](https://github.com/omega-pcf/02-odd-zeta/commit/a64ad101fd0e59a34c942786532b769f767c95c8))
* **citation:** use the canonical en-dash title in cross-references ([ee54a80](https://github.com/omega-pcf/02-odd-zeta/commit/ee54a8052e5aed06b37530c18f07311768533b10))
* **frontmatter:** adopt the printed v168 title in the description chain ([a2395a8](https://github.com/omega-pcf/02-odd-zeta/commit/a2395a86ad8755682fe342ba3785474ee84f3454))
* **frontmatter:** group amsart address and email blocks by institution ([1c839f3](https://github.com/omega-pcf/02-odd-zeta/commit/1c839f3059cf9a061a7a51b5a3de4f660211c280))
* **frontmatter:** print the family date line with datename in bold and the version ([9cdcdd4](https://github.com/omega-pcf/02-odd-zeta/commit/9cdcdd4aceea32652efd3f17fcc300788470bcdc))
* **frontmatter:** sync the abstract chain to the printed v168 text ([aaed1c5](https://github.com/omega-pcf/02-odd-zeta/commit/aaed1c593ca4aa739e3f34ef9454d0aff2393042))
* **lean:** drop the orphan same_def_24 ([c85e7b7](https://github.com/omega-pcf/02-odd-zeta/commit/c85e7b7db4b475072e38d3b3fae321bda5da58a5))
* **lean:** repair the imported development to build clean ([e2404fe](https://github.com/omega-pcf/02-odd-zeta/commit/e2404fe278185dda68363167de0c4f4d1a8f22ec))
* **metadata:** sync CITATION.cff title from package.json on build ([77b4e43](https://github.com/omega-pcf/02-odd-zeta/commit/77b4e43f86a01252ec754de33a2ae52032d768a7))
* **paper:** accept arbitrary tag strings in the witness macros ([5c8cc04](https://github.com/omega-pcf/02-odd-zeta/commit/5c8cc0427ff157ce181e309508e4d9514517c7d5))
* **paper:** add the verified maxima clause of the author pass ([cff6007](https://github.com/omega-pcf/02-odd-zeta/commit/cff60076d683d55d6eabd6829cf9251235c7be1b))
* **paper:** adopt the segmented law-resolution figures from the author pass ([0b0f750](https://github.com/omega-pcf/02-odd-zeta/commit/0b0f75073a495489669314353dff36f5c1c9f5d2))
* **paper:** adopt the v168 author figures for three of the four numerical observations ([fd45327](https://github.com/omega-pcf/02-odd-zeta/commit/fd45327f4c08b5c5cb3c262f35cde03cbf88a1ad))
* **paper:** apply the tier migration decisions of section 6.2 ([209c09e](https://github.com/omega-pcf/02-odd-zeta/commit/209c09e037862679649815acb3ce29b570b80e31))
* **paper:** correct the prime count, retarget the x_sweep witness and drop the obsolete audit annotations ([7fafb05](https://github.com/omega-pcf/02-odd-zeta/commit/7fafb05d4d0582b0bc533e68714925294f3e8903))
* **paper:** drop the tier column from the status tables ([cff8f95](https://github.com/omega-pcf/02-odd-zeta/commit/cff8f953e94b978b47638689c01f7e9ce987fd3f))
* **paper:** mark the last deferred data citations as pending (D7) ([8a68e76](https://github.com/omega-pcf/02-odd-zeta/commit/8a68e7609b5401bcb679da025d6b6670d81e97f2))
* **paper:** migrate the mechanical tier marks to the family convention ([45db7ef](https://github.com/omega-pcf/02-odd-zeta/commit/45db7efd0ab8cb24b85bb427fab40c5c92a9571e))
* **paper:** move the evidence gloss to the first body use ([1dcaa33](https://github.com/omega-pcf/02-odd-zeta/commit/1dcaa3375d2b7bb4890892f2b6edb62eaac635cf))
* **paper:** name the thesis by its title at the attribution site ([3e0f9a3](https://github.com/omega-pcf/02-odd-zeta/commit/3e0f9a3dae5d20d42d15d43fd8f146824bb90625))
* **paper:** point the zeta-values caption at the verification suite ([5d09fd9](https://github.com/omega-pcf/02-odd-zeta/commit/5d09fd9448051cf80eee96afab3e8e36e19055b3))
* **paper:** restore the zip provenance order in the byline ([7c8cf4e](https://github.com/omega-pcf/02-odd-zeta/commit/7c8cf4e93097a7055a57fececc834269bfbb099c))
* **paper:** retarget the six N witness tags to the suite's snake_case ids ([47824b8](https://github.com/omega-pcf/02-odd-zeta/commit/47824b885713d2056f6f89c7747b3eae734df8a8))
* **paper:** retarget the source-map corpus cell to tests ([76d5fee](https://github.com/omega-pcf/02-odd-zeta/commit/76d5fee0f143992dc8b5d3a77e3dcc3b7d4201da))
* **paper:** reword the abstract's evidence sentence ([98b1528](https://github.com/omega-pcf/02-odd-zeta/commit/98b15289d7f710b413d11ce79f6a602962f5d015))
* **paper:** state the scope of the numerical scripts list ([d98e8f1](https://github.com/omega-pcf/02-odd-zeta/commit/d98e8f167129619c22dc3d0d8116faf6fef3f9bf))
* **paper:** typeset the etale subscript with \acute{e} ([447528b](https://github.com/omega-pcf/02-odd-zeta/commit/447528b0cabb751fec0fb9037587fc1eb5bca48f))
* **paper:** typeset the tier tags inside displays as text ([78e4eb8](https://github.com/omega-pcf/02-odd-zeta/commit/78e4eb80ee705bc3a3f9eba23fd1ff827f0db76d))
* **pipeline:** fail build on latexmk non-zero exit or empty biber .bbl (prevents silent success with stale PDF) ([2832583](https://github.com/omega-pcf/02-odd-zeta/commit/2832583e49e0d8d973e9e9ce8a8d19b052585480))
* **pipeline:** fail the build when the commit timestamp is unavailable instead of stamping the wall clock ([e553844](https://github.com/omega-pcf/02-odd-zeta/commit/e5538440463cb8e8c60b99adccc889f92b68b9b2))
* **pipeline:** rename generated bibliography keys by position ([cb9e6fe](https://github.com/omega-pcf/02-odd-zeta/commit/cb9e6fe42535e4e2516b2f83a7c222d666864913))
* **preamble:** accept raw name lists under the strict tag grammar ([d5d78ac](https://github.com/omega-pcf/02-odd-zeta/commit/d5d78acad9423b78a7ad55264947ebdc2dc8f854))
* **preamble:** add the tag colours and the tiercol guard ([2678624](https://github.com/omega-pcf/02-odd-zeta/commit/2678624a0eca1f448fa4685b246407b57c865c6d))
* **preamble:** adopt the family citation style (nyt, giveninits) ([ad0899d](https://github.com/omega-pcf/02-odd-zeta/commit/ad0899de81baf612d79851cacbca84c73a48d545))
* **preamble:** define the canonical code macro ([6072aba](https://github.com/omega-pcf/02-odd-zeta/commit/6072aba01267bb1d45e79fc94ed861209b939d4e))
* **tests:** reword the two docstrings carrying the retired witness labels ([4645911](https://github.com/omega-pcf/02-odd-zeta/commit/46459119f34a672fe8ce1b2f59aa7e6d969a15b0))
* **witness:** apply the contextual editorial verdicts ([5883fcf](https://github.com/omega-pcf/02-odd-zeta/commit/5883fcf37154555d63aec3e04ee82de8ca47095c))
* **witness:** clear the outstanding offenders ([ab076da](https://github.com/omega-pcf/02-odd-zeta/commit/ab076dae7901e8dbc0deaf69de4e1d969845ff91))
* **witness:** reform the cited sites with their context ([c928b95](https://github.com/omega-pcf/02-odd-zeta/commit/c928b9517a554e43f2d62526f6ead1dcb4d45712))

## [1.7.2](https://github.com/omega-pcf/02-odd-zeta/compare/v1.7.1...v1.7.2) (2026-07-31)

### Bug Fixes

* **build:** use biblatex format, clean stale artifacts, surface latex errors ([52d4796](https://github.com/omega-pcf/02-odd-zeta/commit/52d4796f7fbbdbecf08d6f1e4f308891fba37149))

### Chores

* regenerate metadata and PDF after biblatex format fix ([35c6f69](https://github.com/omega-pcf/02-odd-zeta/commit/35c6f69eed63c3f46aaba8ec8d3c3dabb306e781))
* update .gitignore (add /.hermes, build/src, lockfiles) ([6c54e09](https://github.com/omega-pcf/02-odd-zeta/commit/6c54e09bd8c1b573a08000f2f8b96d808318f458))

## [1.7.1](https://github.com/omega-pcf/02-odd-zeta/compare/v1.7.0...v1.7.1) (2026-07-30)

### Bug Fixes

* **build:** use latexmk instead of manual pdflatex/biber ([1badd15](https://github.com/omega-pcf/02-odd-zeta/commit/1badd15dbcb3d3f33304d5459a6affad4b7f440c))

### Documentation

* add standardized build pipeline docs ([c189af3](https://github.com/omega-pcf/02-odd-zeta/commit/c189af3606eb0138381ff97cea249e7c883b230a))

## [1.7.0](https://github.com/omega-pcf/02-odd-zeta/compare/v1.6.4...v1.7.0) (2026-07-29)

### Features

* **ci:** add Zenodo upload workflow via REST API ([bddc623](https://github.com/omega-pcf/02-odd-zeta/commit/bddc623f65b25f7a4810140fea071250420ca60f))

### Bug Fixes

* **citation:** add doi to package.json, propagate via pipeline ([de1f3e5](https://github.com/omega-pcf/02-odd-zeta/commit/de1f3e5f8d022b0c63d93cffded12e1c2d35732e))
* **citation:** replace invalid resource_type 'publication-technicalreport' with 'publication' ([5ea7f71](https://github.com/omega-pcf/02-odd-zeta/commit/5ea7f7197afc561491555519ab7f38565a429320))
* **citation:** set Zenodo upload_type to publication/preprint ([342bdd6](https://github.com/omega-pcf/02-odd-zeta/commit/342bdd6050a643cc8eb0f867b8f76305d5172e2a))

## [1.6.4](https://github.com/omega-pcf/02-odd-zeta/compare/v1.6.3...v1.6.4) (2026-07-29)

### Bug Fixes

* **citation:** remove invalid publication_type from .zenodo.json ([825019d](https://github.com/omega-pcf/02-odd-zeta/commit/825019dbc3b36f5839157e633ac2b62a6bbef9a9))

## [1.6.3](https://github.com/omega-pcf/02-odd-zeta/compare/v1.6.2...v1.6.3) (2026-07-29)

### Bug Fixes

* **citation:** set upload_type to software for Zenodo ([f5191b7](https://github.com/omega-pcf/02-odd-zeta/commit/f5191b78cfb463afe25842ac8e050ac7c8d7cd25))

## [1.6.2](https://github.com/omega-pcf/02-odd-zeta/compare/v1.6.1...v1.6.2) (2026-07-29)

### Bug Fixes

* **build:** clean stale LaTeX artifacts and tolerate pdflatex non-zero exit ([f4d3492](https://github.com/omega-pcf/02-odd-zeta/commit/f4d3492d487f14ccccd2b43cd3c1429d6a5bb6ae))
* **citation:** normalize institution.country to ISO codes ([3edadfc](https://github.com/omega-pcf/02-odd-zeta/commit/3edadfc9148de72435e103e7c474e66d17a2638b))
* **citation:** repair CSL→Zenodo pipeline bugs ([5fa16b3](https://github.com/omega-pcf/02-odd-zeta/commit/5fa16b33794ee02fe46b5269c1fdc4586dba627a))
* **citations:** add 9 DOIs and correct title for DunfordSchwartz ([d2941e1](https://github.com/omega-pcf/02-odd-zeta/commit/d2941e1d198b5e9629f366aa4abc4cd8beadc9b7))
* **citations:** correct 4 metadata issues in 02-odd-zeta ([ae0d870](https://github.com/omega-pcf/02-odd-zeta/commit/ae0d870cc115f12e4aacbef61c8a22a7422a593c))
* **tex:** rename duplicate label rmk:squeeze-mechanism ([80b7954](https://github.com/omega-pcf/02-odd-zeta/commit/80b7954bb49ec0bbeccccc734b4d9ecf2fb3cb5e))

### Styles

* use muted red for linkcolor across all repos ([1ce23f5](https://github.com/omega-pcf/02-odd-zeta/commit/1ce23f57e4e0d344af13b51e5059a252f4d16b4d))

## [1.6.1](https://github.com/omega-pcf/02-odd-zeta/compare/v1.6.0...v1.6.1) (2026-07-13)

### Bug Fixes

* **citation:** use CSL id as BibTeX key; fix apostol id mismatch ([a0f0d68](https://github.com/omega-pcf/02-odd-zeta/commit/a0f0d6870a642c5307d130425ff47abdbaf72847))
* **metadata:** use 𝔽₁ (double-struck) for field with one element ([b010d37](https://github.com/omega-pcf/02-odd-zeta/commit/b010d3718b379869312c75970ae1697025de5f86))
* **tex:** add hypersetup for colored hyperlinks ([ff58659](https://github.com/omega-pcf/02-odd-zeta/commit/ff586599ecff3af3c185c7795b536979be798e9f))
* **tex:** add urlcolor=blue to hypersetup ([48785e6](https://github.com/omega-pcf/02-odd-zeta/commit/48785e638465bceb49b91a4ecf39636bf9429f1b))
* **tex:** red cross-refs, blue citations (no green) ([e4cb02d](https://github.com/omega-pcf/02-odd-zeta/commit/e4cb02d65b5a192c53a34c7fd97aebb60fd2d643))
* **tex:** remove explicit hypersetup, amsart handles blue links natively ([5cbc578](https://github.com/omega-pcf/02-odd-zeta/commit/5cbc578f53ddf52ff543f2fe71ef709e72cfc5ee))

### Documentation

* remove journal prep note and sync keywords ([489c67d](https://github.com/omega-pcf/02-odd-zeta/commit/489c67dace5b3f4e07d8b0a71c5b9781ee1bfc3a))

## [1.6.0](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.8...v1.6.0) (2026-04-25)

### Features

* **zenodo:** add structured related identifiers for references with DOIs ([ba84e60](https://github.com/omega-pcf/02-odd-zeta/commit/ba84e601358b438919eb30b5d4dd446904bc9ab1))

## [1.5.8](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.7...v1.5.8) (2026-04-25)

### Bug Fixes

* **auth:** correct Luz María affiliation to TTAMAYO ([cd78442](https://github.com/omega-pcf/02-odd-zeta/commit/cd784421b4342393e6d88d03e230cb74c9729da4))

## [1.5.7](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.6...v1.5.7) (2026-04-25)

### Bug Fixes

* **bib:** remove redundant TOC entry for references ([b6b21a9](https://github.com/omega-pcf/02-odd-zeta/commit/b6b21a92a51458ef9fc32b0115dfc5362c92d576))

## [1.5.6](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.5...v1.5.6) (2026-04-25)

### Documentation

* update running head title for odd pages ([1acf681](https://github.com/omega-pcf/02-odd-zeta/commit/1acf681e32723c97606b6528d759d06f55379f9e))

## [1.5.5](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.4...v1.5.5) (2026-04-24)

### Bug Fixes

* **bib:** enable DOI and URL links in references using plainnat and natbib ([0935a95](https://github.com/omega-pcf/02-odd-zeta/commit/0935a95d57e9d54c428f0bc0ac1a3fd31e136241))
* **bib:** migrate to biblatex and biber for cleaner references ([5a3076f](https://github.com/omega-pcf/02-odd-zeta/commit/5a3076f671f04a51b0fd894ef89dd82546986e29))

## [1.5.4](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.3...v1.5.4) (2026-04-23)

### Bug Fixes

* correct keywords to match README with symbols ([7a9f3be](https://github.com/omega-pcf/02-odd-zeta/commit/7a9f3be9afd9e19fae750eb4aaa21f5c1c7309e0))

## [1.5.3](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.2...v1.5.3) (2026-04-23)

### Styles

* add extended date metadata (received, last modified, compiled) ([ca075fe](https://github.com/omega-pcf/02-odd-zeta/commit/ca075fe0b5565f0f81449506d18c2d6945e894f8))
* set Last modified date to \today for automatic updates ([b773bd6](https://github.com/omega-pcf/02-odd-zeta/commit/b773bd6b0759bfc67fad13167ac818016ead5529))

## [1.5.2](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.1...v1.5.2) (2026-04-19)

### Styles

* use shortened author list in headers to prevent overflow ([b533d8e](https://github.com/omega-pcf/02-odd-zeta/commit/b533d8e38fe95087ea413107545def1e2401a4ec))

## [1.5.1](https://github.com/omega-pcf/02-odd-zeta/compare/v1.5.0...v1.5.1) (2026-04-19)

### Refinements

* migrate to vanilla amsart class and clean up journal-specific metadata ([70fe272](https://github.com/omega-pcf/02-odd-zeta/commit/70fe272a5a4d9fd40be2153d85a054a8451f25a1))

## [1.5.0](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.16...v1.5.0) (2026-04-19)

### Features

* add author email addresses for Itzel and Luz ([e88f96c](https://github.com/omega-pcf/02-odd-zeta/commit/e88f96c8f8c4379d5057ea088ebeb850bf62d2b7))

### Bug Fixes

* resolve blank email addresses by moving ead tags outside author tags ([4f5a0f9](https://github.com/omega-pcf/02-odd-zeta/commit/4f5a0f958e70442927762a3ef7c544d55d81c269))

## [1.4.16](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.15...v1.4.16) (2026-04-19)

### Styles

* final standardization of end-matter and disclosure sections ([50edcf8](https://github.com/omega-pcf/02-odd-zeta/commit/50edcf81470dded9832f5bd5bd15ed2c89f5033e))
* restore table of contents inside frontmatter ([ff6e7cb](https://github.com/omega-pcf/02-odd-zeta/commit/ff6e7cba966f696bcfd422bc6e19a48f6143f202))

## [1.4.15](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.14...v1.4.15) (2026-04-19)

### Styles

* remove table of contents and fix font leaks in frontmatter ([4f205c9](https://github.com/omega-pcf/02-odd-zeta/commit/4f205c91936b444f82e2a9fdb35247d3d9bdca23))

### Documentation

* update journal mentions from SIGMA to CNTP ([090abf1](https://github.com/omega-pcf/02-odd-zeta/commit/090abf1dd871fef166bdb3f543f05f192c1ec8d1))

### Chores

* migrate manuscript to CNTP template ([b540a4f](https://github.com/omega-pcf/02-odd-zeta/commit/b540a4fd5c5b5b0d08f4743310882bf856ea17a3))

## [1.4.14](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.13...v1.4.14) (2026-04-18)

### Refinements

* **discussion:** synchronize golden macro in openness discussion L130-136 ([731006e](https://github.com/omega-pcf/02-odd-zeta/commit/731006ec6cad2208a21d7a02b8958753558db174))

## [1.4.13](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.12...v1.4.13) (2026-04-18)

## [1.4.12](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.11...v1.4.12) (2026-04-17)

### Bug Fixes

* resolve ambiguous antecedent in §1 and restore openproblem names ([51bc8f8](https://github.com/omega-pcf/02-odd-zeta/commit/51bc8f8ebf97ca7ae8ef905294461faee932f2bb))

## [1.4.11](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.10...v1.4.11) (2026-04-17)

## [1.4.10](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.9...v1.4.10) (2026-04-17)

### Bug Fixes

* redefine \lean macro to support automatic line breaking ([dbfb213](https://github.com/omega-pcf/02-odd-zeta/commit/dbfb213364e871f2f5f423e6d4b2f08cfd97c9ad))

## [1.4.9](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.8...v1.4.9) (2026-04-17)

### Chores

* standardize F1 keyword and synchronize metadata v1.4.8 ([a2f6ea2](https://github.com/omega-pcf/02-odd-zeta/commit/a2f6ea2ed6bc8fff83ebe547b1a363ce12a05b1e))

## [1.4.8](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.7...v1.4.8) (2026-04-17)

### Documentation

* replace 'PCF torus' with 'Apéry's constant' in keywords ([dd2b069](https://github.com/omega-pcf/02-odd-zeta/commit/dd2b0692765897a474302cdb713c690bdbeea814))

## [1.4.7](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.6...v1.4.7) (2026-04-17)

### Bug Fixes

* resolve broken cross-references ([16959e2](https://github.com/omega-pcf/02-odd-zeta/commit/16959e2f1f74a10ca5a3960ff02d9aae60ff22b5))
* resolve escaped underscore artifacts and address syntax errors ([8fb2a6c](https://github.com/omega-pcf/02-odd-zeta/commit/8fb2a6cf58e6d380d13702e71cb5b0e8a9113068))

### Styles

* simplify alpha_i notation in categorical framework ([92f6b31](https://github.com/omega-pcf/02-odd-zeta/commit/92f6b315501b736e0af8f95b485ef6cf557ca186))
* standardize Boltzmann constant to k_{\mathrm{B}} ([58ea10d](https://github.com/omega-pcf/02-odd-zeta/commit/58ea10d583bdbd7df6637abc393a058e59a3efad))

### Documentation

* update affiliation in README.md ([fb05d2d](https://github.com/omega-pcf/02-odd-zeta/commit/fb05d2db1536439c22bf1660ebf83ec19100da4f))

## [1.4.6](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.5...v1.4.6) (2026-04-17)

### Documentation

* finalize Nature dedication, Borger remark, and metadata sync script ([e3045ad](https://github.com/omega-pcf/02-odd-zeta/commit/e3045adf29b74e7ec12c4a022b4463da348fac57))

## [1.4.5](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.4...v1.4.5) (2026-04-17)

### Bug Fixes

* **manuscript:** remove duplicate Lean audit table from discussion ([885c3c3](https://github.com/omega-pcf/02-odd-zeta/commit/885c3c3c4bb4e169811c67d1f5f7e56dbb4cf43c))

### Chores

* **citation:** synchronize Zenodo metadata and bibliography ([6d96660](https://github.com/omega-pcf/02-odd-zeta/commit/6d96660e37daf26db856cc2cfe635207bf4124f0))
* **citation:** update publication year to 2026 in CSL data ([85f22fc](https://github.com/omega-pcf/02-odd-zeta/commit/85f22fc07b966e3530d8762d666d6d3efa267b8a))
* **manuscript:** fix math mode subscripts and unescape Lean identifiers ([a4c0c92](https://github.com/omega-pcf/02-odd-zeta/commit/a4c0c922f5dfc174da711061be634ef1c0e2841b))
* **manuscript:** stabilize LaTeX build and Lean audit tables ([8bc9693](https://github.com/omega-pcf/02-odd-zeta/commit/8bc96939e0b7668c255f1ec2766ab584c6e4414d))

## [1.4.4](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.3...v1.4.4) (2026-04-14)

### Refinements

* **metadata:** centralized abstracts in package.json and removed script-based sanitization ([f8be73c](https://github.com/omega-pcf/02-odd-zeta/commit/f8be73cbbea4d057c7bd231f22217bad0d3c0dca))

## [1.4.3](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.2...v1.4.3) (2026-04-14)

### Styles

* improve Zenodo reference string generation (alphabetical sorting, robust DOI/URL handling, more complete bibliographic data) ([442654e](https://github.com/omega-pcf/02-odd-zeta/commit/442654ee7a3de1040fde0b5e33c154abc178f4eb))

### Chores

* update .zenodo.json with improved reference formatting ([1e15322](https://github.com/omega-pcf/02-odd-zeta/commit/1e15322c3cbeaddd31972af1e9202fb0e797a3d6))

## [1.4.2](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.1...v1.4.2) (2026-04-14)

### Styles

* standardize first-page institution address to match 01-hilbert-polya standards ([40f6056](https://github.com/omega-pcf/02-odd-zeta/commit/40f6056c38165a2cca62d103d45436604fb2d7b4))

## [1.4.1](https://github.com/omega-pcf/02-odd-zeta/compare/v1.4.0...v1.4.1) (2026-04-13)

### Bug Fixes

* revert math style to mathbb as in manuscript source ([ce29e4a](https://github.com/omega-pcf/02-odd-zeta/commit/ce29e4af97b1f0f0cd9ebeeb7cdf33870c4ae8a5))
* use mathbf for Q in README to ensure GitHub rendering reliability ([d84d62b](https://github.com/omega-pcf/02-odd-zeta/commit/d84d62b010ac08fc4208d17fdf1afb2fca3e9b73))

### Documentation

* add research division website to author affiliations ([4d84a86](https://github.com/omega-pcf/02-odd-zeta/commit/4d84a86a966fffd00dc90d953518aeeb51947d30))
* complete repository structure in 02 README (tests and docs) ([ecf8b74](https://github.com/omega-pcf/02-odd-zeta/commit/ecf8b747a295e3e398437bbaec6cfb59a6643485))
* document release workflow in README ([c83aecc](https://github.com/omega-pcf/02-odd-zeta/commit/c83aeccf49c2f51d7a1e2e14c3cb55dd24c18ce8))
* emphasize Zenodo and auditability in release workflow; standardize build command ([3f8d92a](https://github.com/omega-pcf/02-odd-zeta/commit/3f8d92a8636cf2be887f288063b4a1385703a2a5))
* synchronize and polish README abstract and keywords with LaTeX source ([97e2291](https://github.com/omega-pcf/02-odd-zeta/commit/97e2291bbd643ef58e0b98648f2fa95cccc1bc11))

## [1.4.0](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.12...v1.4.0) (2026-04-13)

### Features

* **scripts:** restore and modernize manuscript audit tool ([c524908](https://github.com/omega-pcf/02-odd-zeta/commit/c52490826c71088e49f35f4bc74a9ca7f1b61185))

## [1.3.12](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.11...v1.3.12) (2026-04-13)

### Documentation

* reduce keywords to top 6 identifiers in 02-odd-zeta ([708cfbf](https://github.com/omega-pcf/02-odd-zeta/commit/708cfbfc7a697bcec3297c2dfef80482a88ef5a5))

## [1.3.11](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.10...v1.3.11) (2026-04-13)

### Documentation

* synchronize CITATION.cff and .zenodo.json abstract with authoritative source ([ff0c430](https://github.com/omega-pcf/02-odd-zeta/commit/ff0c4306842f22096cd4b8bb1c6acee87f296541))

## [1.3.10](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.9...v1.3.10) (2026-04-13)

### Build System

* standardizing bibliographic metadata and manuscript formatting ([ca88e88](https://github.com/omega-pcf/02-odd-zeta/commit/ca88e883ff998e49ea8e5f8e697dad01fc3e0a2a))

## [1.3.9](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.8...v1.3.9) (2026-04-12)

## [1.3.8](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.7...v1.3.8) (2026-04-12)

### Bug Fixes

* remove redundant Eq. prefix from cref in discussion chapter ([6d6c0cc](https://github.com/omega-pcf/02-odd-zeta/commit/6d6c0ccdf7534116dd35c23f239463c8bbb8ea3e))
* resolve broken references, standardize nomenclature and fix overfull hboxes in bridges and discussion chapters ([e109ef6](https://github.com/omega-pcf/02-odd-zeta/commit/e109ef61c29bd519e1b0849f53801cb2846edde4))

### Refinements

* clarify binary (0,1)-component in algebraic symmetry section ([ac70dc9](https://github.com/omega-pcf/02-odd-zeta/commit/ac70dc95b9599e2b81713d3c16003960daf4c320))

### Build System

* update document-v1.3.7.pdf and checksums after nomenclature cleanup ([1f8eba2](https://github.com/omega-pcf/02-odd-zeta/commit/1f8eba2c302da7021e68bda773bdaed315cfdae5))

## [1.3.7](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.6...v1.3.7) (2026-04-12)

### Documentation

* balanced bibliometric optimization of manuscript metadata ([c78a5e9](https://github.com/omega-pcf/02-odd-zeta/commit/c78a5e965c29b8b4c32bda4f8c4a174b690b05e9))
* optimize keyword metadata and clarify deterministic nature of PCF ([b54b3ee](https://github.com/omega-pcf/02-odd-zeta/commit/b54b3eee2e066f7fd224e17e2b9fdab4ab7b5ce2))
* provide both text and bibtex citation formats in README ([e8b28a1](https://github.com/omega-pcf/02-odd-zeta/commit/e8b28a18363da71caf86b871f05db5b6cd1048a2))
* update suggested citation in README to SIGMA preprint legend ([6392a8a](https://github.com/omega-pcf/02-odd-zeta/commit/6392a8a2042ae9cfea8c3834b0892d625a90821d))

### Chores

* stylistic polish of chapter 4, bibliometric hook adjustment, and metadata sync ([f1d4b6e](https://github.com/omega-pcf/02-odd-zeta/commit/f1d4b6ed656cfc1ba84cccfc3bd75dfa6242f699))

### Build System

* synchronize release artifacts after rebase and style polish ([5062588](https://github.com/omega-pcf/02-odd-zeta/commit/5062588a26e87d9428b9b0e76a488ccada509343))

## [1.3.6](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.5...v1.3.6) (2026-04-12)

### Bug Fixes

* **docs:** resolve overfull hboxes by using \lean macro for identifiers ([bcedbe7](https://github.com/omega-pcf/02-odd-zeta/commit/bcedbe7bc010dc7897afec14c529098a0fd785c0))

## [1.3.5](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.4...v1.3.5) (2026-04-12)

### Styles

* **refs:** standardize manuscript nomenclature to 'current study' and 'present work' ([afbdda9](https://github.com/omega-pcf/02-odd-zeta/commit/afbdda932ee2a5dab3e15637135d0b40a5cbaeb9))

## [1.3.4](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.3...v1.3.4) (2026-04-12)

### Refinements

* **bib:** finalize bibliographic integrity audit and metadata synchronization ([55c52f8](https://github.com/omega-pcf/02-odd-zeta/commit/55c52f828eb8aee1d4e773345aca900d0f8ef414))
* **bib:** harmonize bibliographic metadata with 01-hilbert-polya standards ([feac4a9](https://github.com/omega-pcf/02-odd-zeta/commit/feac4a9522b723e57930be047ef1ac7ba48ceab5))

### Chores

* **bib:** harmonize project dates and update Apostol citations ([286a8da](https://github.com/omega-pcf/02-odd-zeta/commit/286a8daf10c32325c1aa94ef0733552486494a79))

## [1.3.3](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.2...v1.3.3) (2026-04-12)

### Documentation

* audit and update classical references with verified metadata ([243bef2](https://github.com/omega-pcf/02-odd-zeta/commit/243bef2c972aef514ba1166d5a7d24f1915fcef9))
* formalize classical bibliographic citations and polish text ([e8424f9](https://github.com/omega-pcf/02-odd-zeta/commit/e8424f9d80bc810ec68eae14815094a700fde818))
* restore original short citation IDs in CSL and LaTeX ([deea205](https://github.com/omega-pcf/02-odd-zeta/commit/deea205d8251684b0b60b6ff3946c5a00173f742))

## [1.3.2](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.1...v1.3.2) (2026-04-12)

### Refinements

* **lean:** standardize identifiers and prune irrelevant definitions ([053959c](https://github.com/omega-pcf/02-odd-zeta/commit/053959cc4a997c9ce6fe84d21707d05160157ddf))

## [1.3.1](https://github.com/omega-pcf/02-odd-zeta/compare/v1.3.0...v1.3.1) (2026-04-11)

### Documentation

* standardize PDF bookmarks and refine open problem wording ([f7f66e9](https://github.com/omega-pcf/02-odd-zeta/commit/f7f66e9b073ad014a14e9a0018ea265cf7cdc74d))

## [1.3.0](https://github.com/omega-pcf/02-odd-zeta/compare/v1.2.2...v1.3.0) (2026-04-11)

### Features

* add financial/AI disclosure and synchronize identifiers with V11 ([2f71994](https://github.com/omega-pcf/02-odd-zeta/commit/2f71994b187d2fdf95d8ed988a2defba33ae4a44))

## [1.2.2](https://github.com/omega-pcf/02-odd-zeta/compare/v1.2.1...v1.2.2) (2026-04-11)

### Bug Fixes

* **authorship:** ensure metadata consistency for cross-references ([4db5ca9](https://github.com/omega-pcf/02-odd-zeta/commit/4db5ca9b32c568c8b37fb508b758315264e2cf91))
* **citation:** resolve 'others' parsing for main paper reference ([5e55cdc](https://github.com/omega-pcf/02-odd-zeta/commit/5e55cdcc18f7e4c448eafedf30287a470f653f14))

## [1.2.1](https://github.com/omega-pcf/02-odd-zeta/compare/v1.2.0...v1.2.1) (2026-04-11)

### Bug Fixes

* **docs:** replace rigid texttt with semantic lean macro for filenames ([c7b013f](https://github.com/omega-pcf/02-odd-zeta/commit/c7b013f7a6b8eee37f1188f1e7a9878300671c76))

### Styles

* refine academic tone by removing redundant '0 sorry' tags ([5b0c0ff](https://github.com/omega-pcf/02-odd-zeta/commit/5b0c0ffab4f7081c00d49c4fb7a76960594a0bb3))

### Refinements

* **citation:** harmonize metadata pipeline and resolve strict type violations ([552e56e](https://github.com/omega-pcf/02-odd-zeta/commit/552e56edb318bd442da24d7d424ced205da3e193))
* **docs:** standardize section titles to match main manuscript tone ([7d8d89e](https://github.com/omega-pcf/02-odd-zeta/commit/7d8d89e328026bb8806f8b74e98a4913b57ac363))
* **mechanisms:** enhance academic phrasing for numerical verification ([80cfa18](https://github.com/omega-pcf/02-odd-zeta/commit/80cfa182c72100956913e73ee7e89ca0f59521e2))
* **structure:** establish logical chapter-level section hierarchy ([9afb448](https://github.com/omega-pcf/02-odd-zeta/commit/9afb448ae0ff9b6b66f5238ad9773c8fdf521721))

### Chores

* **scripts:** remove legacy and orphaned development scripts ([8383a80](https://github.com/omega-pcf/02-odd-zeta/commit/8383a807a53faac7e1520f89ed7442f5db8e164b))

### Build System

* synchronize dependencies and update release artifacts ([0a6f956](https://github.com/omega-pcf/02-odd-zeta/commit/0a6f9563965901b53cfe12109bee628385e5de25))

## [1.2.0](https://github.com/omega-pcf/02-odd-zeta/compare/v1.1.3...v1.2.0) (2026-04-11)

### Features

* **citation:** synchronize metadata pipeline and harmonize dependencies ([8a31581](https://github.com/omega-pcf/02-odd-zeta/commit/8a31581dc3b010c740d16a09794f2b195cbfa888))
* **metadata:** professionalize citation synchronization pipeline ([8bfb7f6](https://github.com/omega-pcf/02-odd-zeta/commit/8bfb7f64c9afefc8231f491df9522b1f41fdbda8))

### Bug Fixes

* **metadata:** standardize Hilbert-Pólya hyphenation in CITATION.cff ([8f18e70](https://github.com/omega-pcf/02-odd-zeta/commit/8f18e70ca9e06e3fda04ff092a6f7169a85420b6))

### Refinements

* professionalize manuscript tone and synchronize facts with Hilbert-Polya ([8692551](https://github.com/omega-pcf/02-odd-zeta/commit/8692551c3ffa6ffec1b1262c17200ed3d17ed900))

### Chores

* **build:** stabilize typescript configuration and fix type errors ([a9b4bae](https://github.com/omega-pcf/02-odd-zeta/commit/a9b4bae21626f72bef693e2ad6f8b07361120ceb))
* **metadata:** stabilize bibliography pipeline and documentation parity ([b2c97d2](https://github.com/omega-pcf/02-odd-zeta/commit/b2c97d2ef01f81386bd64e8c53e433d0981a128a))

## [1.1.3](https://github.com/omega-pcf/02-odd-zeta/compare/v1.1.2...v1.1.3) (2026-04-10)

### Styles

* linkify Zenodo DOI and add vertical spacing in manuscript ([63a6c65](https://github.com/omega-pcf/02-odd-zeta/commit/63a6c6587f75a7f847e51f7498edb750acc18406))

### Chores

* **metadata:** set received date and automate updated date in ArticleDates ([511f15b](https://github.com/omega-pcf/02-odd-zeta/commit/511f15b9c2c5f7c0bebfb033a63448ab907c5cc7))
* remove M. Moreno from authors list ([5f1b3e1](https://github.com/omega-pcf/02-odd-zeta/commit/5f1b3e104546e1747b52a780f9e3a4d245f8e2a3))
* sync bibliography metadata with verified entries from 01-hilbert-polya ([0f1c2c3](https://github.com/omega-pcf/02-odd-zeta/commit/0f1c2c322fb0144df022081ca79dfc6901b3bfb6))

### Build System

* synchronize manuscript pdf after metadata update ([15d2c57](https://github.com/omega-pcf/02-odd-zeta/commit/15d2c57153c137465d33d28be118c9792c91693f))

## [1.1.2](https://github.com/omega-pcf/02-odd-zeta/compare/v1.1.1...v1.1.2) (2026-04-10)

### Chores

* update received date to April 10, 2026 ([f1c9e38](https://github.com/omega-pcf/02-odd-zeta/commit/f1c9e3812d188d6792c3b9788d2a4a1ddf2fed26))

## [1.1.1](https://github.com/omega-pcf/02-odd-zeta/compare/v1.1.0...v1.1.1) (2026-04-10)

### Documentation

* integrate Zenodo DOI in manuscript and update README metadata ([d233fc7](https://github.com/omega-pcf/02-odd-zeta/commit/d233fc797216761f7d9268962255b1295f6ed79a))

## 1.1.0 (2026-04-10)

### Features

* initial modularized manuscript structure with BibTeX and metadata sync ([d45b523](https://github.com/omega-pcf/02-odd-zeta/commit/d45b523f274ea4cb6e3f7bd28ea1b3f6964e42cd))
* **lean:** initialize lean formalization project structure ([36f1ce9](https://github.com/omega-pcf/02-odd-zeta/commit/36f1ce9c549974ba732c4211d5b6b485e486d072))

### Refinements

* audit and fix cross-references, resolve build errors, and ensure citation consistency ([35198dd](https://github.com/omega-pcf/02-odd-zeta/commit/35198dd32934a7a921e824c5ef845f8e1b0ad7fc))
