---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: snoopscan-com Agentic Access
  operation_count: 46
  slug: snoopscan-com-agentic-access
  summary_line: 46 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The company API from snoopscan-com — 1 operation(s) for company.
  name: snoopscan-com Company API
  phrasing_intents:
  - id: company_v1_company_post
    intent: Extract company details from a URL
    question: How do I get a company's details from its website?
  phrasing_ops: 1
  slug: snoopscan-com-company-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The crawl API from snoopscan-com — 8 operation(s) for crawl.
  name: snoopscan-com Crawl API
  phrasing_intents:
  - id: start_crawl_v1_crawl_post
    intent: Start a crawl of a website
    question: How do I crawl a whole website and its links?
  - id: crawl_status_v1_crawl__job_id__get
    intent: Check a crawl job's status
    question: Has my crawl finished yet?
  - id: cancel_crawl_v1_crawl__job_id__delete
    intent: Cancel a crawl job
    question: How do I stop a crawl that is taking too long?
  - id: crawl_pages_v1_crawl__job_id__pages_get
    intent: List pages a crawl fetched
    question: Which pages did my crawl actually fetch?
  - id: crawl_errors_v1_crawl__job_id__errors_get
    intent: List pages a crawl failed to read
    question: Why did my crawl miss some pages?
  - id: start_batch_v1_batch_scrape_post
    intent: Start a batch scrape of URLs
    question: How do I scrape many pages in one job?
  - id: batch_status_v1_batch__job_id__get
    intent: Check a batch scrape job's status
    question: Has my batch scrape finished?
  - id: batch_pages_v1_batch__job_id__pages_get
    intent: List pages a batch scrape fetched
    question: Which pages did my batch scrape actually fetch?
  phrasing_ops: 9
  slug: snoopscan-com-crawl-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The domain API from snoopscan-com — 4 operation(s) for domain.
  name: snoopscan-com Domain API
  phrasing_intents:
  - id: domain_intelligence_v1_domain_post
    intent: Get domain intelligence
    question: Can I get registration, DNS and backlink data for a domain?
  - id: domain_report_v1_domain_report_post
    intent: Get a buyer's report on a domain
    question: What are the key findings and concerns about buying a domain?
  - id: domain_history_snapshots_v1_domain_history_snapshots_post
    intent: Load pending domain history snapshots
    question: How do I load the archived snapshots a domain report left pending?
  - id: domain_screen_v1_domain_screen_post
    intent: Check which domains can be registered
    question: Can I check whether a batch of domain names are available?
  phrasing_ops: 4
  slug: snoopscan-com-domain-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The extract API from snoopscan-com — 2 operation(s) for extract.
  name: snoopscan-com Extract API
  phrasing_intents:
  - id: extract_structured_v1_extract_post
    intent: Extract structured data from web pages
    question: How do I turn a batch of web pages into structured JSON?
  - id: search_v1_search_post
    intent: Search the web and scrape results
    question: How do I search the web and get each result's page content?
  phrasing_ops: 2
  slug: snoopscan-com-extract-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The fetch API from snoopscan-com — 1 operation(s) for fetch.
  name: snoopscan-com Fetch API
  phrasing_intents:
  - id: fetch_bytes_v1_fetch_get
    intent: Fetch raw bytes from a web page
    question: How do I get the raw bytes of a web page?
  phrasing_ops: 1
  slug: snoopscan-com-fetch-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The leads API from snoopscan-com — 3 operation(s) for leads.
  name: snoopscan-com Leads API
  phrasing_intents:
  - id: start_leads_v1_leads_post
    intent: Start a Leads job
    question: How do I kick off a Leads job to extract data?
  - id: leads_sources_v1_leads_sources_get
    intent: List Find Leads sources for a country
    question: Which sources does Find Leads search for a given country?
  - id: leads_status_v1_leads__job_id__get
    intent: Get a Find Leads run's status and leads
    question: Has my Find Leads run finished, and how many leads did it find?
  - id: cancel_leads_v1_leads__job_id__delete
    intent: Cancel a Find Leads run
    question: How do I stop a Find Leads run that's still running?
  phrasing_ops: 4
  slug: snoopscan-com-leads-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The mentions API from snoopscan-com — 6 operation(s) for mentions.
  name: snoopscan-com Mentions API
  phrasing_intents:
  - id: create_watch_v1_mentions_watches_post
    intent: Create a keyword watch
    question: How do I watch for mentions of my brand or competitors?
  - id: list_watches_v1_mentions_watches_get
    intent: List keyword watches
    question: Which keyword watches have I set up?
  - id: get_watch_v1_mentions_watches__watch_id__get
    intent: Get a keyword watch
    question: What keywords and settings does a specific watch use?
  - id: update_watch_v1_mentions_watches__watch_id__patch
    intent: Update a keyword watch
    question: Can I change the keywords or platforms on an existing watch?
  - id: delete_watch_v1_mentions_watches__watch_id__delete
    intent: Delete a keyword watch
    question: How do I stop watching a keyword and delete the watch?
  - id: test_saved_watch_v1_mentions_watches__watch_id__test_post
    intent: Test a saved watch
    question: Can I see what a saved watch would find before saving it?
  - id: test_keywords_v1_mentions_test_post
    intent: Test keywords without saving
    question: How do I try a set of keywords before saving a watch?
  - id: list_mentions_v1_mentions_get
    intent: List mentions
    question: What mentions have been found for a watch?
  phrasing_ops: 9
  slug: snoopscan-com-mentions-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The monitor API from snoopscan-com — 4 operation(s) for monitor.
  name: snoopscan-com Monitor API
  phrasing_intents:
  - id: create_monitor_v1_monitor_post
    intent: Start monitoring a page
    question: How do I start watching a website for changes?
  - id: list_monitors_v1_monitor_get
    intent: List my monitors
    question: Which web pages am I monitoring?
  - id: get_monitor_v1_monitor__monitor_id__get
    intent: Get a monitor
    question: What URL and interval does a specific monitor use?
  - id: delete_monitor_v1_monitor__monitor_id__delete
    intent: Delete a monitor
    question: How do I stop monitoring a page for good?
  - id: run_now_v1_monitor__monitor_id__run_post
    intent: Run a monitor now
    question: Can I trigger a monitor check right away instead of waiting for its schedule?
  - id: list_checks_v1_monitor__monitor_id__checks_get
    intent: List a monitor's checks
    question: What changes has a monitor found over time?
  phrasing_ops: 6
  slug: snoopscan-com-monitor-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The parse API from snoopscan-com — 1 operation(s) for parse.
  name: snoopscan-com Parse API
  phrasing_intents:
  - id: parse_document_v1_parse_post
    intent: Parse a web page into markdown
    question: How do I turn a public web page into clean markdown?
  phrasing_ops: 1
  slug: snoopscan-com-parse-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The places API from snoopscan-com — 1 operation(s) for places.
  name: snoopscan-com Places API
  phrasing_intents:
  - id: places_search_v1_places_search_post
    intent: Search places and their contact details
    question: How do I find businesses and their contact information on a web page?
  phrasing_ops: 1
  slug: snoopscan-com-places-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The platforms API from snoopscan-com — 2 operation(s) for platforms.
  name: snoopscan-com Platforms API
  phrasing_intents:
  - id: products_v1_products_post
    intent: List a store's products
    question: What products does a store sell, with prices and stock?
  - id: posts_v1_posts_post
    intent: List a blog's posts
    question: What posts has a blog published, newest first?
  phrasing_ops: 2
  slug: snoopscan-com-platforms-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The scrape API from snoopscan-com — 1 operation(s) for scrape.
  name: snoopscan-com Scrape API
  phrasing_intents:
  - id: scrape_v1_scrape_post
    intent: Scrape a web page into markdown or JSON
    question: How do I turn a news article into clean markdown?
  phrasing_ops: 1
  slug: snoopscan-com-scrape-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The serp API from snoopscan-com — 1 operation(s) for serp.
  name: snoopscan-com Serp API
  phrasing_intents:
  - id: serp_search_v1_serp_post
    intent: Get Google SERP results for a keyword
    question: What does Google show for a keyword in a given country?
  phrasing_ops: 1
  slug: snoopscan-com-serp-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The social API from snoopscan-com — 2 operation(s) for social.
  name: snoopscan-com Social API
  phrasing_intents:
  - id: list_social_v1_social_get
    intent: List the social endpoints
    question: Which social endpoints does SnoopScan offer?
  - id: run_social_v1_social__platform___endpoint__post
    intent: Run a social endpoint
    question: How do I fetch data from a social endpoint like Twitter or Instagram?
  phrasing_ops: 2
  slug: snoopscan-com-social-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  conformant_ops: 0
  description: The source API from snoopscan-com — 1 operation(s) for source.
  name: snoopscan-com Source API
  phrasing_intents:
  - id: source_offer_v1_source_get
    intent: Get the source code of this instance
    question: Where is the source code for this SnoopScan instance hosted?
  phrasing_ops: 1
  slug: snoopscan-com-source-api
- baseURL: https://api.snoopscan.com
  baseurl_source: declared
  description: The templates API from snoopscan-com — 1 operation(s) for templates.
  name: snoopscan-com Templates API
  phrasing_intents:
  - id: list_templates_v1_templates_get
    intent: List extraction templates
    question: What extraction templates are available for scraping web pages?
  phrasing_ops: 1
  slug: snoopscan-com-templates-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/snoopscan-com/capabilities/snoopscan-com-capability-edges.yml
  title: snoopscan-com Business Capability Map
  type: CapabilityMap
  url: capabilities/snoopscan-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snoopscan-com/agentic-access/snoopscan-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snoopscan-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/snoopscan-com/plans/snoopscan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snoopscan-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snoopscan-com/rules/snoopscan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snoopscan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/snoopscan-com/json-ld/snoopscan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snoopscan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/snoopscan-com/vocabulary/snoopscan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snoopscan-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snoopscan-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/snoopscan-com/data-model/snoopscan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snoopscan-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/snoopscan-com/authentication/snoopscan-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snoopscan-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/snoopscan-com/errors/snoopscan-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snoopscan-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snoopscan-com/conformance/snoopscan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snoopscan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snoopscan-com/llms/snoopscan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snoopscan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/snoopscan-com/mcp/snoopscan-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snoopscan-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/snoopscan-com/well-known/snoopscan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snoopscan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snoopscan-com/hosts/snoopscan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snoopscan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snoopscan-com/vendors/snoopscan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snoopscan-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/snoopscan-com/packages/snoopscan-com-packages.yml
  title: ''
  type: SDKs
  url: packages/snoopscan-com-packages.yml
- group: build
  href: https://artifacts.apis.io/snoopscan-com/packages/snoopscan-com-packages.yml
  title: ''
  type: Packages
  url: packages/snoopscan-com-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://snoopscan.com/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.snoopscan.com`
- group: auth
  href: https://artifacts.apis.io/snoopscan-com/security/snoopscan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snoopscan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snoopscan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://snoopscan.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://snoopscan.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://snoopscan.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://snoopscan.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snoopscan.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snoopscan.com/privacy
- group: start
  title: ''
  type: Login
  url: https://snoopscan.com/login
- group: commercial
  href: https://artifacts.apis.io/snoopscan-com/terms/snoopscan-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snoopscan-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snoopscan-com/privacy/snoopscan-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snoopscan-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snoopscan-com/eligibility/snoopscan-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snoopscan-com-eligibility.yml
created: '2026-10-31'
description: SnoopScan is a web scraping API for AI agents that turns any website into clean markdown, HTML, links or JSON. It offers endpoints to scrape, crawl, map, search, extract, batch, and retrieve products, posts, monitor changes, and domain reports. The service is metered in credits with free and paid plans, supports MCP, and provides a REST JSON interface for developers.
finops:
- has_sources: true
  method: derived
  name: snoopscan-com Finops
  primary_unit: ''
  service_category: ''
  slug: snoopscan-com-finops
  template: true
image: https://snoopscan.com/brand/snoopscan-card-v3.webp
json_schemas:
- name: Body_parse_document_v1_parse_post
  property_count: 1
  slug: snoopscan-com-body-parse-document-v1-parse-post
- name: CompanyRequest
  property_count: 2
  slug: snoopscan-com-company-request
- name: CrawlRequest
  property_count: 15
  slug: snoopscan-com-crawl-request
- name: DomainReportRequest
  property_count: 4
  slug: snoopscan-com-domain-report-request
- name: DomainRequest
  property_count: 5
  slug: snoopscan-com-domain-request
- name: DomainScreenRequest
  property_count: 2
  slug: snoopscan-com-domain-screen-request
- name: DomainSnapshotsRequest
  property_count: 3
  slug: snoopscan-com-domain-snapshots-request
- name: ListingRequest
  property_count: 2
  slug: snoopscan-com-listing-request
- name: MonitorRequest
  property_count: 6
  slug: snoopscan-com-monitor-request
- name: ScrapeRequest
  property_count: 19
  slug: snoopscan-com-scrape-request
- name: SearchRequest
  property_count: 12
  slug: snoopscan-com-search-request
- name: SerpRequest
  property_count: 8
  slug: snoopscan-com-serp-request
- name: WatchFields
  property_count: 8
  slug: snoopscan-com-watch-fields
- name: WatchRequest
  property_count: 10
  slug: snoopscan-com-watch-request
- name: WatchUpdate
  property_count: 11
  slug: snoopscan-com-watch-update
jsonld:
- class_count: 38
  name: Snoopscan Com Context
  property_count: 100
  slug: snoopscan-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.snoopscan.com requiring OAuth.
  name: snoopscan-com MCP Server
  slug: snoopscan-com-mcp-yml
modified: '2026-10-31'
name: snoopscan-com
nav: Providers
network: true
overview: 'snoopscan-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Company API, Crawl API, Domain API, and 13 more. Tagged areas include Web Scraping, AI Agents, MCP, and Data Extraction.


  The snoopscan-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  snoopscan-com''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: snoopscan-com Plans Pricing
  plan_count: 5
  slug: snoopscan-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: snoopscan-com Rate Limits
  slug: snoopscan-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: snoopscan-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: snoopscan-com-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.43
  coverage:
    artifact_dirs: 36
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 64.4
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snoopscan-com/snoopscan-com-2026-11-03T143414.png
security:
- kind: authentication
  name: snoopscan-com Authentication
  slug: snoopscan-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: snoopscan-com Domain Security
  slug: snoopscan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: setup-snoopscan
  slug: snoopscan-com-setup-skill
  url: https://artifacts.apis.io/snoopscan-com/skills/snoopscan-com-setup-skill.md
slug: snoopscan-com
tags:
- Web Scraping
- AI Agents
- MCP
- Data Extraction
website: https://snoopscan.com/
---
