---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: ragfeed-de Agentic Access
  operation_count: 44
  slug: ragfeed-de-agentic-access
  summary_line: 44 operations · 21 acting
api_count: 1
apis:
- description: Turn websites into LLM-ready markdown and structured data via scraping, crawling, mapping, searching, and extraction.
  name: Ragfeed API
  slug: ragfeed-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Batch API from ragfeed-de, for batch.
  name: ragfeed-de Batch API
  phrasing_intents:
  - id: batch_scrape_v2_batch_scrape_post
    intent: Scrape a batch of URLs
    question: How do I scrape a list of websites and get their cleaned content back?
  - id: batch_status_v2_batch_scrape__job_id__get
    intent: Check a batch scrape job
    question: Has my batch scrape finished yet?
  - id: batch_cancel_v2_batch_scrape__job_id__delete
    intent: Cancel a batch scrape job
    question: How do I stop a batch scrape that's still running?
  - id: batch_errors_v2_batch_scrape__job_id__errors_get
    intent: List errors from a batch scrape
    question: Which URLs failed in my batch scrape?
  phrasing_ops: 4
  slug: ragfeed-de-batch-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Crawl API from ragfeed-de, for crawl.
  name: ragfeed-de Crawl API
  phrasing_intents:
  - id: crawl_params_preview_v2_crawl_params_preview_post
    intent: Preview how a crawl will extract a page
    question: How would a crawl extract a page with a custom prompt?
  - id: crawl_v2_crawl_post
    intent: Crawl a website
    question: How do I crawl a website and extract its content?
  - id: crawl_active_v2_crawl_active_get
    intent: List active crawls
    question: Which crawls are running right now?
  - id: crawl_status_v2_crawl__job_id__get
    intent: Check a crawl job's status
    question: Is my crawl finished?
  - id: crawl_cancel_v2_crawl__job_id__delete
    intent: Cancel a crawl job
    question: How do I stop a crawl that is taking too long?
  - id: crawl_errors_v2_crawl__job_id__errors_get
    intent: List errors from a crawl
    question: What went wrong in my crawl?
  phrasing_ops: 6
  slug: ragfeed-de-crawl-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Extract API from ragfeed-de, for extract.
  name: ragfeed-de Extract API
  phrasing_intents:
  - id: extract_v2_extract_post
    intent: Extract structured data from URLs
    question: How do I turn a website into markdown and structured data?
  - id: extract_status_v2_extract__job_id__get
    intent: Check an extraction job
    question: Has my extraction job finished?
  phrasing_ops: 2
  slug: ragfeed-de-extract-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Map API from ragfeed-de, for map.
  name: ragfeed-de Map API
  phrasing_intents:
  - id: map_endpoint_v2_map_post
    intent: Map a website's structure
    question: How do I crawl a website and return its structure as markdown?
  phrasing_ops: 1
  slug: ragfeed-de-map-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Monitor API from ragfeed-de, for monitor.
  name: ragfeed-de Monitor API
  phrasing_intents:
  - id: monitor_create_v2_monitor_post
    intent: Create a data monitor
    question: How do I set up a monitor that checks my targets on a schedule?
  - id: monitor_list_v2_monitor_get
    intent: List data monitors
    question: Which data monitors are set up in Ragfeed?
  - id: monitor_estimate_v2_monitor_estimate_post
    intent: Estimate a monitor's cost
    question: How many checks would a monitor run before I pay for it?
  - id: monitor_get_v2_monitor__monitor_id__get
    intent: Get a data monitor
    question: What schedule and targets does a particular monitor have?
  - id: monitor_update_v2_monitor__monitor_id__patch
    intent: Update a data monitor
    question: Can I change the schedule of an existing monitor?
  - id: monitor_delete_v2_monitor__monitor_id__delete
    intent: Delete a data monitor
    question: How do I stop and remove a monitor?
  - id: monitor_run_v2_monitor__monitor_id__run_post
    intent: Run a monitor now
    question: How do I trigger a monitor check immediately?
  - id: monitor_checks_v2_monitor__monitor_id__checks_get
    intent: List a monitor's checks
    question: Which checks has a monitor run?
  phrasing_ops: 9
  slug: ragfeed-de-monitor-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Parse API from ragfeed-de, for parse.
  name: ragfeed-de Parse API
  phrasing_intents:
  - id: parse_v2_parse_post
    intent: Parse a document into markdown and structured data
    question: How do I turn a PDF or Word document into markdown for an LLM?
  phrasing_ops: 1
  slug: ragfeed-de-parse-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Scrape API from ragfeed-de, for scrape.
  name: ragfeed-de Scrape API
  phrasing_intents:
  - id: scrape_v2_scrape_post
    intent: Scrape a web page to markdown
    question: How do I turn a web page into clean markdown for an LLM?
  phrasing_ops: 1
  slug: ragfeed-de-scrape-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Search API from ragfeed-de, for search.
  name: ragfeed-de Search API
  phrasing_intents:
  - id: search_endpoint_v2_search_post
    intent: Search websites for answers
    question: How do I search websites for answers with RAGFeed?
  phrasing_ops: 1
  slug: ragfeed-de-search-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The Team API from ragfeed-de, for team.
  name: ragfeed-de Team API
  phrasing_intents:
  - id: credit_usage_v2_team_credit_usage_get
    intent: See my team's credit usage
    question: How many credits has my team used so far?
  - id: credit_usage_historical_v2_team_credit_usage_historical_get
    intent: See historical team credit usage
    question: How has my team's credit usage trended over time?
  - id: queue_status_v2_team_queue_status_get
    intent: Check the team queue status
    question: Is the team queue currently processing jobs?
  phrasing_ops: 3
  slug: ragfeed-de-team-api
- baseURL: https://api.ragfeed.de
  baseurl_source: declared
  description: The v1 (legacy) API from ragfeed-de, for v1 (legacy).
  name: ragfeed-de v1 (legacy) API
  phrasing_intents:
  - id: scrape_v1_scrape_post
    intent: Scrape a single website
    question: How do I scrape one website into markdown for an LLM?
  - id: crawl_v1_crawl_post
    intent: Crawl a website
    question: How do I crawl a whole website for an LLM?
  - id: crawl_active_v1_crawl_active_get
    intent: List active crawls
    question: Which website crawls are still running?
  - id: crawl_status_v1_crawl__job_id__get
    intent: Check a crawl job's status
    question: Has my website crawl finished?
  - id: crawl_cancel_v1_crawl__job_id__delete
    intent: Cancel a crawl
    question: How do I stop a website crawl I started?
  - id: crawl_errors_v1_crawl__job_id__errors_get
    intent: Get errors from a crawl
    question: Which pages failed in my website crawl?
  - id: batch_scrape_v1_batch_scrape_post
    intent: Scrape many URLs in one batch
    question: Can I scrape a list of URLs in one request?
  - id: batch_status_v1_batch_scrape__job_id__get
    intent: Check a batch scrape job's status
    question: Has my batch scrape finished?
  phrasing_ops: 16
  slug: ragfeed-de-v1-legacy-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/ragfeed-de/capabilities/ragfeed-de-capability-edges.yml
  title: ragfeed-de Business Capability Map
  type: CapabilityMap
  url: capabilities/ragfeed-de-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ragfeed-de/security/ragfeed-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ragfeed-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ragfeed-de/authentication/ragfeed-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ragfeed-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/ragfeed-de/lifecycle/ragfeed-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ragfeed-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ragfeed-de/conformance/ragfeed-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ragfeed-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ragfeed-de/llms/ragfeed-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ragfeed-de-llms.txt
- group: auth
  href: https://artifacts.apis.io/ragfeed-de/well-known/ragfeed-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ragfeed-de-security.txt
- group: auth
  href: https://artifacts.apis.io/ragfeed-de/well-known/ragfeed-de-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ragfeed-de-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ragfeed-de/well-known/ragfeed-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ragfeed-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/ragfeed-de/hosts/ragfeed-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ragfeed-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/ragfeed-de/vendors/ragfeed-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ragfeed-de-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://ragfeed.de/signup
- group: auth
  href: https://artifacts.apis.io/ragfeed-de/security/ragfeed-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ragfeed-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ragfeed-de/security/ragfeed-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ragfeed-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ragfeed.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ragfeed.de/entwickler
- group: docs
  title: ''
  type: Documentation
  url: https://ragfeed.de/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ragfeed.de/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://ragfeed.de/so-funktionierts
- group: operate
  title: ''
  type: Support
  url: https://ragfeed.de/kontakt
- group: company
  title: ''
  type: Blog
  url: https://ragfeed.de/unternehmen
- group: commercial
  title: ''
  type: Pricing
  url: https://ragfeed.de/preise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ragfeed.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ragfeed.de/datenschutz
- group: commercial
  href: https://artifacts.apis.io/ragfeed-de/terms/ragfeed-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ragfeed-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ragfeed-de/privacy/ragfeed-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ragfeed-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ragfeed-de/eligibility/ragfeed-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ragfeed-de-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ragfeed-de/ai-preferences/ragfeed-de-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ragfeed-de-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.ragfeed.de/openapi.json
  - status: null
    url: https://ragfeed.de/openapi.json
  - status: 401
    url: https://api.ragfeed.de/mcp
  - status: 401
    url: https://ragfeed.de/mcp
  - status: 200
    url: https://ragfeed.de/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Ragfeed provides a Web‑Scraping API tailored for AI applications, hosted on servers in Germany. It offers compliance‑focused data extraction for enterprises, enabling monitoring of regulatory and government sites, SaaS product data, and more. The service includes features such as EU‑hosting for data protection, customizable chunking, and integrations with popular AI tools like Claude, n8n, Make, Dify, LangChain, and LlamaIndex. Ragfeed aims to help developers quickly ingest web data for AI models while ensuring privacy and regulatory compliance.
image: https://ragfeed.de/static/og.png?v=60ae9b3e8f
json_schemas:
- name: BatchScrapeRequest
  property_count: 26
  slug: ragfeed-de-batch-scrape-request
- name: CrawlRequest
  property_count: 19
  slug: ragfeed-de-crawl-request
- name: ExtractRequest
  property_count: 10
  slug: ragfeed-de-extract-request
- name: MonitorUpdateRequest
  property_count: 9
  slug: ragfeed-de-monitor-update-request
- name: ScrapeRequest
  property_count: 23
  slug: ragfeed-de-scrape-request
- name: SearchRequest
  property_count: 13
  slug: ragfeed-de-search-request
jsonld:
- class_count: 20
  name: Ragfeed De Context
  property_count: 88
  slug: ragfeed-de-context
layout: provider
modified: '2026-10-31'
name: ragfeed-de
nav: Providers
network: true
overview: 'ragfeed-de publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Batch API, Crawl API, Extract API, and 8 more. Tagged areas include Web Scraping, Ai Data, EU Hosting, Compliance, and Software-as-a-Service.


  The ragfeed-de catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ragfeed-de''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 21 more developer resources.'
plans:
- name: ragfeed-de Plans Pricing
  plan_count: 4
  slug: ragfeed-de-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: ragfeed-de Rate Limits
  slug: ragfeed-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: ragfeed-de API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: ragfeed-de-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.24
  coverage:
    artifact_dirs: 37
    catalog_earned: 76.5
    catalog_earned_first_party: 24.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 55.8
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ragfeed-de/ragfeed-de-2026-11-03T141909.png
security:
- kind: authentication
  name: ragfeed-de Authentication
  slug: ragfeed-de-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ragfeed-de Domain Security
  slug: ragfeed-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ragfeed-de Vulnerability Disclosure
  slug: ragfeed-de-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: crawl
  slug: crawl
  url: https://artifacts.apis.io/ragfeed-de/skills/crawl.md
- name: map
  slug: map
  url: https://artifacts.apis.io/ragfeed-de/skills/map.md
- name: parse
  slug: parse
  url: https://artifacts.apis.io/ragfeed-de/skills/parse.md
- name: scrape
  slug: scrape
  url: https://artifacts.apis.io/ragfeed-de/skills/scrape.md
slug: ragfeed-de
tags:
- Web Scraping
- Ai Data
- EU Hosting
- Compliance
- Software-as-a-Service
website: https://ragfeed.de/
---
