---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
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
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Wiktionary Agentic Access
  operation_count: 24
  slug: wiktionary-agentic-access
  summary_line: 24 operations · 3 acting
api_count: 1
apis:
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: Wiktionary-specific structured multilingual definition endpoint
  name: Wiktionary Definition API
  phrasing_intents:
  - id: getDefinition
    intent: Get a multilingual definition for a word
    question: What does a word mean in each of its languages?
  phrasing_ops: 1
  slug: wiktionary-definition-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: action=expandtemplates — Expand wikitext templates server-side
  name: Wiktionary ExpandTemplates API
  phrasing_intents:
  - id: expandTemplates
    intent: Expand templates and parser functions in wikitext
    question: How do I expand templates in Wiktionary wikitext?
  phrasing_ops: 1
  slug: wiktionary-expandtemplates-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: File and media metadata
  name: Wiktionary File API
  phrasing_intents:
  - id: getFile
    intent: Get metadata for a Wiktionary file
    question: How do I get the metadata for an image or audio file on Wiktionary?
  phrasing_ops: 1
  slug: wiktionary-file-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  conformant_ops: 1
  description: Page history and revision details
  name: Wiktionary History API
  phrasing_intents:
  - id: getPageHistory
    intent: List a page's edit history
    question: Who changed the Wiktionary page over time?
  - id: getPageHistoryCount
    intent: Count a page's revisions by type
    question: How many edits have been made to a Wiktionary page?
  - id: getRevisionBare
    intent: Get bare metadata for one revision
    question: What metadata is stored for a single Wiktionary edit?
  phrasing_ops: 3
  slug: wiktionary-history-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: Page content, source, and HTML
  name: Wiktionary Page API
  phrasing_intents:
  - id: getPage
    intent: Get the wikitext of a Wiktionary page
    question: How do I get the raw wikitext of a Wiktionary page?
  - id: getPageHtml
    intent: Get the rendered HTML of a Wiktionary page
    question: How do I get the rendered HTML of a Wiktionary page?
  - id: getPageWithHtml
    intent: Get a Wiktionary page's wikitext and HTML
    question: Can I get both the wikitext and rendered HTML of a Wiktionary page in one call?
  phrasing_ops: 3
  slug: wiktionary-page-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: action=parse — Render wikitext to HTML and parse section trees
  name: Wiktionary Parse API
  phrasing_intents:
  - id: parsePage
    intent: Parse Wiktionary wikitext to HTML
    question: How do I render Wiktionary wikitext as HTML?
  phrasing_ops: 1
  slug: wiktionary-parse-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: action=query — Fetch wikitext, extracts, revisions, and search results
  name: Wiktionary Query API
  phrasing_intents:
  - id: queryAction
    intent: Run any read-only MediaWiki Action API call
    question: How do I fetch Wiktionary wikitext through the generic action query?
  - id: queryWikitext
    intent: Get the raw wikitext of Wiktionary pages
    question: How do I get the raw wiki markup behind a Wiktionary page?
  - id: queryExtracts
    intent: Get plain-text extracts of Wiktionary pages
    question: How do I get a plain-text summary of a Wiktionary page?
  - id: querySearch
    intent: Search Wiktionary pages
    question: How do I search Wiktionary for a word's definitions?
  phrasing_ops: 4
  slug: wiktionary-query-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  conformant_ops: 0
  description: Title-prefix and full-text search
  name: Wiktionary Search API
  phrasing_intents:
  - id: searchPage
    intent: Search Wiktionary pages by text
    question: How do I find Wiktionary pages that mention a word or phrase?
  - id: searchTitle
    intent: Autocomplete Wiktionary page titles
    question: Can I get title suggestions as I type a Wiktionary word?
  phrasing_ops: 2
  slug: wiktionary-search-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: Parsoid wikitext ↔ HTML transforms and lint
  name: Wiktionary Transform API
  phrasing_intents:
  - id: transformWikitextToHtml
    intent: Convert Wiktionary wikitext to Parsoid HTML
    question: How do I turn Wiktionary wikitext into Parsoid HTML?
  - id: transformHtmlToWikitext
    intent: Convert Parsoid HTML back to wikitext
    question: How do I round-trip Parsoid HTML back to Wiktionary wikitext?
  - id: transformWikitextToLint
    intent: Lint Wiktionary wikitext for issues
    question: Can I check Wiktionary wikitext for structural or semantic issues before saving?
  phrasing_ops: 3
  slug: wiktionary-transform-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: generation of citation data
  name: Wiktionary Citation API
  slug: wiktionary-citation-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: formula rendering
  name: Wiktionary Math API
  slug: wiktionary-math-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: The Mobile API from Wiktionary, for mobile.
  name: Wiktionary Mobile API
  slug: wiktionary-mobile-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: The offline API from Wiktionary, for offline.
  name: Wiktionary Offline API
  slug: wiktionary-offline-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: Private lists of selected pages
  name: Wiktionary Reading lists API
  slug: wiktionary-reading-lists-api
- baseURL: https://en.wiktionary.org/w/api.php
  baseurl_source: declared
  description: convert content between HTML and Wikitext
  name: Wiktionary Transforms API
  slug: wiktionary-transforms-api
- baseURL: https://en.wiktionary.org/w
  baseurl_source: declared
  description: action=opensearch — OpenSearch suggestions protocol
  name: Wiktionary Open Search API
  phrasing_intents:
  - id: openSearchSuggest
    intent: Get Wiktionary autocomplete suggestions
    question: What word completions does Wiktionary suggest as I type?
  phrasing_ops: 1
  slug: wiktionary-open-search-api
- baseURL: https://en.wiktionary.org/api/rest_v1
  baseurl_source: declared
  description: page content in different formats
  name: Wiktionary Page Content API
  phrasing_intents:
  - id: getPageSummary
    intent: Get a short summary of a Wiktionary page
    question: What does Wiktionary say about a word in a few lines?
  - id: getPageHtml
    intent: Get the full Wiktionary page as HTML
    question: How do I render a Wiktionary page in a browser?
  - id: getPageTitle
    intent: Get revision metadata for a Wiktionary page
    question: When was a Wiktionary page last edited and by whom?
  - id: getPageMobileHtml
    intent: Get a mobile-optimized Wiktionary page
    question: Can I get a mobile-friendly version of a Wiktionary page?
  phrasing_ops: 4
  slug: wiktionary-page-content-api
artifact_total: 180
collections:
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition API
  slug: postman-wiktionary-definition-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition ExpandTemplates API
  slug: postman-wiktionary-expandtemplates-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition File API
  slug: postman-wiktionary-file-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition History API
  slug: postman-wiktionary-history-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition OpenSearch API
  slug: postman-wiktionary-opensearch-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition Page API
  slug: postman-wiktionary-page-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition Page Content API
  slug: postman-wiktionary-page-content-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition Parse API
  slug: postman-wiktionary-parse-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition Query API
  slug: postman-wiktionary-query-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition Search API
  slug: postman-wiktionary-search-api
- collection_type: postman
  name: Wiktionary MediaWiki Core REST Definition Transform API
  slug: postman-wiktionary-transform-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition API
  slug: open-wiktionary-definition-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition ExpandTemplates API
  slug: open-wiktionary-expandtemplates-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition File API
  slug: open-wiktionary-file-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition History API
  slug: open-wiktionary-history-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition OpenSearch API
  slug: open-wiktionary-opensearch-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition Page API
  slug: open-wiktionary-page-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition Page Content API
  slug: open-wiktionary-page-content-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition Parse API
  slug: open-wiktionary-parse-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition Query API
  slug: open-wiktionary-query-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition Search API
  slug: open-wiktionary-search-api
- collection_type: open
  name: Wiktionary MediaWiki Core REST Definition Transform API
  slug: open-wiktionary-transform-api
common:
- group: agent
  href: https://artifacts.apis.io/wiktionary/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wiktionary/rules/wiktionary-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wiktionary-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wiktionary/rules/wiktionary-rules.yml
  title: ''
  type: Spectral
  url: rules/wiktionary-rules.yml
- group: design
  href: https://artifacts.apis.io/wiktionary/rules/wiktionary-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wiktionary-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wiktionary/json-ld/wiktionary-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wiktionary-context.jsonld
- group: design
  href: https://artifacts.apis.io/wiktionary/data-model/wiktionary-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wiktionary-data-model.yml
- group: design
  href: https://artifacts.apis.io/wiktionary/errors/wiktionary-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wiktionary-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wiktionary/conformance/wiktionary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wiktionary-conformance.yml
- group: other
  href: https://artifacts.apis.io/wiktionary/overlays/wiktionary-definition-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wiktionary-definition-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wiktionary-security.txt
- group: auth
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-foundation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wiktionary-foundation-security.txt
- group: auth
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-ang-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wiktionary-ang-security.txt
- group: auth
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-an-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wiktionary-an-security.txt
- group: auth
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-am-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wiktionary-am-security.txt
- group: auth
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-af-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wiktionary-af-security.txt
- group: auth
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-aa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wiktionary-aa-security.txt
- group: agent
  href: https://artifacts.apis.io/wiktionary/well-known/wiktionary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wiktionary-well-known.yml
- group: other
  href: https://artifacts.apis.io/wiktionary/hosts/wiktionary-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wiktionary-hosts.yml
- group: build
  href: https://artifacts.apis.io/wiktionary/integrations/wiktionary-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wiktionary-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/wiktionary/packages/wiktionary-packages.yml
  title: ''
  type: Packages
  url: packages/wiktionary-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://en.wiktionary.org/wiki/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mediawiki.org/wiki/Special:MyLanguage/Local_development_quickstart
- group: other
  href: https://artifacts.apis.io/wiktionary/capabilities/wiktionary-capability-edges.yml
  title: Wiktionary Business Capability Map
  type: CapabilityMap
  url: capabilities/wiktionary-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wikimedia/mediawiki/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/wikimedia/mediawiki/blob/master/SECURITY
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/wikimedia/mediawiki/blob/master/CODE_OF_CONDUCT.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wiktionary/overview
- group: agent
  href: https://artifacts.apis.io/wiktionary/agentic-access/wiktionary-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wiktionary-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wiktionary/security/wiktionary-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wiktionary-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wiktionary/security/wiktionary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiktionary-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wiktionary/authentication/wiktionary-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wiktionary-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wiktionary/scopes/wiktionary-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wiktionary-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://en.wiktionary.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.wikimedia.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mediawiki.org/wiki/API
- group: docs
  title: ''
  type: APIReference
  url: https://www.mediawiki.org/wiki/API:Main_page
- group: build
  title: Wikimedia GitHub Mirror
  type: GitHubOrganization
  url: https://github.com/wikimedia
- group: build
  title: Wikimedia Gerrit (Canonical)
  type: GitHubOrganization
  url: https://gerrit.wikimedia.org/
- group: auth
  title: ''
  type: Authentication
  url: https://api.wikimedia.org/wiki/Authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://api.wikimedia.org/wiki/Rate_limits
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundation.wikimedia.org/wiki/Terms_of_Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundation.wikimedia.org/wiki/Privacy_policy
- group: commercial
  title: Free (CC BY-SA 4.0)
  type: Pricing
  url: https://en.wiktionary.org/wiki/Wiktionary:About
- group: operate
  title: ''
  type: StatusPage
  url: https://www.wikimediastatus.net/
- group: company
  title: ''
  type: Blog
  url: https://diff.wikimedia.org/
- group: operate
  title: ''
  type: Support
  url: https://www.mediawiki.org/wiki/Project:Support_desk
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mediawiki.org/wiki/MediaWiki_1.42
- group: build
  title: Pywikibot (Python)
  type: SDKs
  url: https://www.mediawiki.org/wiki/Manual:Pywikibot
- group: build
  title: mwclient (Python)
  type: SDKs
  url: https://github.com/mwclient/mwclient
- group: build
  title: mwn (TypeScript/Node.js)
  type: SDKs
  url: https://github.com/siddharthvp/mwn
- group: build
  title: wiki-java (Java)
  type: SDKs
  url: https://github.com/MER-C/wiki-java
- group: build
  title: jwiki (Java)
  type: SDKs
  url: https://github.com/Fastily/jwiki
- group: build
  title: mediawiki-ruby-api (Ruby)
  type: SDKs
  url: https://github.com/wikimedia/mediawiki-ruby-api
- group: build
  title: Pywikibot CLI
  type: CLI
  url: https://www.mediawiki.org/wiki/Manual:Pywikibot
- group: build
  title: MediaWiki Core
  type: GitHubRepository
  url: https://github.com/wikimedia/mediawiki
- group: build
  title: RESTBase
  type: GitHubRepository
  url: https://github.com/wikimedia/restbase
- group: build
  title: Parsoid (Wikitext ↔ HTML)
  type: GitHubRepository
  url: https://github.com/wikimedia/parsoid
- group: build
  title: Pywikibot
  type: GitHubRepository
  url: https://github.com/wikimedia/pywikibot
- group: design
  href: https://artifacts.apis.io/wiktionary/rules/wiktionary-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/wiktionary-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wiktionary/vocabulary/wiktionary-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wiktionary-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/wiktionary/terms/wiktionary-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wiktionary-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wiktionary/privacy/wiktionary-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wiktionary-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/wiktionary/ai-preferences/wiktionary-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wiktionary-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wiktionary/data-license/wiktionary-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wiktionary-data-license.yml
created: '2026-05-28'
description: Wiktionary is the free, collaborative multilingual dictionary project of the Wikimedia Foundation, the dictionary sibling of Wikipedia. Programmatic access is exposed through the MediaWiki Action API at en.wiktionary.org/w/api.php, the older Wikimedia REST API at en.wiktionary.org/api/rest_v1/ (which provides Wiktionary-specific endpoints like /page/definition/{term}), and the newer MediaWiki Core REST API at en.wiktionary.org/w/rest.php. All Wiktionary content is licensed CC BY-SA 4.0 (and GFDL) and hosted by the Wikimedia Foundation.
examples:
- key_count: 5
  name: Core Rest Api File Metadata Example
  slug: core-rest-api-file-metadata-example
- key_count: 2
  name: Core Rest Api History Count Response Example
  slug: core-rest-api-history-count-response-example
- key_count: 4
  name: Core Rest Api History Response Example
  slug: core-rest-api-history-response-example
- key_count: 2
  name: Core Rest Api Latest Revision Example
  slug: core-rest-api-latest-revision-example
- key_count: 2
  name: Core Rest Api License Info Example
  slug: core-rest-api-license-info-example
- key_count: 7
  name: Core Rest Api Page Source Response Example
  slug: core-rest-api-page-source-response-example
- key_count: 8
  name: Core Rest Api Page With Html Response Example
  slug: core-rest-api-page-with-html-response-example
- key_count: 10
  name: Core Rest Api Revision Detail Example
  slug: core-rest-api-revision-detail-example
- key_count: 7
  name: Core Rest Api Search Page Example
  slug: core-rest-api-search-page-example
- key_count: 1
  name: Core Rest Api Search Response Example
  slug: core-rest-api-search-response-example
- key_count: 6
  name: Mediawiki Action Api Action Api Response Example
  slug: mediawiki-action-api-action-api-response-example
- key_count: 1
  name: Mediawiki Action Api Expand Templates Response Example
  slug: mediawiki-action-api-expand-templates-response-example
- key_count: 4
  name: Mediawiki Action Api Extract Page Example
  slug: mediawiki-action-api-extract-page-example
- key_count: 1
  name: Mediawiki Action Api Parse Response Example
  slug: mediawiki-action-api-parse-response-example
- key_count: 7
  name: Mediawiki Action Api Parse Section Example
  slug: mediawiki-action-api-parse-section-example
- key_count: 1
  name: Mediawiki Action Api Query Extracts Response Example
  slug: mediawiki-action-api-query-extracts-response-example
- key_count: 2
  name: Mediawiki Action Api Query Revisions Response Example
  slug: mediawiki-action-api-query-revisions-response-example
- key_count: 3
  name: Mediawiki Action Api Query Search Response Example
  slug: mediawiki-action-api-query-search-response-example
- key_count: 3
  name: Mediawiki Action Api Revision Example
  slug: mediawiki-action-api-revision-example
- key_count: 4
  name: Mediawiki Action Api Revision Page Example
  slug: mediawiki-action-api-revision-page-example
- key_count: 7
  name: Mediawiki Action Api Search Hit Example
  slug: mediawiki-action-api-search-hit-example
- key_count: 2
  name: Rest Api Content Urls Example
  slug: rest-api-content-urls-example
- key_count: 3
  name: Rest Api Definition Entry Example
  slug: rest-api-definition-entry-example
- key_count: 1
  name: Rest Api Definition Response Example
  slug: rest-api-definition-response-example
- key_count: 2
  name: Rest Api Html Transform Request Example
  slug: rest-api-html-transform-request-example
- key_count: 3
  name: Rest Api Language Entry Example
  slug: rest-api-language-entry-example
- key_count: 4
  name: Rest Api Lint Error Example
  slug: rest-api-lint-error-example
- key_count: 8
  name: Rest Api Page Summary Example
  slug: rest-api-page-summary-example
- key_count: 12
  name: Rest Api Revision Item Example
  slug: rest-api-revision-item-example
- key_count: 1
  name: Rest Api Revision Metadata Example
  slug: rest-api-revision-metadata-example
- key_count: 3
  name: Rest Api Wikitext Transform Request Example
  slug: rest-api-wikitext-transform-request-example
features:
- description: /page/definition/{term} returns dictionary entries broken down by source language, part of speech, definitions, and usage examples in structured JSON.
  name: Multilingual Definitions
- description: action=query&prop=wikitext returns raw wikitext for any page, enabling clients to build their own parsers and extractors.
  name: Wikitext Access
- description: /page/html/{title} and action=parse return Parsoid-generated HTML suitable for direct rendering in client apps.
  name: Rendered HTML
- description: action=opensearch implements the OpenSearch suggestions protocol so Wiktionary can power autocomplete in any search UI.
  name: OpenSearch Suggestions
- description: action=query&list=search and /v1/search/page expose the same ElasticSearch-backed full-text search Wiktionary uses internally.
  name: Full-Text Search
- description: Both APIs expose full revision history, supporting time-travel reads and change-detection workflows.
  name: Page Revisions and History
- description: Parsoid /transform/* endpoints convert between wikitext and HTML round-trip-safely, useful for visual editors and bots.
  name: Wikitext ↔ HTML Transforms
- description: Authenticated calls support OAuth 2.0 (via api.wikimedia.org), legacy OAuth 1.0a, and BotPassword scoped credentials.
  name: OAuth 2.0 and BotPasswords
- description: All Wiktionary content can be reused for any purpose with attribution and share-alike, including in commercial AI training corpora.
  name: CC BY-SA 4.0 License
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wiktionary.png
integrations:
- description: Shares infrastructure, accounts, and most APIs with Wikipedia; both run on MediaWiki under the Wikimedia Foundation.
  name: Wikipedia
- description: Wiktionary lexemes are increasingly linked to structured Wikidata lexeme entities (Lexeme namespace, Q-IDs, L-IDs).
  name: Wikidata
- description: Pronunciation audio files and images embedded in Wiktionary pages live on Commons and are reachable via the same APIs.
  name: Wikimedia Commons
- description: The reference bot framework for automated edits, dumps, and maintenance scripts against Wiktionary.
  name: Pywikibot
- description: Commercial high-volume snapshots of Wikimedia content (Wikipedia first, with broader project coverage expanding); useful when REST rate limits are insufficient.
  name: Wikimedia Enterprise
- description: Wikimedia-hosted PaaS for community tools that consume the Wiktionary APIs at scale without bringing your own infrastructure.
  name: Toolforge
- description: Pre-processed Wiktionary dumps are available on Hugging Face for immediate use in ML training pipelines.
  name: Hugging Face Datasets
json_schemas:
- name: FileMetadata
  property_count: 5
  slug: core-rest-api-file-metadata
- name: HistoryCountResponse
  property_count: 2
  slug: core-rest-api-history-count-response
- name: HistoryResponse
  property_count: 4
  slug: core-rest-api-history-response
- name: LatestRevision
  property_count: 2
  slug: core-rest-api-latest-revision
- name: LicenseInfo
  property_count: 2
  slug: core-rest-api-license-info
- name: PageSourceResponse
  property_count: 7
  slug: core-rest-api-page-source-response
- name: PageWithHtmlResponse
  property_count: 8
  slug: core-rest-api-page-with-html-response
- name: RevisionDetail
  property_count: 10
  slug: core-rest-api-revision-detail
- name: SearchPage
  property_count: 7
  slug: core-rest-api-search-page
- name: SearchResponse
  property_count: 1
  slug: core-rest-api-search-response
- name: ActionApiResponse
  property_count: 6
  slug: mediawiki-action-api-action-api-response
- name: ExpandTemplatesResponse
  property_count: 1
  slug: mediawiki-action-api-expand-templates-response
- name: ExtractPage
  property_count: 4
  slug: mediawiki-action-api-extract-page
- name: OpenSearchResponse
  property_count: 0
  slug: mediawiki-action-api-open-search-response
- name: ParseResponse
  property_count: 1
  slug: mediawiki-action-api-parse-response
- name: ParseSection
  property_count: 7
  slug: mediawiki-action-api-parse-section
- name: QueryExtractsResponse
  property_count: 1
  slug: mediawiki-action-api-query-extracts-response
- name: QueryRevisionsResponse
  property_count: 2
  slug: mediawiki-action-api-query-revisions-response
- name: QuerySearchResponse
  property_count: 3
  slug: mediawiki-action-api-query-search-response
- name: RevisionPage
  property_count: 4
  slug: mediawiki-action-api-revision-page
- name: Revision
  property_count: 3
  slug: mediawiki-action-api-revision
- name: SearchHit
  property_count: 7
  slug: mediawiki-action-api-search-hit
- name: ContentUrls
  property_count: 2
  slug: rest-api-content-urls
- name: DefinitionEntry
  property_count: 3
  slug: rest-api-definition-entry
- name: DefinitionResponse
  property_count: 0
  slug: rest-api-definition-response
- name: HtmlTransformRequest
  property_count: 2
  slug: rest-api-html-transform-request
- name: LanguageEntry
  property_count: 3
  slug: rest-api-language-entry
- name: LintError
  property_count: 4
  slug: rest-api-lint-error
- name: PageSummary
  property_count: 8
  slug: rest-api-page-summary
- name: RevisionItem
  property_count: 12
  slug: rest-api-revision-item
- name: RevisionMetadata
  property_count: 1
  slug: rest-api-revision-metadata
- name: WikitextTransformRequest
  property_count: 3
  slug: rest-api-wikitext-transform-request
- name: list_entry
  property_count: 5
  slug: wiktionary-list-entry-read
- name: list_entry_write
  property_count: 2
  slug: wiktionary-list-entry-write
- name: list
  property_count: 5
  slug: wiktionary-list-read
- name: list
  property_count: 2
  slug: wiktionary-list-write
- name: result
  property_count: 3
  slug: wiktionary-result
json_structures:
- name: Core Rest Api File Metadata Structure
  property_count: 5
  slug: core-rest-api-file-metadata-structure
- name: Core Rest Api History Count Response Structure
  property_count: 2
  slug: core-rest-api-history-count-response-structure
- name: Core Rest Api History Response Structure
  property_count: 4
  slug: core-rest-api-history-response-structure
- name: Core Rest Api Latest Revision Structure
  property_count: 2
  slug: core-rest-api-latest-revision-structure
- name: Core Rest Api License Info Structure
  property_count: 2
  slug: core-rest-api-license-info-structure
- name: Core Rest Api Page Source Response Structure
  property_count: 7
  slug: core-rest-api-page-source-response-structure
- name: Core Rest Api Page With Html Response Structure
  property_count: 8
  slug: core-rest-api-page-with-html-response-structure
- name: Core Rest Api Revision Detail Structure
  property_count: 10
  slug: core-rest-api-revision-detail-structure
- name: Core Rest Api Search Page Structure
  property_count: 7
  slug: core-rest-api-search-page-structure
- name: Core Rest Api Search Response Structure
  property_count: 1
  slug: core-rest-api-search-response-structure
- name: Mediawiki Action Api Action Api Response Structure
  property_count: 6
  slug: mediawiki-action-api-action-api-response-structure
- name: Mediawiki Action Api Expand Templates Response Structure
  property_count: 1
  slug: mediawiki-action-api-expand-templates-response-structure
- name: Mediawiki Action Api Extract Page Structure
  property_count: 4
  slug: mediawiki-action-api-extract-page-structure
- name: Mediawiki Action Api Open Search Response Structure
  property_count: 0
  slug: mediawiki-action-api-open-search-response-structure
- name: Mediawiki Action Api Parse Response Structure
  property_count: 1
  slug: mediawiki-action-api-parse-response-structure
- name: Mediawiki Action Api Parse Section Structure
  property_count: 7
  slug: mediawiki-action-api-parse-section-structure
- name: Mediawiki Action Api Query Extracts Response Structure
  property_count: 1
  slug: mediawiki-action-api-query-extracts-response-structure
- name: Mediawiki Action Api Query Revisions Response Structure
  property_count: 2
  slug: mediawiki-action-api-query-revisions-response-structure
- name: Mediawiki Action Api Query Search Response Structure
  property_count: 3
  slug: mediawiki-action-api-query-search-response-structure
- name: Mediawiki Action Api Revision Page Structure
  property_count: 4
  slug: mediawiki-action-api-revision-page-structure
- name: Mediawiki Action Api Revision Structure
  property_count: 3
  slug: mediawiki-action-api-revision-structure
- name: Mediawiki Action Api Search Hit Structure
  property_count: 7
  slug: mediawiki-action-api-search-hit-structure
- name: Rest Api Content Urls Structure
  property_count: 2
  slug: rest-api-content-urls-structure
- name: Rest Api Definition Entry Structure
  property_count: 3
  slug: rest-api-definition-entry-structure
- name: Rest Api Definition Response Structure
  property_count: 0
  slug: rest-api-definition-response-structure
- name: Rest Api Html Transform Request Structure
  property_count: 2
  slug: rest-api-html-transform-request-structure
- name: Rest Api Language Entry Structure
  property_count: 3
  slug: rest-api-language-entry-structure
- name: Rest Api Lint Error Structure
  property_count: 4
  slug: rest-api-lint-error-structure
- name: Rest Api Page Summary Structure
  property_count: 8
  slug: rest-api-page-summary-structure
- name: Rest Api Revision Item Structure
  property_count: 12
  slug: rest-api-revision-item-structure
- name: Rest Api Revision Metadata Structure
  property_count: 1
  slug: rest-api-revision-metadata-structure
- name: Rest Api Wikitext Transform Request Structure
  property_count: 3
  slug: rest-api-wikitext-transform-request-structure
jsonld:
- class_count: 52
  name: Wiktionary Context
  property_count: 106
  slug: wiktionary-context
- class_count: 10
  name: Wiktionary Core Rest Api Context
  property_count: 34
  slug: wiktionary-core-rest-api-context
- class_count: 12
  name: Wiktionary Mediawiki Action Api Context
  property_count: 28
  slug: wiktionary-mediawiki-action-api-context
- class_count: 10
  name: Wiktionary Rest Api Context
  property_count: 36
  slug: wiktionary-rest-api-context
layout: provider
modified: '2026-05-30'
name: Wiktionary
nav: Providers
network: true
overview: 'Wiktionary publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Definition API, ExpandTemplates API, File API, and 14 more. Tagged areas include Dictionaries, Open Source, Wikimedia, Media Wiki, and Linguistics.


  The Wiktionary catalog on APIs.io includes 4 JSON-LD contexts and 3 Spectral governance rulesets.


  Wiktionary''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, engineering blog, support, and 57 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Wiktionary — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: wiktionary-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Wiktionary API Rules
  rule_count: 72
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 18
  slug: wiktionary-rules
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Wiktionary API Rules
  rule_count: 47
  severity_counts:
    error: 14
    hint: 0
    info: 11
    warn: 22
  slug: wiktionary-spectral-rules
scopes:
- name: Wiktionary Scopes
  scope_count: 3
  slug: wiktionary-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.36
      facet: regulatory
      mean: 13.3
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.96
  coverage:
    artifact_dirs: 41
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 45.3
    developer_ergonomics: 70.3
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 70.0
      derived: 14
      marker_coverage: 70.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wiktionary/wiktionary-2026-06-20T201458.png
security:
- kind: authentication
  name: Wiktionary Authentication
  slug: wiktionary-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Wiktionary Domain Security
  slug: wiktionary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wiktionary Vulnerability Disclosure
  slug: wiktionary-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: wiktionary-reading-lists-create-and-populate
  slug: wiktionary-reading-lists-create-and-populate
  url: https://artifacts.apis.io/wiktionary/skills/wiktionary-reading-lists-create-and-populate.md
- name: wiktionary-transform-html-to-wikitext-and-lint
  slug: wiktionary-transform-html-to-wikitext-and-lint
  url: https://artifacts.apis.io/wiktionary/skills/wiktionary-transform-html-to-wikitext-and-lint.md
slug: wiktionary
solutions:
- description: The MediaWiki Action API, Wikimedia REST API, and MediaWiki Core REST API are all free to use without registration, subject to the 200 req/s shared limit and User-Agent requirement.
  name: Free Public APIs
- description: dumps.wikimedia.org provides full XML and SQL exports of every Wikimedia project, refreshed at least monthly; the preferred channel for whole-corpus processing.
  name: Bulk Dumps
- description: Paid SLA-backed snapshots and streaming APIs for commercial reusers who need throughput, freshness, or attribution guarantees beyond what the free APIs provide.
  name: Wikimedia Enterprise
tags:
- Dictionaries
- Open Source
- Wikimedia
- Media Wiki
- Linguistics
- Open Data
- Public APIs
use_cases:
- description: Embed definitions, etymologies, pronunciations, and translations directly into mobile or desktop dictionary apps.
  name: Dictionary Apps
- description: Power vocabulary lookups, flashcards, and reading-assistance browser extensions for learners of any language.
  name: Language-Learning Tools
- description: Use bulk wikitext dumps and the definition API to build morphology, inflection, and word-sense datasets for NLP research.
  name: NLP and Linguistics Datasets
- description: Mine cross-language Wiktionary translation tables to seed bilingual dictionaries and translation memories.
  name: Translation Memory
- description: Use the OpenSearch and search endpoints to validate word existence and segment text in tokenizers.
  name: Spell-Checkers and Tokenizers
- description: Retrieve authoritative definitions to ground LLM responses about word meaning, etymology, and usage.
  name: AI Grounding and RAG
- description: Generate clues, anagrams, and puzzle answers from Wiktionary's definitions and word lists.
  name: Crossword and Game Generation
- description: Query etymologies, declensions, pronunciations, and historical usage across hundreds of languages.
  name: Linguistic Research
website: https://en.wiktionary.org/
---
