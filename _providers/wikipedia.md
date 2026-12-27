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
    agent_skills: false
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 1
  name: Wikipedia / MediaWiki Agentic Access
  operation_count: 124
  slug: wikipedia-agentic-access
  summary_line: 124 operations · 46 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: On-demand API
  name: Wikipedia / MediaWiki articles API
  phrasing_intents:
  - id: getV2ArticlesByName
    intent: Get an article by name
    question: How do I fetch the full text of a Wikipedia article by its name?
  - id: postV2ArticlesByName
    intent: Create an article by name
    question: How do I create a new article on a wiki by its name?
  phrasing_ops: 2
  slug: wikipedia-articles-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Realtime Batch API
  name: Wikipedia / MediaWiki batches API
  phrasing_intents:
  - id: getV2BatchesByDateByHour
    intent: List Enterprise batch jobs for an hour
    question: Which batch jobs were created on a given date and hour of the day?
  - id: postV2BatchesByDateByHour
    intent: Submit batch jobs for an hour
    question: How do I submit new batches for a particular date and hour of the day?
  - id: getV2BatchesByDateByHourByIdentifier
    intent: Get an hourly batch by identifier
    question: What is in a specific hourly batch?
  - id: postV2BatchesByDateByHourByIdentifier
    intent: Create an hourly batch by identifier
    question: How do I create a batch with a specific identifier for an hour?
  - id: headV2BatchesByDateByHourByIdentifierDownload
    intent: Check an hourly batch download
    question: How big is an hourly batch download?
  - id: getV2BatchesByDateByHourByIdentifierDownload
    intent: Download an hourly batch
    question: How do I download the data in an hourly batch?
  phrasing_ops: 6
  slug: wikipedia-batches-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: generation of citation data
  name: Wikipedia / MediaWiki Citation API
  phrasing_intents:
  - id: getCitation
    intent: Get a citation for an article
    question: How do I generate a citation for a Wikipedia article by its URL?
  phrasing_ops: 1
  slug: wikipedia-citation-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikipedia / MediaWiki Codes API
  phrasing_intents:
  - id: getV2Codes
    intent: List codes
    question: What codes are available for a given language?
  - id: postV2Codes
    intent: Create codes
    question: How do I create a new code entry?
  - id: getV2CodesByIdentifier
    intent: Get a code by identifier
    question: What does a particular code entry contain?
  - id: postV2CodesByIdentifier
    intent: Create a code by identifier
    question: Can I create a code using its identifier?
  phrasing_ops: 4
  slug: wikipedia-codes-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikipedia / MediaWiki Languages API
  phrasing_intents:
  - id: getV2Languages
    intent: List languages
    question: Which languages are available for my projects?
  - id: postV2Languages
    intent: Create languages
    question: How do I add a new language to my projects?
  - id: getV2LanguagesByIdentifier
    intent: Get a language
    question: How do I look up one language by its identifier?
  - id: postV2LanguagesByIdentifier
    intent: Create a language by identifier
    question: Can I create a language using its identifier?
  phrasing_ops: 4
  slug: wikipedia-languages-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: formula rendering
  name: Wikipedia / MediaWiki Math API
  phrasing_intents:
  - id: postMediaMathCheckByType
    intent: Check and normalize a TeX formula
    question: How do I check whether a TeX formula is valid and get its normalized form?
  - id: getMediaMathFormulaByHash
    intent: Get a stored formula by hash
    question: How do I retrieve a formula I stored earlier by its hash?
  - id: getMediaMathRenderByFormatByHash
    intent: Render a stored formula in a format
    question: How do I render a stored formula as SVG or MathML?
  phrasing_ops: 3
  slug: wikipedia-math-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The Mobile API from Wikipedia / MediaWiki — 3 operation(s) for mobile.
  name: Wikipedia / MediaWiki Mobile API
  phrasing_intents:
  - id: getDataCssMobileByType
    intent: Get mobile CSS for apps
    question: What CSS does a mobile app need to render pages?
  - id: getDataJavascriptMobileByType
    intent: Get mobile JavaScript for apps
    question: What JavaScript does a mobile app need to render pages?
  - id: getDataI18nByType
    intent: Get internationalization info for mobile
    question: What internationalization info does a mobile app need?
  phrasing_ops: 3
  slug: wikipedia-mobile-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikipedia / MediaWiki Namespaces API
  phrasing_intents:
  - id: getV2Namespaces
    intent: List namespaces
    question: Which namespaces are available for my projects?
  - id: postV2Namespaces
    intent: Create namespaces
    question: How do I create a new namespace?
  - id: getV2NamespacesByIdentifier
    intent: Get a namespace by identifier
    question: How do I look up one namespace by its identifier?
  - id: postV2NamespacesByIdentifier
    intent: Create a namespace by identifier
    question: Can I create a namespace using its identifier?
  phrasing_ops: 4
  slug: wikipedia-namespaces-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The offline API from Wikipedia / MediaWiki — 2 operation(s) for offline.
  name: Wikipedia / MediaWiki Offline API
  phrasing_intents:
  - id: getPageMobileHtmlOfflineResourcesByTitle
    intent: Get styles and scripts for offline mobile pages
    question: How do I get the CSS and JS needed to view a Wikipedia page offline on mobile?
  - id: getPageMobileHtmlOfflineResourcesByTitleByRevision
    intent: Get offline resources for a page revision
    question: Can I get offline mobile resources for an older revision of a page?
  phrasing_ops: 2
  slug: wikipedia-offline-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: page content in different formats
  name: Wikipedia / MediaWiki Page content API
  phrasing_intents:
  - id: getPage
    intent: List the REST API entry points
    question: What entry points does the Wikimedia REST API offer?
  - id: getPageTitleByTitle
    intent: Get the latest revision of a page
    question: What is the latest revision ID of a Wikipedia page?
  - id: getPageTitleByTitleByRevision
    intent: Get a specific revision of a page
    question: Can I look up the metadata for an older revision of a page?
  - id: getPageHtmlByTitle
    intent: Get the latest HTML of a page
    question: How do I get the rendered HTML of a Wikipedia page?
  - id: getFormatRevision
    intent: Get HTML for a page at a revision
    question: Can I get the HTML of a page as it looked at a past revision?
  - id: getPageLintByTitle
    intent: Get linter errors for a page
    question: What syntax errors does the linter find on a page?
  - id: getPageLintByTitleByRevision
    intent: Get linter errors for a page at a revision
    question: Are there linter errors on a page in an older revision?
  - id: getPageSummaryByTitle
    intent: Get a page's summary and extract
    question: What is the first paragraph of a Wikipedia page?
  phrasing_ops: 14
  slug: wikipedia-page-content-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Metadata
  name: Wikipedia / MediaWiki Projects API
  phrasing_intents:
  - id: getV2Projects
    intent: List projects
    question: Which Wikimedia Enterprise projects exist?
  - id: postV2Projects
    intent: Create projects
    question: How do I create a new project?
  - id: getV2ProjectsByIdentifier
    intent: Get a project by identifier
    question: How do I look up one project by its identifier?
  - id: postV2ProjectsByIdentifier
    intent: Create a project by identifier
    question: Can I create a project using its identifier?
  phrasing_ops: 4
  slug: wikipedia-projects-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Private lists of selected pages
  name: Wikipedia / MediaWiki Reading lists API
  phrasing_intents:
  - id: postDataListsSetup
    intent: Opt in to reading lists
    question: How do I enable reading lists for my account?
  - id: postDataListsTeardown
    intent: Opt out of reading lists
    question: How do I stop using reading lists entirely?
  - id: getDataLists
    intent: List my reading lists
    question: What reading lists have I created?
  - id: postDataLists
    intent: Create a reading list
    question: How do I create a new empty reading list?
  - id: putDataListsById
    intent: Rename or edit a reading list
    question: How do I rename a reading list I already have?
  - id: deleteDataListsById
    intent: Delete a reading list
    question: How do I delete a reading list?
  - id: postDataListsBatch
    intent: Create several reading lists at once
    question: Can I create multiple reading lists in one request?
  - id: getListEntries
    intent: List the pages in a reading list
    question: Which pages are in one of my reading lists?
  phrasing_ops: 13
  slug: wikipedia-reading-lists-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: contribution recommendations
  name: Wikipedia / MediaWiki Recommendation API
  phrasing_intents:
  - id: getDataRecommendationArticleCreationTranslationByFromLang
    intent: Recommend articles to translate into a language
    question: Which articles in English are missing from the French Wikipedia?
  - id: getDataRecommendationArticleCreationTranslationByFromLangBySeedArticle
    intent: Recommend articles to translate from a seed article
    question: What articles similar to a given one should be translated into another language?
  - id: getDataRecommendationArticleCreationMorelikeBySeedArticle
    intent: Recommend missing articles similar to a seed
    question: Can I find articles that are missing from our language Wikipedia but similar to one I name?
  phrasing_ops: 3
  slug: wikipedia-recommendation-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Snapshot API
  name: Wikipedia / MediaWiki Snapshots API
  phrasing_intents:
  - id: getV2Snapshots
    intent: List snapshot identifiers
    question: Which snapshot identifiers are available for my Enterprise account?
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
    intent: Download a snapshot
    question: How do I download a snapshot by its identifier?
  - id: getV2SnapshotsBySnapshotIdentifierChunks
    intent: List chunks of a snapshot
    question: Which chunks make up a snapshot?
  - id: postV2SnapshotsBySnapshotIdentifierChunks
    intent: Create chunks of a snapshot
    question: Can I create snapshot chunks by identifier?
  phrasing_ops: 12
  slug: wikipedia-snapshots-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: (Beta) Structured Contents On-demand API
  name: Wikipedia / MediaWiki Structured Contents API
  phrasing_intents:
  - id: getV2StructuredContentsByName
    intent: Get structured content by article name
    question: How do I get the structured content of a Wikipedia article by name?
  - id: postV2StructuredContentsByName
    intent: Create structured content by article name
    question: How do I create structured content for a new article by name?
  phrasing_ops: 2
  slug: wikipedia-structured-contents-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: (BETA) Structured Contents Snapshot API
  name: Wikipedia / MediaWiki Structured Snapshots API
  phrasing_intents:
  - id: getV2SnapshotsStructuredContents
    intent: List structured content snapshots
    question: Which structured content snapshots are available for my projects and languages?
  - id: postV2SnapshotsStructuredContents
    intent: Create structured content snapshots
    question: How do I generate structured content snapshots for specific projects?
  - id: getV2SnapshotsStructuredContentsByIdentifier
    intent: Get a structured content snapshot
    question: How do I fetch one structured content snapshot by its identifier?
  - id: postV2SnapshotsStructuredContentsByIdentifier
    intent: Get structured contents from a structured contents snapshot
    question: Can I download structured data from a structured contents snapshot?
  - id: headV2SnapshotsStructuredContentsByIdentifierDownload
    intent: Get structured content snapshot download headers
    question: What size and type is a structured content snapshot download?
  - id: getV2SnapshotsStructuredContentsByIdentifierDownload
    intent: Download a structured content snapshot
    question: How do I download a structured content snapshot file?
  phrasing_ops: 6
  slug: wikipedia-structured-snapshots-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The Talk pages API from Wikipedia / MediaWiki — 2 operation(s) for talk pages.
  name: Wikipedia / MediaWiki Talk pages API
  phrasing_intents:
  - id: getPageTalkByTitle
    intent: Get the talk page for a page
    question: What discussion is on the talk page of a Wikipedia article?
  - id: getPageTalkByTitleByRevision
    intent: Get a page's talk page at a revision
    question: Can I read the talk page for a page as it was at an older revision?
  phrasing_ops: 2
  slug: wikipedia-talk-pages-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Wikitext <-> HTML transformation
  name: Wikipedia / MediaWiki Transforms API
  phrasing_intents:
  - id: postTransformHtmlToWikitext
    intent: Convert Parsoid HTML back to wikitext
    question: How do I turn Parsoid-rendered HTML back into wikitext?
  - id: postTransformHtmlToWikitextByTitle
    intent: Convert HTML to wikitext for a page
    question: Can I convert HTML back to wikitext for a specific page title?
  - id: postTransformHtmlToWikitextByTitleByRevision
    intent: Convert Parsoid HTML back to wikitext
    question: How do I turn a rendered Parsoid HTML version of a page back into wikitext?
  - id: postTransformWikitextToHtml
    intent: Convert wikitext to HTML
    question: How do I render wikitext as HTML?
  - id: postTransformWikitextToHtmlByTitle
    intent: Render wikitext into HTML
    question: How do I render wikitext into HTML to preview it?
  - id: postTransformWikitextToHtmlByTitleByRevision
    intent: Render wikitext of a revision into HTML
    question: How do I preview a specific past revision of a page as HTML?
  - id: postTransformWikitextToLint
    intent: Lint wikitext for errors
    question: How do I check wikitext for lint errors before saving it?
  - id: postTransformWikitextToLintByTitle
    intent: Lint wikitext for a page
    question: Can I lint wikitext against a page's context?
  phrasing_ops: 10
  slug: wikipedia-transforms-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: The wikidata API from Wikipedia / MediaWiki — 3 operation(s) for wikidata.
  name: Wikipedia / MediaWiki Wikidata API
  phrasing_intents:
  - id: getV2WikidataItemsByIdentifier
    intent: Get a Wikidata item
    question: What does a Wikidata item Q42 contain?
  - id: postV2WikidataItemsByIdentifier
    intent: Create a Wikidata item
    question: How do I create a new Wikidata item?
  - id: getV2WikidataPropertiesByIdentifier
    intent: Get a Wikidata property
    question: What does a Wikidata property P31 describe?
  - id: postV2WikidataPropertiesByIdentifier
    intent: Create a Wikidata property
    question: How do I create a new Wikidata property?
  - id: getV2WikidataLabelsByIdentifier
    intent: Get a Wikidata label
    question: What label is attached to a Wikidata item or property?
  - id: postV2WikidataLabelsByIdentifier
    intent: Create a Wikidata label
    question: How do I create a Wikidata label for an item or property?
  phrasing_ops: 6
  slug: wikipedia-wikidata-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Create/modify page content (action=edit)
  name: Wikipedia / MediaWiki Edit API
  phrasing_intents:
  - id: callActionApiPost
    intent: Edit or upload content via the Action API
    question: How do I edit a page through the Action API with a CSRF token?
  phrasing_ops: 1
  slug: wikipedia-edit-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Media file metadata
  name: Wikipedia / MediaWiki Files API
  phrasing_intents:
  - id: getFile
    intent: Get a file's metadata and download links
    question: Where can I download a file from Wikimedia Commons?
  phrasing_ops: 1
  slug: wikipedia-files-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Page revision history and edit statistics
  name: Wikipedia / MediaWiki History API
  phrasing_intents:
  - id: getPageHistory
    intent: Get a page's edit history
    question: Who edited a Wikipedia page and when?
  - id: getPageHistoryCounts
    intent: Count edits to a page by category
    question: How many edits has a page had in total?
  phrasing_ops: 2
  slug: wikipedia-history-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Page relationships - language and media links
  name: Wikipedia / MediaWiki Links API
  phrasing_intents:
  - id: getPageLanguageLinks
    intent: Get interlanguage links for a page
    question: Which other-language pages cover the same topic as this one?
  - id: getPageMediaLinks
    intent: List media files on a page
    question: What images or videos are used on a Wikipedia page?
  phrasing_ops: 2
  slug: wikipedia-links-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  description: Page metadata, HTML, source, create, update
  name: Wikipedia / MediaWiki Pages API
  phrasing_intents:
  - id: getPage
    intent: Get a wiki page's wikitext
    question: How do I read the wikitext of a Wikipedia page?
  - id: updatePage
    intent: Edit or create a wiki page
    question: How do I edit an existing Wikipedia page?
  - id: getPageBare
    intent: Get a page's metadata without its content
    question: How do I get a page's metadata without its wikitext?
  - id: getPageHtml
    intent: Get a page rendered as HTML
    question: How do I get the rendered HTML of a Wikipedia page?
  - id: getPageWithHtml
    intent: Get a page's metadata and HTML together
    question: Can I fetch both a page's metadata and its rendered HTML in one call?
  - id: createPage
    intent: Create a new wiki page
    question: How do I create a new Wikipedia page?
  phrasing_ops: 6
  slug: wikipedia-pages-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  conformant_ops: 1
  description: Read-only data retrieval (action=query) — pages, revisions, links, search
  name: Wikipedia / MediaWiki Query API
  phrasing_intents:
  - id: callActionApiGet
    intent: Run a MediaWiki Action API call
    question: How do I fetch page information from a MediaWiki site?
  phrasing_ops: 1
  slug: wikipedia-query-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  conformant_ops: 3
  description: Individual revision retrieval and comparison
  name: Wikipedia / MediaWiki Revisions API
  phrasing_intents:
  - id: getRevision
    intent: Get a revision with its rendered HTML
    question: How do I see what a revision looked like rendered as HTML?
  - id: getRevisionBare
    intent: Get only a revision's metadata
    question: Can I fetch just the metadata of a revision without its source?
  - id: getRevisionSource
    intent: Get a revision's wikitext source
    question: Where do I read the raw wikitext of a revision?
  - id: getRevisionHtml
    intent: Get a revision rendered as HTML
    question: How do I get the rendered HTML of a revision?
  - id: getRevisionWithHtml
    intent: Get a revision's metadata and rendered HTML
    question: Can I get both the metadata and rendered HTML of a revision in one call?
  - id: compareRevisions
    intent: Compare two revisions of a page
    question: How do I see the differences between two revisions of the same page?
  phrasing_ops: 6
  slug: wikipedia-revisions-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  conformant_ops: 2
  description: Title and full-text search
  name: Wikipedia / MediaWiki Search API
  phrasing_intents:
  - id: searchPages
    intent: Search page titles and content
    question: How do I find pages that mention a given term across the wiki?
  - id: searchTitles
    intent: Autocomplete page titles
    question: What page titles start with a given prefix?
  phrasing_ops: 2
  slug: wikipedia-search-api
- baseURL: https://en.wikipedia.org/w/api.php
  baseurl_source: declared
  conformant_ops: 1
  description: SPARQL 1.1 query endpoint
  name: Wikipedia / MediaWiki SPARQL API
  phrasing_intents:
  - id: executeSparqlQueryGet
    intent: Run a SPARQL query against Wikidata
    question: How do I run a SPARQL query against Wikidata?
  - id: executeSparqlQueryPost
    intent: Submit a long SPARQL query in a POST body
    question: Can I send a very long SPARQL query in the request body?
  phrasing_ops: 2
  slug: wikipedia-sparql-api
artifact_total: 317
collections:
- collection_type: open
  name: MediaWiki Action articles API
  slug: open-wikipedia-articles-api
- collection_type: open
  name: MediaWiki Action articles Authentication API
  slug: open-wikipedia-authentication-api
- collection_type: open
  name: MediaWiki Action articles batches API
  slug: open-wikipedia-batches-api
- collection_type: open
  name: MediaWiki Action articles Citation API
  slug: open-wikipedia-citation-api
- collection_type: open
  name: MediaWiki Action articles codes API
  slug: open-wikipedia-codes-api
- collection_type: open
  name: MediaWiki Action articles Edit API
  slug: open-wikipedia-edit-api
- collection_type: open
  name: MediaWiki Action articles Files API
  slug: open-wikipedia-files-api
- collection_type: open
  name: MediaWiki Action articles History API
  slug: open-wikipedia-history-api
- collection_type: open
  name: MediaWiki Action articles languages API
  slug: open-wikipedia-languages-api
- collection_type: open
  name: MediaWiki Action articles Links API
  slug: open-wikipedia-links-api
- collection_type: open
  name: MediaWiki Action articles Math API
  slug: open-wikipedia-math-api
- collection_type: open
  name: MediaWiki Action articles Meta API
  slug: open-wikipedia-meta-api
- collection_type: open
  name: MediaWiki Action articles Mobile API
  slug: open-wikipedia-mobile-api
- collection_type: open
  name: MediaWiki Action articles namespaces API
  slug: open-wikipedia-namespaces-api
- collection_type: open
  name: MediaWiki Action articles offline API
  slug: open-wikipedia-offline-api
- collection_type: open
  name: MediaWiki Action articles Page content API
  slug: open-wikipedia-page-content-api
- collection_type: open
  name: MediaWiki Action articles Pages API
  slug: open-wikipedia-pages-api
- collection_type: open
  name: MediaWiki Action articles Parse API
  slug: open-wikipedia-parse-api
- collection_type: open
  name: MediaWiki Action articles Patrol API
  slug: open-wikipedia-patrol-api
- collection_type: open
  name: MediaWiki Action articles projects API
  slug: open-wikipedia-projects-api
- collection_type: open
  name: MediaWiki Action articles Query API
  slug: open-wikipedia-query-api
- collection_type: open
  name: MediaWiki Action articles Reading lists API
  slug: open-wikipedia-reading-lists-api
- collection_type: open
  name: MediaWiki Action articles Recommendation API
  slug: open-wikipedia-recommendation-api
- collection_type: open
  name: MediaWiki Action articles Revisions API
  slug: open-wikipedia-revisions-api
- collection_type: open
  name: MediaWiki Action articles Search API
  slug: open-wikipedia-search-api
- collection_type: open
  name: MediaWiki Action articles snapshots API
  slug: open-wikipedia-snapshots-api
- collection_type: open
  name: MediaWiki Action articles SPARQL API
  slug: open-wikipedia-sparql-api
- collection_type: open
  name: MediaWiki Action articles structured-contents API
  slug: open-wikipedia-structured-contents-api
- collection_type: open
  name: MediaWiki Action articles structured-snapshots API
  slug: open-wikipedia-structured-snapshots-api
- collection_type: open
  name: MediaWiki Action articles Talk pages API
  slug: open-wikipedia-talk-pages-api
- collection_type: open
  name: MediaWiki Action articles Transforms API
  slug: open-wikipedia-transforms-api
- collection_type: open
  name: MediaWiki Action articles Upload API
  slug: open-wikipedia-upload-api
- collection_type: open
  name: MediaWiki Action articles wikidata API
  slug: open-wikipedia-wikidata-api
common:
- group: other
  href: https://artifacts.apis.io/wikipedia/capabilities/wikipedia-capability-edges.yml
  title: Wikipedia / MediaWiki Business Capability Map
  type: CapabilityMap
  url: capabilities/wikipedia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wikipedia/agentic-access/wikipedia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wikipedia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wikipedia/security/wikipedia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wikipedia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wikipedia/security/wikipedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikipedia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wikipedia/authentication/wikipedia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wikipedia-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.wikipedia.org
- group: start
  title: ''
  type: APIPortal
  url: https://api.wikimedia.org/wiki/Main_Page
- group: other
  title: ''
  type: APICatalog
  url: https://api.wikimedia.org/wiki/API_catalog
- group: docs
  title: ''
  type: Documentation
  url: https://www.mediawiki.org/wiki/API:Main_page
- group: other
  title: ''
  type: Foundation
  url: https://wikimediafoundation.org/
- group: other
  title: ''
  type: Governance
  url: https://meta.wikimedia.org/wiki/Wikimedia_Foundation
- group: commercial
  title: CC BY-SA 4.0 (article content)
  type: License
  url: https://creativecommons.org/licenses/by-sa/4.0/
- group: commercial
  title: CC0 1.0 (Wikidata)
  type: License
  url: https://creativecommons.org/publicdomain/zero/1.0/
- group: other
  title: API Usage Guidelines
  type: Policy
  url: https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_API_Usage_Guidelines
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wikimedia
- group: build
  title: Wikimedia Enterprise GitHub Org
  type: GitHubOrganization
  url: https://github.com/wikimedia-enterprise
- group: build
  title: Wikimedia Deutschland (Wikidata) GitHub Org
  type: GitHubOrganization
  url: https://github.com/wmde
- group: build
  title: Wikimedia Gerrit (canonical source)
  type: SourceCode
  url: https://gerrit.wikimedia.org/
- group: operate
  title: ''
  type: Status
  url: https://www.wikimediastatus.net/
- group: other
  title: Wikimedia Database Dumps
  type: BulkDownload
  url: https://dumps.wikimedia.org/
- group: other
  title: EventStreams (SSE)
  type: Stream
  url: https://stream.wikimedia.org/v2/stream
- group: build
  title: MCP Server (Wikipedia, Python, Rudra-ravi)
  type: Tools
  url: https://github.com/Rudra-ravi/wikipedia-mcp
- group: build
  title: MCP Server (Wikipedia, TypeScript, timjuenemann)
  type: Tools
  url: https://github.com/timjuenemann/wikipedia-mcp
- group: build
  title: MCP Server (Wikipedia, .NET, ajayindfw)
  type: Tools
  url: https://github.com/ajayindfw/WikipediaMcpServer
- group: build
  title: MCP Server (Wikipedia, Vercel HTTP, Ravishka17)
  type: Tools
  url: https://github.com/Ravishka17/Wikipedia-MCP
- group: build
  title: MCP Server (Wikipedia caching+batch, 1999AZZAR)
  type: Tools
  url: https://github.com/1999AZZAR/wikipedia-mcp-server
- group: build
  title: MCP Server (MediaWiki multi-wiki, shiquda)
  type: Tools
  url: https://github.com/shiquda/mediawiki-mcp-server
- group: build
  title: MCP Server (MediaWiki search+edit, olgasafonova)
  type: Tools
  url: https://github.com/olgasafonova/mediawiki-mcp-server
- group: build
  title: MCP Server (MediaWiki authoring, mbruton)
  type: Tools
  url: https://github.com/mbruton/mediawiki-mcp
- group: build
  title: MCP Server (Wikidata, Wikimedia Deutschland)
  type: Tools
  url: https://github.com/wmde/WikidataMCP
- group: build
  title: MCP Server (Wikidata SPARQL, cyanheads)
  type: Tools
  url: https://github.com/cyanheads/wikidata-mcp-server
- group: commercial
  href: https://artifacts.apis.io/wikipedia/plans/wikipedia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wikipedia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wikipedia/rate-limits/wikipedia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wikipedia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wikipedia/finops/wikipedia-finops.yml
  title: ''
  type: FinOps
  url: finops/wikipedia-finops.yml
- group: design
  href: https://artifacts.apis.io/wikipedia/rules/wikipedia-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/wikipedia-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wikipedia/vocabulary/wikipedia-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/wikipedia-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/wikipedia/json-ld/wikipedia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wikipedia-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://wikimediafoundation.org/news/feed/
created: '2026-05-28'
description: 'Wikipedia is the free, multilingual online encyclopedia operated by the non-profit Wikimedia Foundation. The platform exposes its content and structured data through several public APIs: the original MediaWiki Action API (action=query|edit|parse|upload), the MediaWiki Core REST API (page CRUD, search, transforms), the Wikimedia REST API (page summaries, mobile HTML, math, citation, reading lists, recommendations), the Wikidata Query Service SPARQL endpoint (structured knowledge graph queries), and the Wikimedia Enterprise APIs (commercial Snapshot, On-demand, Realtime). All free APIs are governed by the Wikimedia API usage guidelines: contactable User-Agent, serial requests, maxlag for bots.'
examples:
- key_count: 4
  name: Mediawiki Action Api Action Api Error Example
  slug: mediawiki-action-api-action-api-error-example
- key_count: 22
  name: Mediawiki Action Api Action Api Write Request Example
  slug: mediawiki-action-api-action-api-write-request-example
- key_count: 8
  name: Mediawiki Action Api Action Result Example
  slug: mediawiki-action-api-action-result-example
- key_count: 3
  name: Mediawiki Core Rest Compare Response Example
  slug: mediawiki-core-rest-compare-response-example
- key_count: 5
  name: Mediawiki Core Rest Create Page Request Example
  slug: mediawiki-core-rest-create-page-request-example
- key_count: 2
  name: Mediawiki Core Rest Edit Counts Example
  slug: mediawiki-core-rest-edit-counts-example
- key_count: 5
  name: Mediawiki Core Rest File Example
  slug: mediawiki-core-rest-file-example
- key_count: 4
  name: Mediawiki Core Rest History Response Example
  slug: mediawiki-core-rest-history-response-example
- key_count: 4
  name: Mediawiki Core Rest Language Link Example
  slug: mediawiki-core-rest-language-link-example
- key_count: 9
  name: Mediawiki Core Rest Page Example
  slug: mediawiki-core-rest-page-example
- key_count: 10
  name: Mediawiki Core Rest Revision Example
  slug: mediawiki-core-rest-revision-example
- key_count: 1
  name: Mediawiki Core Rest Search Response Example
  slug: mediawiki-core-rest-search-response-example
- key_count: 7
  name: Mediawiki Core Rest Search Result Example
  slug: mediawiki-core-rest-search-result-example
- key_count: 5
  name: Mediawiki Core Rest Update Page Request Example
  slug: mediawiki-core-rest-update-page-request-example
- key_count: 2
  name: Rest V1 Cx Dict Example
  slug: rest-v1-cx-dict-example
- key_count: 1
  name: Rest V1 Cx Mt Example
  slug: rest-v1-cx-mt-example
- key_count: 5
  name: Rest V1 List Entry Read Example
  slug: rest-v1-list-entry-read-example
- key_count: 2
  name: Rest V1 List Entry Write Example
  slug: rest-v1-list-entry-write-example
- key_count: 5
  name: Rest V1 List Read Example
  slug: rest-v1-list-read-example
- key_count: 2
  name: Rest V1 List Write Example
  slug: rest-v1-list-write-example
- key_count: 2
  name: Rest V1 Listing Example
  slug: rest-v1-listing-example
- key_count: 6
  name: Rest V1 Media Item Example
  slug: rest-v1-media-item-example
- key_count: 3
  name: Rest V1 Media List Example
  slug: rest-v1-media-list-example
- key_count: 3
  name: Rest V1 Originalimage Example
  slug: rest-v1-originalimage-example
- key_count: 4
  name: Rest V1 Problem Example
  slug: rest-v1-problem-example
- key_count: 2
  name: Rest V1 Recommendation Result Example
  slug: rest-v1-recommendation-result-example
- key_count: 3
  name: Rest V1 Result Example
  slug: rest-v1-result-example
- key_count: 2
  name: Rest V1 Revision Example
  slug: rest-v1-revision-example
- key_count: 2
  name: Rest V1 Revision Identifier Example
  slug: rest-v1-revision-identifier-example
- key_count: 12
  name: Rest V1 Revision Info Example
  slug: rest-v1-revision-info-example
- key_count: 1
  name: Rest V1 Revisions Example
  slug: rest-v1-revisions-example
- key_count: 13
  name: Rest V1 Summary Example
  slug: rest-v1-summary-example
- key_count: 3
  name: Rest V1 Thumbnail Example
  slug: rest-v1-thumbnail-example
- key_count: 3
  name: Rest V1 Titles Set Example
  slug: rest-v1-titles-set-example
- key_count: 3
  name: Wikidata Sparql Sparql Results Example
  slug: wikidata-sparql-sparql-results-example
- key_count: 2
  name: Wikimedia Enterprise Article Body Example
  slug: wikimedia-enterprise-article-body-example
- key_count: 20
  name: Wikimedia Enterprise Article Example
  slug: wikimedia-enterprise-article-example
- key_count: 1
  name: Wikimedia Enterprise Article Namespace Example
  slug: wikimedia-enterprise-article-namespace-example
- key_count: 7
  name: Wikimedia Enterprise Batch Example
  slug: wikimedia-enterprise-batch-example
- key_count: 2
  name: Wikimedia Enterprise Category Example
  slug: wikimedia-enterprise-category-example
- key_count: 3
  name: Wikimedia Enterprise Citation Example
  slug: wikimedia-enterprise-citation-example
- key_count: 3
  name: Wikimedia Enterprise Code Example
  slug: wikimedia-enterprise-code-example
- key_count: 7
  name: Wikimedia Enterprise Editor Example
  slug: wikimedia-enterprise-editor-example
- key_count: 2
  name: Wikimedia Enterprise Entity Example
  slug: wikimedia-enterprise-entity-example
- key_count: 3
  name: Wikimedia Enterprise Event Example
  slug: wikimedia-enterprise-event-example
- key_count: 2
  name: Wikimedia Enterprise Filter Example
  slug: wikimedia-enterprise-filter-example
- key_count: 10
  name: Wikimedia Enterprise Image Example
  slug: wikimedia-enterprise-image-example
- key_count: 4
  name: Wikimedia Enterprise Language Example
  slug: wikimedia-enterprise-language-example
- key_count: 3
  name: Wikimedia Enterprise License Example
  slug: wikimedia-enterprise-license-example
- key_count: 3
  name: Wikimedia Enterprise Link Example
  slug: wikimedia-enterprise-link-example
- key_count: 4
  name: Wikimedia Enterprise Maintenance Tags Example
  slug: wikimedia-enterprise-maintenance-tags-example
- key_count: 3
  name: Wikimedia Enterprise Namespace Example
  slug: wikimedia-enterprise-namespace-example
- key_count: 8
  name: Wikimedia Enterprise Part Example
  slug: wikimedia-enterprise-part-example
- key_count: 5
  name: Wikimedia Enterprise Project Example
  slug: wikimedia-enterprise-project-example
- key_count: 3
  name: Wikimedia Enterprise Protection Example
  slug: wikimedia-enterprise-protection-example
- key_count: 2
  name: Wikimedia Enterprise Redirect Example
  slug: wikimedia-enterprise-redirect-example
- key_count: 7
  name: Wikimedia Enterprise Reference Example
  slug: wikimedia-enterprise-reference-example
- key_count: 1
  name: Wikimedia Enterprise Referenceneed Example
  slug: wikimedia-enterprise-referenceneed-example
- key_count: 1
  name: Wikimedia Enterprise Referencerisk Example
  slug: wikimedia-enterprise-referencerisk-example
- key_count: 2
  name: Wikimedia Enterprise Revertrisk Example
  slug: wikimedia-enterprise-revertrisk-example
- key_count: 3
  name: Wikimedia Enterprise Scores Example
  slug: wikimedia-enterprise-scores-example
- key_count: 2
  name: Wikimedia Enterprise Size Example
  slug: wikimedia-enterprise-size-example
- key_count: 8
  name: Wikimedia Enterprise Snapshot Example
  slug: wikimedia-enterprise-snapshot-example
- key_count: 18
  name: Wikimedia Enterprise Structured Content Example
  slug: wikimedia-enterprise-structured-content-example
- key_count: 4
  name: Wikimedia Enterprise Table Example
  slug: wikimedia-enterprise-table-example
- key_count: 2
  name: Wikimedia Enterprise Template Example
  slug: wikimedia-enterprise-template-example
- key_count: 3
  name: Wikimedia Enterprise Thumbnail Example
  slug: wikimedia-enterprise-thumbnail-example
- key_count: 9
  name: Wikimedia Enterprise Version Example
  slug: wikimedia-enterprise-version-example
- key_count: 3
  name: Wikimedia Enterprise Visibility Example
  slug: wikimedia-enterprise-visibility-example
- key_count: 13
  name: Wikimedia Enterprise Wikidata Article Example
  slug: wikimedia-enterprise-wikidata-article-example
- key_count: 7
  name: Wikimedia Enterprise Wikidata Entity Example
  slug: wikimedia-enterprise-wikidata-entity-example
- key_count: 3
  name: Wikimedia Enterprise Wikidata Entity Property Example
  slug: wikimedia-enterprise-wikidata-entity-property-example
- key_count: 2
  name: Wikimedia Enterprise Wikidata Entity Qualifier Example
  slug: wikimedia-enterprise-wikidata-entity-qualifier-example
- key_count: 2
  name: Wikimedia Enterprise Wikidata Entity Reference Part Example
  slug: wikimedia-enterprise-wikidata-entity-reference-part-example
- key_count: 2
  name: Wikimedia Enterprise Wikidata Entity Statement Reference Example
  slug: wikimedia-enterprise-wikidata-entity-statement-reference-example
- key_count: 4
  name: Wikimedia Enterprise Wikidata Entity Value Example
  slug: wikimedia-enterprise-wikidata-entity-value-example
- key_count: 2
  name: Wikimedia Enterprise Wikidata Labels Example
  slug: wikimedia-enterprise-wikidata-labels-example
- key_count: 3
  name: Wikimedia Enterprise Wikidata Sitelinks Example
  slug: wikimedia-enterprise-wikidata-sitelinks-example
- key_count: 6
  name: Wikimedia Enterprise Wikidata Statement Example
  slug: wikimedia-enterprise-wikidata-statement-example
finops:
- has_sources: true
  method: derived
  name: Wikipedia / MediaWiki Finops
  primary_unit: ''
  service_category: ''
  slug: wikipedia-finops
  template: true
image: https://upload.wikimedia.org/wikipedia/commons/thumb/8/80/Wikipedia-logo-v2.svg/120px-Wikipedia-logo-v2.svg.png
json_schemas:
- name: ActionApiError
  property_count: 4
  slug: mediawiki-action-api-action-api-error
- name: ActionApiWriteRequest
  property_count: 22
  slug: mediawiki-action-api-action-api-write-request
- name: ActionResult
  property_count: 8
  slug: mediawiki-action-api-action-result
- name: CompareResponse
  property_count: 3
  slug: mediawiki-core-rest-compare-response
- name: CreatePageRequest
  property_count: 5
  slug: mediawiki-core-rest-create-page-request
- name: EditCounts
  property_count: 2
  slug: mediawiki-core-rest-edit-counts
- name: File
  property_count: 5
  slug: mediawiki-core-rest-file
- name: HistoryResponse
  property_count: 4
  slug: mediawiki-core-rest-history-response
- name: LanguageLink
  property_count: 4
  slug: mediawiki-core-rest-language-link
- name: Page
  property_count: 9
  slug: mediawiki-core-rest-page
- name: Revision
  property_count: 10
  slug: mediawiki-core-rest-revision
- name: SearchResponse
  property_count: 1
  slug: mediawiki-core-rest-search-response
- name: SearchResult
  property_count: 7
  slug: mediawiki-core-rest-search-result
- name: UpdatePageRequest
  property_count: 5
  slug: mediawiki-core-rest-update-page-request
- name: cx_dict
  property_count: 2
  slug: rest-v1-cx-dict
- name: cx_mt
  property_count: 1
  slug: rest-v1-cx-mt
- name: list_entry_read
  property_count: 5
  slug: rest-v1-list-entry-read
- name: list_entry_write
  property_count: 2
  slug: rest-v1-list-entry-write
- name: list_read
  property_count: 5
  slug: rest-v1-list-read
- name: list_write
  property_count: 2
  slug: rest-v1-list-write
- name: listing
  property_count: 2
  slug: rest-v1-listing
- name: media_item
  property_count: 6
  slug: rest-v1-media-item
- name: media_list
  property_count: 3
  slug: rest-v1-media-list
- name: morelike_result
  property_count: 0
  slug: rest-v1-morelike-result
- name: originalimage
  property_count: 3
  slug: rest-v1-originalimage
- name: problem
  property_count: 4
  slug: rest-v1-problem
- name: recommendation_result
  property_count: 2
  slug: rest-v1-recommendation-result
- name: result
  property_count: 3
  slug: rest-v1-result
- name: revisionIdentifier
  property_count: 2
  slug: rest-v1-revision-identifier
- name: revisionInfo
  property_count: 12
  slug: rest-v1-revision-info
- name: revision
  property_count: 2
  slug: rest-v1-revision
- name: revisions
  property_count: 1
  slug: rest-v1-revisions
- name: summary
  property_count: 13
  slug: rest-v1-summary
- name: thumbnail
  property_count: 3
  slug: rest-v1-thumbnail
- name: titles_set
  property_count: 3
  slug: rest-v1-titles-set
- name: SparqlResults
  property_count: 3
  slug: wikidata-sparql-sparql-results
- name: article_body
  property_count: 2
  slug: wikimedia-enterprise-article-body
- name: article_namespace
  property_count: 1
  slug: wikimedia-enterprise-article-namespace
- name: article
  property_count: 20
  slug: wikimedia-enterprise-article
- name: batch
  property_count: 7
  slug: wikimedia-enterprise-batch
- name: category
  property_count: 2
  slug: wikimedia-enterprise-category
- name: citation
  property_count: 3
  slug: wikimedia-enterprise-citation
- name: code
  property_count: 3
  slug: wikimedia-enterprise-code
- name: editor
  property_count: 7
  slug: wikimedia-enterprise-editor
- name: entity
  property_count: 2
  slug: wikimedia-enterprise-entity
- name: event
  property_count: 3
  slug: wikimedia-enterprise-event
- name: filter
  property_count: 2
  slug: wikimedia-enterprise-filter
- name: image
  property_count: 10
  slug: wikimedia-enterprise-image
- name: language
  property_count: 4
  slug: wikimedia-enterprise-language
- name: license
  property_count: 3
  slug: wikimedia-enterprise-license
- name: link
  property_count: 3
  slug: wikimedia-enterprise-link
- name: maintenance_tags
  property_count: 4
  slug: wikimedia-enterprise-maintenance-tags
- name: namespace
  property_count: 3
  slug: wikimedia-enterprise-namespace
- name: part
  property_count: 8
  slug: wikimedia-enterprise-part
- name: project
  property_count: 5
  slug: wikimedia-enterprise-project
- name: protection
  property_count: 3
  slug: wikimedia-enterprise-protection
- name: redirect
  property_count: 2
  slug: wikimedia-enterprise-redirect
- name: reference
  property_count: 7
  slug: wikimedia-enterprise-reference
- name: referenceneed
  property_count: 1
  slug: wikimedia-enterprise-referenceneed
- name: referencerisk
  property_count: 1
  slug: wikimedia-enterprise-referencerisk
- name: revertrisk
  property_count: 2
  slug: wikimedia-enterprise-revertrisk
- name: scores
  property_count: 3
  slug: wikimedia-enterprise-scores
- name: size
  property_count: 2
  slug: wikimedia-enterprise-size
- name: snapshot
  property_count: 8
  slug: wikimedia-enterprise-snapshot
- name: structured-content
  property_count: 18
  slug: wikimedia-enterprise-structured-content
- name: table
  property_count: 4
  slug: wikimedia-enterprise-table
- name: template
  property_count: 2
  slug: wikimedia-enterprise-template
- name: thumbnail
  property_count: 3
  slug: wikimedia-enterprise-thumbnail
- name: version
  property_count: 9
  slug: wikimedia-enterprise-version
- name: visibility
  property_count: 3
  slug: wikimedia-enterprise-visibility
- name: wikidata_article
  property_count: 13
  slug: wikimedia-enterprise-wikidata-article
- name: wikidata_entity_property
  property_count: 3
  slug: wikimedia-enterprise-wikidata-entity-property
- name: wikidata_entity_qualifier
  property_count: 2
  slug: wikimedia-enterprise-wikidata-entity-qualifier
- name: wikidata_entity_reference_part
  property_count: 2
  slug: wikimedia-enterprise-wikidata-entity-reference-part
- name: wikidata_entity
  property_count: 7
  slug: wikimedia-enterprise-wikidata-entity
- name: wikidata_entity_statement_reference
  property_count: 2
  slug: wikimedia-enterprise-wikidata-entity-statement-reference
- name: wikidata_entity_value
  property_count: 4
  slug: wikimedia-enterprise-wikidata-entity-value
- name: wikidata_labels
  property_count: 0
  slug: wikimedia-enterprise-wikidata-labels
- name: wikidata_sitelinks
  property_count: 3
  slug: wikimedia-enterprise-wikidata-sitelinks
- name: wikidata_statement
  property_count: 6
  slug: wikimedia-enterprise-wikidata-statement
- name: wikidata_statements
  property_count: 0
  slug: wikimedia-enterprise-wikidata-statements
json_structures:
- name: Mediawiki Action Api Action Api Error Structure
  property_count: 4
  slug: mediawiki-action-api-action-api-error-structure
- name: Mediawiki Action Api Action Api Write Request Structure
  property_count: 22
  slug: mediawiki-action-api-action-api-write-request-structure
- name: Mediawiki Action Api Action Result Structure
  property_count: 8
  slug: mediawiki-action-api-action-result-structure
- name: Mediawiki Core Rest Compare Response Structure
  property_count: 3
  slug: mediawiki-core-rest-compare-response-structure
- name: Mediawiki Core Rest Create Page Request Structure
  property_count: 5
  slug: mediawiki-core-rest-create-page-request-structure
- name: Mediawiki Core Rest Edit Counts Structure
  property_count: 2
  slug: mediawiki-core-rest-edit-counts-structure
- name: Mediawiki Core Rest File Structure
  property_count: 5
  slug: mediawiki-core-rest-file-structure
- name: Mediawiki Core Rest History Response Structure
  property_count: 4
  slug: mediawiki-core-rest-history-response-structure
- name: Mediawiki Core Rest Language Link Structure
  property_count: 3
  slug: mediawiki-core-rest-language-link-structure
- name: Mediawiki Core Rest Page Structure
  property_count: 9
  slug: mediawiki-core-rest-page-structure
- name: Mediawiki Core Rest Revision Structure
  property_count: 10
  slug: mediawiki-core-rest-revision-structure
- name: Mediawiki Core Rest Search Response Structure
  property_count: 1
  slug: mediawiki-core-rest-search-response-structure
- name: Mediawiki Core Rest Search Result Structure
  property_count: 7
  slug: mediawiki-core-rest-search-result-structure
- name: Mediawiki Core Rest Update Page Request Structure
  property_count: 5
  slug: mediawiki-core-rest-update-page-request-structure
- name: Rest V1 Cx Dict Structure
  property_count: 2
  slug: rest-v1-cx-dict-structure
- name: Rest V1 Cx Mt Structure
  property_count: 1
  slug: rest-v1-cx-mt-structure
- name: Rest V1 List Entry Read Structure
  property_count: 5
  slug: rest-v1-list-entry-read-structure
- name: Rest V1 List Entry Write Structure
  property_count: 2
  slug: rest-v1-list-entry-write-structure
- name: Rest V1 List Read Structure
  property_count: 5
  slug: rest-v1-list-read-structure
- name: Rest V1 List Write Structure
  property_count: 2
  slug: rest-v1-list-write-structure
- name: Rest V1 Listing Structure
  property_count: 2
  slug: rest-v1-listing-structure
- name: Rest V1 Media Item Structure
  property_count: 6
  slug: rest-v1-media-item-structure
- name: Rest V1 Media List Structure
  property_count: 3
  slug: rest-v1-media-list-structure
- name: Rest V1 Morelike Result Structure
  property_count: 0
  slug: rest-v1-morelike-result-structure
- name: Rest V1 Originalimage Structure
  property_count: 3
  slug: rest-v1-originalimage-structure
- name: Rest V1 Problem Structure
  property_count: 4
  slug: rest-v1-problem-structure
- name: Rest V1 Recommendation Result Structure
  property_count: 2
  slug: rest-v1-recommendation-result-structure
- name: Rest V1 Result Structure
  property_count: 3
  slug: rest-v1-result-structure
- name: Rest V1 Revision Identifier Structure
  property_count: 2
  slug: rest-v1-revision-identifier-structure
- name: Rest V1 Revision Info Structure
  property_count: 12
  slug: rest-v1-revision-info-structure
- name: Rest V1 Revision Structure
  property_count: 2
  slug: rest-v1-revision-structure
- name: Rest V1 Revisions Structure
  property_count: 1
  slug: rest-v1-revisions-structure
- name: Rest V1 Summary Structure
  property_count: 13
  slug: rest-v1-summary-structure
- name: Rest V1 Thumbnail Structure
  property_count: 3
  slug: rest-v1-thumbnail-structure
- name: Rest V1 Titles Set Structure
  property_count: 3
  slug: rest-v1-titles-set-structure
- name: Wikidata Sparql Sparql Results Structure
  property_count: 3
  slug: wikidata-sparql-sparql-results-structure
- name: Wikimedia Enterprise Article Body Structure
  property_count: 2
  slug: wikimedia-enterprise-article-body-structure
- name: Wikimedia Enterprise Article Namespace Structure
  property_count: 1
  slug: wikimedia-enterprise-article-namespace-structure
- name: Wikimedia Enterprise Article Structure
  property_count: 20
  slug: wikimedia-enterprise-article-structure
- name: Wikimedia Enterprise Batch Structure
  property_count: 7
  slug: wikimedia-enterprise-batch-structure
- name: Wikimedia Enterprise Category Structure
  property_count: 2
  slug: wikimedia-enterprise-category-structure
- name: Wikimedia Enterprise Citation Structure
  property_count: 3
  slug: wikimedia-enterprise-citation-structure
- name: Wikimedia Enterprise Code Structure
  property_count: 3
  slug: wikimedia-enterprise-code-structure
- name: Wikimedia Enterprise Editor Structure
  property_count: 7
  slug: wikimedia-enterprise-editor-structure
- name: Wikimedia Enterprise Entity Structure
  property_count: 2
  slug: wikimedia-enterprise-entity-structure
- name: Wikimedia Enterprise Event Structure
  property_count: 3
  slug: wikimedia-enterprise-event-structure
- name: Wikimedia Enterprise Filter Structure
  property_count: 2
  slug: wikimedia-enterprise-filter-structure
- name: Wikimedia Enterprise Image Structure
  property_count: 10
  slug: wikimedia-enterprise-image-structure
- name: Wikimedia Enterprise Language Structure
  property_count: 4
  slug: wikimedia-enterprise-language-structure
- name: Wikimedia Enterprise License Structure
  property_count: 3
  slug: wikimedia-enterprise-license-structure
- name: Wikimedia Enterprise Link Structure
  property_count: 3
  slug: wikimedia-enterprise-link-structure
- name: Wikimedia Enterprise Maintenance Tags Structure
  property_count: 4
  slug: wikimedia-enterprise-maintenance-tags-structure
- name: Wikimedia Enterprise Namespace Structure
  property_count: 3
  slug: wikimedia-enterprise-namespace-structure
- name: Wikimedia Enterprise Part Structure
  property_count: 8
  slug: wikimedia-enterprise-part-structure
- name: Wikimedia Enterprise Project Structure
  property_count: 5
  slug: wikimedia-enterprise-project-structure
- name: Wikimedia Enterprise Protection Structure
  property_count: 3
  slug: wikimedia-enterprise-protection-structure
- name: Wikimedia Enterprise Redirect Structure
  property_count: 2
  slug: wikimedia-enterprise-redirect-structure
- name: Wikimedia Enterprise Reference Structure
  property_count: 7
  slug: wikimedia-enterprise-reference-structure
- name: Wikimedia Enterprise Referenceneed Structure
  property_count: 1
  slug: wikimedia-enterprise-referenceneed-structure
- name: Wikimedia Enterprise Referencerisk Structure
  property_count: 1
  slug: wikimedia-enterprise-referencerisk-structure
- name: Wikimedia Enterprise Revertrisk Structure
  property_count: 2
  slug: wikimedia-enterprise-revertrisk-structure
- name: Wikimedia Enterprise Scores Structure
  property_count: 3
  slug: wikimedia-enterprise-scores-structure
- name: Wikimedia Enterprise Size Structure
  property_count: 2
  slug: wikimedia-enterprise-size-structure
- name: Wikimedia Enterprise Snapshot Structure
  property_count: 8
  slug: wikimedia-enterprise-snapshot-structure
- name: Wikimedia Enterprise Structured Content Structure
  property_count: 18
  slug: wikimedia-enterprise-structured-content-structure
- name: Wikimedia Enterprise Table Structure
  property_count: 4
  slug: wikimedia-enterprise-table-structure
- name: Wikimedia Enterprise Template Structure
  property_count: 2
  slug: wikimedia-enterprise-template-structure
- name: Wikimedia Enterprise Thumbnail Structure
  property_count: 3
  slug: wikimedia-enterprise-thumbnail-structure
- name: Wikimedia Enterprise Version Structure
  property_count: 9
  slug: wikimedia-enterprise-version-structure
- name: Wikimedia Enterprise Visibility Structure
  property_count: 3
  slug: wikimedia-enterprise-visibility-structure
- name: Wikimedia Enterprise Wikidata Article Structure
  property_count: 13
  slug: wikimedia-enterprise-wikidata-article-structure
- name: Wikimedia Enterprise Wikidata Entity Property Structure
  property_count: 3
  slug: wikimedia-enterprise-wikidata-entity-property-structure
- name: Wikimedia Enterprise Wikidata Entity Qualifier Structure
  property_count: 2
  slug: wikimedia-enterprise-wikidata-entity-qualifier-structure
- name: Wikimedia Enterprise Wikidata Entity Reference Part Structure
  property_count: 2
  slug: wikimedia-enterprise-wikidata-entity-reference-part-structure
- name: Wikimedia Enterprise Wikidata Entity Statement Reference Structure
  property_count: 2
  slug: wikimedia-enterprise-wikidata-entity-statement-reference-structure
- name: Wikimedia Enterprise Wikidata Entity Structure
  property_count: 7
  slug: wikimedia-enterprise-wikidata-entity-structure
- name: Wikimedia Enterprise Wikidata Entity Value Structure
  property_count: 4
  slug: wikimedia-enterprise-wikidata-entity-value-structure
- name: Wikimedia Enterprise Wikidata Labels Structure
  property_count: 0
  slug: wikimedia-enterprise-wikidata-labels-structure
- name: Wikimedia Enterprise Wikidata Sitelinks Structure
  property_count: 3
  slug: wikimedia-enterprise-wikidata-sitelinks-structure
- name: Wikimedia Enterprise Wikidata Statement Structure
  property_count: 6
  slug: wikimedia-enterprise-wikidata-statement-structure
- name: Wikimedia Enterprise Wikidata Statements Structure
  property_count: 0
  slug: wikimedia-enterprise-wikidata-statements-structure
jsonld:
- class_count: 7
  name: Wikipedia Context
  property_count: 0
  slug: wikipedia-context
- class_count: 3
  name: Wikipedia Mediawiki Action Api Context
  property_count: 34
  slug: wikipedia-mediawiki-action-api-context
- class_count: 11
  name: Wikipedia Mediawiki Core Rest Context
  property_count: 45
  slug: wikipedia-mediawiki-core-rest-context
- class_count: 20
  name: Wikipedia Rest V1 Context
  property_count: 56
  slug: wikipedia-rest-v1-context
- class_count: 1
  name: Wikipedia Wikidata Sparql Context
  property_count: 5
  slug: wikipedia-wikidata-sparql-context
- class_count: 44
  name: Wikipedia Wikimedia Enterprise Context
  property_count: 87
  slug: wikipedia-wikimedia-enterprise-context
layout: provider
modified: '2026-05-29'
name: Wikipedia / MediaWiki
nav: Providers
network: true
overview: 'Wikipedia / MediaWiki publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including articles API, batches API, Citation API, and 25 more. Tagged areas include Open Data, Public APIs, Open Knowledge, Encyclopedia, and Knowledge Graph.


  The Wikipedia / MediaWiki catalog on APIs.io includes 6 JSON-LD contexts and 2 Spectral governance rulesets.


  Wikipedia / MediaWiki''s developer surface includes authentication, documentation, status page, tooling, engineering blog, and 34 more developer resources.'
plans:
- name: Wikipedia / MediaWiki Plans Pricing
  plan_count: 2
  slug: wikipedia-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 9
  name: Wikipedia / MediaWiki Rate Limits
  slug: wikipedia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wikipedia / MediaWiki — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wikipedia-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Wikipedia / MediaWiki API Rules
  rule_count: 29
  severity_counts:
    error: 8
    hint: 0
    info: 5
    warn: 16
  slug: wikipedia-spectral-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 13.3
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 39.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.35
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.0
    catalog_earned_first_party: 8.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 27.3
    contract_quality: 50.6
    developer_ergonomics: 41.9
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 67.7
      total: 31
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/wikipedia/wikipedia-2026-06-20T201453.png
security:
- kind: authentication
  name: Wikipedia / MediaWiki Authentication
  slug: wikipedia-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Wikipedia / MediaWiki Domain Security
  slug: wikipedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wikipedia / MediaWiki Vulnerability Disclosure
  slug: wikipedia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wikipedia
tags:
- Open Data
- Public APIs
- Open Knowledge
- Encyclopedia
- Knowledge Graph
- Open Source
- Non-Profit
website: https://www.wikipedia.org
---
