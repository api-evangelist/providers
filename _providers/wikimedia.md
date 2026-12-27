---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Wikimedia Agentic Access
  operation_count: 101
  slug: wikimedia-agentic-access
  summary_line: 101 operations · 41 acting
api_count: 2
apis:
- description: The MediaWiki REST API provides a modern RESTful interface for reading and writing wiki content including pages, revisions, file metadata, search, and content transformation between wikitext and HTML.
  name: MediaWiki REST API
  slug: mediawiki-rest-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: On-demand API
  name: Wikimedia Articles API
  phrasing_intents:
  - id: getV2ArticlesByName
    intent: Look up an article by name
    question: How do I get the text of a Wikipedia article by its name?
  - id: postV2ArticlesByName
    intent: Create articles by name
    question: How do I create a new article by its name?
  phrasing_ops: 2
  slug: wikimedia-articles-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Realtime Batch API
  name: Wikimedia Batches API
  phrasing_intents:
  - id: getV2BatchesByDateByHour
    intent: Get batch files for an hour of a date
    question: Which batch files were produced for a given hour on a day?
  - id: postV2BatchesByDateByHour
    intent: Request batch files for an hour of a date
    question: Can I request a batch file for a specific hour of a day?
  - id: getV2BatchesByDateByHourByIdentifier
    intent: Get an hourly batch by identifier
    question: What is the status of a specific hourly batch?
  - id: postV2BatchesByDateByHourByIdentifier
    intent: Create an hourly batch by identifier
    question: How do I create a batch for a specific hour with my own identifier?
  - id: headV2BatchesByDateByHourByIdentifierDownload
    intent: Check an hourly batch download
    question: What size is an hourly batch download?
  - id: getV2BatchesByDateByHourByIdentifierDownload
    intent: Download an hourly batch
    question: How do I download the data for an hourly batch?
  phrasing_ops: 6
  slug: wikimedia-batches-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: generation of citation data
  name: Wikimedia Citation API
  phrasing_intents:
  - id: getCitation
    intent: Get a citation for a DOI, PMID or URL
    question: How do I get a BibTeX citation for a DOI?
  phrasing_ops: 1
  slug: wikimedia-citation-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikimedia Codes API
  phrasing_intents:
  - id: getV2Codes
    intent: List codes
    question: What codes are available for a given language?
  - id: postV2Codes
    intent: Create codes
    question: How do I create a new code?
  - id: getV2CodesByIdentifier
    intent: Get a code by identifier
    question: How do I look up one code by its identifier?
  - id: postV2CodesByIdentifier
    intent: Create a code by identifier
    question: Can I create a code using its identifier?
  phrasing_ops: 4
  slug: wikimedia-codes-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikimedia Languages API
  phrasing_intents:
  - id: getV2Languages
    intent: List languages
    question: Which languages are available for my data exports?
  - id: postV2Languages
    intent: Create languages
    question: How do I add a new language to my account?
  - id: getV2LanguagesByIdentifier
    intent: Get a language by identifier
    question: What details are stored for a specific language?
  - id: postV2LanguagesByIdentifier
    intent: Create a language by identifier
    question: Can I create a language using its identifier?
  phrasing_ops: 4
  slug: wikimedia-languages-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: formula rendering
  name: Wikimedia Math API
  phrasing_intents:
  - id: postMediaMathCheckByType
    intent: Check and normalize a TeX formula
    question: How do I check a TeX formula for correctness and get its normalized form?
  - id: getMediaMathFormulaByHash
    intent: Get a stored formula by hash
    question: How do I retrieve a formula I previously stored by its hash?
  - id: getMediaMathRenderByFormatByHash
    intent: Render a stored formula in a format
    question: How do I render a stored formula as SVG or MathML?
  phrasing_ops: 3
  slug: wikimedia-math-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The Mobile API from Wikimedia — 3 operation(s) for mobile.
  name: Wikimedia Mobile API
  phrasing_intents:
  - id: getDataCssMobileByType
    intent: Get mobile CSS for apps
    question: What CSS does a mobile app need to render pages properly?
  - id: getDataJavascriptMobileByType
    intent: Get mobile JavaScript
    question: What JavaScript does a mobile app need to load pages?
  - id: getDataI18nByType
    intent: Get mobile internationalization info
    question: What i18n info does the mobile Page Content Service need?
  phrasing_ops: 3
  slug: wikimedia-mobile-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikimedia Namespaces API
  phrasing_intents:
  - id: getV2Namespaces
    intent: List namespace identifiers
    question: Which namespace identifiers are available for my projects?
  - id: postV2Namespaces
    intent: Create a namespace
    question: How do I create a new namespace for a project?
  - id: getV2NamespacesByIdentifier
    intent: Get a namespace by identifier
    question: What does a single namespace identifier contain?
  - id: postV2NamespacesByIdentifier
    intent: Create a namespace by identifier
    question: Can I create a namespace using its identifier?
  phrasing_ops: 4
  slug: wikimedia-namespaces-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The offline API from Wikimedia — 2 operation(s) for offline.
  name: Wikimedia Offline API
  phrasing_intents:
  - id: getPageMobileHtmlOfflineResourcesByTitle
    intent: Get mobile styles and scripts for offline viewing
    question: How do I download the styles and scripts needed to read a mobile page offline?
  - id: getPageMobileHtmlOfflineResourcesByTitleByRevision
    intent: Get mobile styles and scripts for an older revision
    question: Can I get offline resources for a page at a specific revision?
  phrasing_ops: 2
  slug: wikimedia-offline-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: page content in different formats
  name: Wikimedia Page content API
  phrasing_intents:
  - id: getPage
    intent: List the page content API entry points
    question: What entry points does the page content API offer?
  - id: getPageTitleByTitle
    intent: Get the latest revision of a page
    question: What is the latest revision ID of a Wikipedia page?
  - id: getPageTitleByTitleByRevision
    intent: Get a specific revision of a page
    question: How do I look up the edit metadata for an older revision of a page?
  - id: getPageHtmlByTitle
    intent: Get the latest HTML of a page
    question: How do I get the rendered HTML of a Wikipedia page?
  - id: getFormatRevision
    intent: Get HTML for a page at a specific revision
    question: Can I get the rendered HTML of a page as it looked at a past revision?
  - id: getPageLintByTitle
    intent: Get linter errors for a page
    question: Are there any lint errors on a Wikipedia page?
  - id: getPageLintByTitleByRevision
    intent: Get linter errors for a page at a revision
    question: Can I lint a page's markup as it was in an older revision?
  - id: getPageSummaryByTitle
    intent: Get a page summary and extract
    question: Can I get a short summary and first paragraph of a page?
  phrasing_ops: 14
  slug: wikimedia-page-content-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikimedia Projects API
  phrasing_intents:
  - id: getV2Projects
    intent: List Wikimedia Enterprise projects
    question: Which Wikimedia Enterprise projects and languages can I request?
  - id: postV2Projects
    intent: Create a Wikimedia Enterprise project
    question: How do I create a new project in Wikimedia Enterprise?
  - id: getV2ProjectsByIdentifier
    intent: Get a Wikimedia Enterprise project
    question: How do I look up one project by its identifier?
  - id: postV2ProjectsByIdentifier
    intent: Create a project by identifier
    question: Can I create a project using its identifier?
  phrasing_ops: 4
  slug: wikimedia-projects-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Private lists of selected pages
  name: Wikimedia Reading lists API
  phrasing_intents:
  - id: postDataListsSetup
    intent: Opt in to use reading lists
    question: How do I opt in to use reading lists?
  - id: postDataListsTeardown
    intent: Opt out of reading lists
    question: How do I stop using reading lists?
  - id: getDataLists
    intent: List my reading lists
    question: Which reading lists do I have?
  - id: postDataLists
    intent: Create a reading list
    question: How do I create a new reading list?
  - id: putDataListsById
    intent: Rename or edit a reading list
    question: How do I rename a reading list?
  - id: deleteDataListsById
    intent: Delete a reading list
    question: How do I delete a reading list?
  - id: postDataListsBatch
    intent: Create several reading lists at once
    question: Can I create multiple reading lists in one request?
  - id: getListEntries
    intent: List the pages in a reading list
    question: What pages are in one of my reading lists?
  phrasing_ops: 13
  slug: wikimedia-reading-lists-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: contribution recommendations
  name: Wikimedia Recommendation API
  phrasing_intents:
  - id: getDataRecommendationArticleCreationTranslationByFromLang
    intent: Recommend articles to translate
    question: Which articles in English would be good to translate into another language?
  - id: getDataRecommendationArticleCreationTranslationByFromLangBySeedArticle
    intent: Recommend articles to translate from a seed
    question: How do I find articles to translate that are related to a seed article?
  - id: getDataRecommendationArticleCreationMorelikeBySeedArticle
    intent: Recommend missing articles similar to one
    question: Which topics are related to a seed article but missing from Wikipedia?
  phrasing_ops: 3
  slug: wikimedia-recommendation-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Snapshot API
  name: Wikimedia Snapshots API
  phrasing_intents:
  - id: getV2Snapshots
    intent: List snapshot identifiers
    question: Which snapshot identifiers are available for my projects?
  - id: postV2Snapshots
    intent: Create a snapshot
    question: How do I create a new snapshot of Wikipedia data?
  - id: getV2SnapshotsByIdentifier
    intent: Get a snapshot by identifier
    question: What does a specific snapshot identifier contain?
  - id: postV2SnapshotsByIdentifier
    intent: Create a snapshot by identifier
    question: Can I create a snapshot using an identifier I already have?
  - id: headV2SnapshotsByIdentifierDownload
    intent: Get headers for a snapshot download
    question: What size and type is a snapshot download?
  - id: getV2SnapshotsByIdentifierDownload
    intent: Download a snapshot by identifier
    question: How do I download a snapshot by its identifier?
  - id: getV2SnapshotsBySnapshotIdentifierChunks
    intent: List chunks of a snapshot
    question: Which chunks make up a snapshot?
  - id: postV2SnapshotsBySnapshotIdentifierChunks
    intent: Create chunks of a snapshot
    question: How do I create chunks of a snapshot?
  phrasing_ops: 12
  slug: wikimedia-snapshots-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: (Beta) Structured Contents On-demand API
  name: Wikimedia Structured Contents API
  phrasing_intents:
  - id: getV2StructuredContentsByName
    intent: Get structured content by name
    question: Can I fetch the structured content for a Wikipedia article by its name?
  - id: postV2StructuredContentsByName
    intent: Create structured content by name
    question: How do I create structured content for a new article?
  phrasing_ops: 2
  slug: wikimedia-structured-contents-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: (BETA) Structured Contents Snapshot API
  name: Wikimedia Structured Snapshots API
  phrasing_intents:
  - id: getV2SnapshotsStructuredContents
    intent: List structured content snapshots
    question: Which structured content snapshots are available?
  - id: postV2SnapshotsStructuredContents
    intent: Create a structured content snapshot
    question: How do I create a structured content snapshot?
  - id: getV2SnapshotsStructuredContentsByIdentifier
    intent: Get a structured content snapshot
    question: What's in a structured content snapshot?
  - id: postV2SnapshotsStructuredContentsByIdentifier
    intent: Create a structured content snapshot by identifier
    question: Can I create a structured content snapshot using its identifier?
  - id: headV2SnapshotsStructuredContentsByIdentifierDownload
    intent: Check a structured content snapshot download
    question: What size is a structured content snapshot download?
  - id: getV2SnapshotsStructuredContentsByIdentifierDownload
    intent: Download a structured content snapshot
    question: How do I download a structured content snapshot?
  phrasing_ops: 6
  slug: wikimedia-structured-snapshots-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The Talk pages API from Wikimedia — 2 operation(s) for talk pages.
  name: Wikimedia Talk pages API
  phrasing_intents:
  - id: getPageTalkByTitle
    intent: Get the talk page for a page
    question: How do I read the discussion page for a Wikipedia article?
  - id: getPageTalkByTitleByRevision
    intent: Get a page's talk page at a revision
    question: Can I read the talk page for a page as it was at a past revision?
  phrasing_ops: 2
  slug: wikimedia-talk-pages-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: convert content between HTML and Wikitext
  name: Wikimedia Transforms API
  phrasing_intents:
  - id: postTransformHtmlToWikitext
    intent: Convert Parsoid HTML back to wikitext
    question: How do I turn Parsoid's HTML output back into wikitext for a page?
  - id: postTransformHtmlToWikitextByTitle
    intent: Convert HTML to wikitext for a page
    question: How do I convert the HTML of a specific page back to wikitext?
  - id: postTransformHtmlToWikitextByTitleByRevision
    intent: Convert HTML to wikitext for a page revision
    question: How do I convert the HTML of an older revision of a page back to wikitext?
  - id: postTransformWikitextToHtml
    intent: Convert wikitext to HTML
    question: How do I render wikitext as HTML?
  - id: postTransformWikitextToHtmlByTitle
    intent: Render wikitext to HTML for a page
    question: How do I get the rendered HTML of a page from its wikitext?
  - id: postTransformWikitextToHtmlByTitleByRevision
    intent: Render wikitext to HTML for an older revision
    question: Can I render wikitext from a specific past revision of a page to HTML?
  - id: postTransformWikitextToLint
    intent: Lint wikitext for errors
    question: How do I check wikitext for parsing errors before saving it?
  - id: postTransformWikitextToLintByTitle
    intent: Lint wikitext for a page
    question: How do I lint the wikitext of a specific page?
  phrasing_ops: 10
  slug: wikimedia-transforms-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The wikidata API from Wikimedia — 3 operation(s) for wikidata.
  name: Wikimedia Wikidata API
  phrasing_intents:
  - id: getV2WikidataItemsByIdentifier
    intent: Get a Wikidata item
    question: How do I look up a Wikidata item by its Q-number?
  - id: postV2WikidataItemsByIdentifier
    intent: Create a Wikidata item
    question: Can I create a new Wikidata item through the API?
  - id: getV2WikidataPropertiesByIdentifier
    intent: Get a Wikidata property
    question: How do I look up a Wikidata property by its P-number?
  - id: postV2WikidataPropertiesByIdentifier
    intent: Create a Wikidata property
    question: Can I create a new Wikidata property through the API?
  - id: getV2WikidataLabelsByIdentifier
    intent: Get a Wikidata label
    question: How do I get the label of a Wikidata item or property?
  - id: postV2WikidataLabelsByIdentifier
    intent: Create a Wikidata label
    question: Can I create a new Wikidata label through the API?
  phrasing_ops: 6
  slug: wikimedia-wikidata-api
artifact_total: 148
collections:
- collection_type: open
  name: Wikimedia Enterprise API spec articles API
  slug: open-wikimedia-articles-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles batches API
  slug: open-wikimedia-batches-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Citation API
  slug: open-wikimedia-citation-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles codes API
  slug: open-wikimedia-codes-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles languages API
  slug: open-wikimedia-languages-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Math API
  slug: open-wikimedia-math-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Mobile API
  slug: open-wikimedia-mobile-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles namespaces API
  slug: open-wikimedia-namespaces-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles offline API
  slug: open-wikimedia-offline-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Page content API
  slug: open-wikimedia-page-content-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles projects API
  slug: open-wikimedia-projects-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Reading lists API
  slug: open-wikimedia-reading-lists-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Recommendation API
  slug: open-wikimedia-recommendation-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles snapshots API
  slug: open-wikimedia-snapshots-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles structured-contents API
  slug: open-wikimedia-structured-contents-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles structured-snapshots API
  slug: open-wikimedia-structured-snapshots-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Talk pages API
  slug: open-wikimedia-talk-pages-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles Transforms API
  slug: open-wikimedia-transforms-api
- collection_type: open
  name: Wikimedia Enterprise API spec articles wikidata API
  slug: open-wikimedia-wikidata-api
common:
- group: design
  href: https://artifacts.apis.io/wikimedia/rules/wikimedia-rules.yml
  title: ''
  type: Spectral
  url: rules/wikimedia-rules.yml
- group: design
  href: https://artifacts.apis.io/wikimedia/rules/wikimedia-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wikimedia-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wikimedia/json-ld/wikimedia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wikimedia-context.jsonld
- group: design
  href: https://artifacts.apis.io/wikimedia/vocabulary/wikimedia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wikimedia-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wikimedia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wikimedia/data-model/wikimedia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wikimedia-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mediawiki.org/wiki/Reporting_security_bugs
- group: design
  href: https://artifacts.apis.io/wikimedia/errors/wikimedia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wikimedia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wikimedia/conformance/wikimedia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wikimedia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia/well-known/wikimedia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikimedia-security.txt
- group: auth
  href: https://artifacts.apis.io/wikimedia/well-known/wikimedia-foundation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wikimedia-foundation-security.txt
- group: agent
  href: https://artifacts.apis.io/wikimedia/well-known/wikimedia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wikimedia-well-known.yml
- group: other
  href: https://artifacts.apis.io/wikimedia/hosts/wikimedia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wikimedia-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mediawiki.org/
- group: other
  href: https://artifacts.apis.io/wikimedia/capabilities/wikimedia-capability-edges.yml
  title: Wikimedia Business Capability Map
  type: CapabilityMap
  url: capabilities/wikimedia-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wikimedia/plans/wikimedia-enterprise.yml
  title: ''
  type: Plans
  url: plans/wikimedia-enterprise.yml
- group: operate
  href: https://artifacts.apis.io/wikimedia/rate-limits/mediawiki-action-api.yml
  title: ''
  type: RateLimits
  url: rate-limits/mediawiki-action-api.yml
- group: commercial
  href: https://artifacts.apis.io/wikimedia/finops/wikimedia-enterprise.yml
  title: ''
  type: FinOps
  url: finops/wikimedia-enterprise.yml
- group: agent
  href: https://artifacts.apis.io/wikimedia/agentic-access/wikimedia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wikimedia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia/security/wikimedia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wikimedia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia/security/wikimedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikimedia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wikimedia/authentication/wikimedia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wikimedia-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.mediawiki.org/wiki/API:Main_page
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundation.wikimedia.org/wiki/Privacy_policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.wikimediastatus.net/
- group: company
  title: ''
  type: Blog
  url: https://wikimediafoundation.org/news/
- group: operate
  title: ''
  type: Community
  url: https://www.mediawiki.org/wiki/Communication
- group: other
  title: ''
  type: Licensing
  url: https://creativecommons.org/licenses/by-sa/4.0/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mediawiki.org/wiki/API:Tutorial
- group: other
  title: ''
  type: BugTracker
  url: https://phabricator.wikimedia.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/wikimedia
- group: other
  href: https://artifacts.apis.io/wikimedia/privacy/wikimedia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wikimedia-privacy-policy.yml
created: '2026-06-13'
description: Wikimedia provides REST APIs for accessing Wikipedia, Wikidata, Commons, and other Wikimedia project content including page summaries, search, media files, page revision history, and usage metrics. The suite includes the MediaWiki Action API for bot and edit operations, the MediaWiki REST API for modern content access, and the Wikimedia Enterprise API for commercial-scale high-volume data reuse across 920+ datasets and 360+ languages.
examples:
- key_count: 10
  name: Enterprise Article
  slug: enterprise-article
- key_count: 7
  name: Enterprise Snapshot
  slug: enterprise-snapshot
- key_count: 3
  name: Media List
  slug: media-list
- key_count: 4
  name: Page Revision
  slug: page-revision
- key_count: 18
  name: Page Summary
  slug: page-summary
finops:
- has_sources: true
  method: derived
  name: Wikimedia Enterprise
  primary_unit: ''
  service_category: ''
  slug: wikimedia-enterprise
  template: true
image: https://upload.wikimedia.org/wikipedia/commons/thumb/8/81/Wikimedia-logo.svg/240px-Wikimedia-logo.svg.png
json_schemas:
- name: article
  property_count: 20
  slug: article
- name: article_body
  property_count: 2
  slug: article_body
- name: article_namespace
  property_count: 1
  slug: article_namespace
- name: batch
  property_count: 7
  slug: batch
- name: category
  property_count: 2
  slug: category
- name: citation
  property_count: 3
  slug: citation
- name: code
  property_count: 3
  slug: code
- name: cx_dict
  property_count: 2
  slug: cx_dict
- name: cx_mt
  property_count: 1
  slug: cx_mt
- name: editor
  property_count: 7
  slug: editor
- name: entity
  property_count: 2
  slug: entity
- name: error
  property_count: 2
  slug: error
- name: event
  property_count: 3
  slug: event
- name: filter
  property_count: 2
  slug: filter
- name: image
  property_count: 10
  slug: image
- name: language
  property_count: 4
  slug: language
- name: license
  property_count: 3
  slug: license
- name: link
  property_count: 3
  slug: link
- name: list_entry
  property_count: 5
  slug: list_entry_read
- name: list_entry_write
  property_count: 2
  slug: list_entry_write
- name: list
  property_count: 5
  slug: list_read
- name: list
  property_count: 2
  slug: list_write
- name: listing
  property_count: 2
  slug: listing
- name: maintenance_tags
  property_count: 4
  slug: maintenance_tags
- name: media_item
  property_count: 6
  slug: media_item
- name: media_list
  property_count: 3
  slug: media_list
- name: morelike_result
  property_count: 0
  slug: morelike_result
- name: namespace
  property_count: 3
  slug: namespace
- name: originalimage
  property_count: 3
  slug: originalimage
- name: part
  property_count: 8
  slug: part
- name: problem
  property_count: 4
  slug: problem
- name: project
  property_count: 5
  slug: project
- name: protection
  property_count: 3
  slug: protection
- name: recommendation_result
  property_count: 2
  slug: recommendation_result
- name: redirect
  property_count: 2
  slug: redirect
- name: reference
  property_count: 7
  slug: reference
- name: referenceneed
  property_count: 1
  slug: referenceneed
- name: referencerisk
  property_count: 1
  slug: referencerisk
- name: result
  property_count: 3
  slug: result
- name: revertrisk
  property_count: 2
  slug: revertrisk
- name: revision
  property_count: 2
  slug: revision
- name: revisionIdentifier
  property_count: 2
  slug: revisionIdentifier
- name: revisionInfo
  property_count: 12
  slug: revisionInfo
- name: revisions
  property_count: 1
  slug: revisions
- name: scores
  property_count: 3
  slug: scores
- name: size
  property_count: 2
  slug: size
- name: snapshot
  property_count: 8
  slug: snapshot
- name: structured-content
  property_count: 18
  slug: structured-content
- name: summary
  property_count: 13
  slug: summary
- name: table
  property_count: 4
  slug: table
- name: template
  property_count: 2
  slug: template
- name: thumbnail
  property_count: 3
  slug: thumbnail
- name: titles_set
  property_count: 3
  slug: titles_set
- name: version
  property_count: 9
  slug: version
- name: visibility
  property_count: 3
  slug: visibility
- name: wikidata_article
  property_count: 13
  slug: wikidata_article
- name: wikidata_entity
  property_count: 7
  slug: wikidata_entity
- name: wikidata_entity_property
  property_count: 3
  slug: wikidata_entity_property
- name: wikidata_entity_qualifier
  property_count: 2
  slug: wikidata_entity_qualifier
- name: wikidata_entity_reference_part
  property_count: 2
  slug: wikidata_entity_reference_part
- name: wikidata_entity_statement_reference
  property_count: 2
  slug: wikidata_entity_statement_reference
- name: wikidata_entity_value
  property_count: 4
  slug: wikidata_entity_value
- name: wikidata_labels
  property_count: 0
  slug: wikidata_labels
- name: wikidata_sitelinks
  property_count: 3
  slug: wikidata_sitelinks
- name: wikidata_statement
  property_count: 6
  slug: wikidata_statement
- name: wikidata_statements
  property_count: 0
  slug: wikidata_statements
- name: article
  property_count: 20
  slug: wikimedia-article
- name: batch
  property_count: 7
  slug: wikimedia-batch
- name: code
  property_count: 3
  slug: wikimedia-code
- name: filter
  property_count: 2
  slug: wikimedia-filter
- name: language
  property_count: 4
  slug: wikimedia-language
- name: list_entry
  property_count: 5
  slug: wikimedia-list-entry-read
- name: list_entry_write
  property_count: 2
  slug: wikimedia-list-entry-write
- name: list
  property_count: 5
  slug: wikimedia-list-read
- name: list
  property_count: 2
  slug: wikimedia-list-write
- name: listing
  property_count: 2
  slug: wikimedia-listing
- name: media_list
  property_count: 3
  slug: wikimedia-media-list
- name: morelike_result
  property_count: 0
  slug: wikimedia-morelike-result
- name: namespace
  property_count: 3
  slug: wikimedia-namespace
- name: project
  property_count: 5
  slug: wikimedia-project
- name: recommendation_result
  property_count: 2
  slug: wikimedia-recommendation-result
- name: result
  property_count: 3
  slug: wikimedia-result
- name: revision
  property_count: 2
  slug: wikimedia-revision
- name: snapshot
  property_count: 8
  slug: wikimedia-snapshot
- name: structured-content
  property_count: 18
  slug: wikimedia-structured-content
- name: summary
  property_count: 13
  slug: wikimedia-summary
- name: wikidata_article
  property_count: 13
  slug: wikimedia-wikidata-article
- name: wikidata_labels
  property_count: 0
  slug: wikimedia-wikidata-labels
jsonld:
- class_count: 40
  name: Wikimedia Context
  property_count: 3
  slug: wikimedia-context
layout: provider
modified: '2026-06-13'
name: Wikimedia
nav: Providers
network: true
overview: 'Wikimedia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Articles API, Batches API, Citation API, and 17 more. Tagged areas include Wikipedia, Wikimedia, Encyclopedia, Open Knowledge, and Content.


  The Wikimedia catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Wikimedia''s developer surface includes documentation, authentication, developer portal, engineering blog, getting-started guide, GitHub presence, and 26 more developer resources.'
plans:
- name: Wikimedia Enterprise
  plan_count: 2
  slug: wikimedia-enterprise
random_paper: 28
rate_limits:
- limit_count: 4
  name: Mediawiki Action Api
  slug: mediawiki-action-api
- limit_count: 2
  name: Mediawiki Rest Api
  slug: mediawiki-rest-api
- limit_count: 6
  name: Wikimedia Enterprise Api
  slug: wikimedia-enterprise-api
- limit_count: 0
  name: Wikimedia Rest Api
  slug: wikimedia-rest-api
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wikimedia — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wikimedia-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Wikimedia API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: wikimedia-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.52
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 50.6
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 52.6
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wikimedia/wikimedia-2026-06-20T201454.png
security:
- kind: authentication
  name: Wikimedia Authentication
  slug: wikimedia-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wikimedia Domain Security
  slug: wikimedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wikimedia Vulnerability Disclosure
  slug: wikimedia-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: wikimedia-reading-lists-create-and-populate
  slug: wikimedia-reading-lists-create-and-populate
  url: https://artifacts.apis.io/wikimedia/skills/wikimedia-reading-lists-create-and-populate.md
- name: wikimedia-structured-contents-create-and-retrieve
  slug: wikimedia-structured-contents-create-and-retrieve
  url: https://artifacts.apis.io/wikimedia/skills/wikimedia-structured-contents-create-and-retrieve.md
- name: wikimedia-wikidata-create-and-retrieve-item
  slug: wikimedia-wikidata-create-and-retrieve-item
  url: https://artifacts.apis.io/wikimedia/skills/wikimedia-wikidata-create-and-retrieve-item.md
slug: wikimedia
tags:
- Wikipedia
- Wikimedia
- Encyclopedia
- Open Knowledge
- Content
- Search
- Reference
website: https://www.mediawiki.org/wiki/API:Main_page
---
