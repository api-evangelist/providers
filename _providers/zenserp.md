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
  - sandbox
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
    event_surface_described: verified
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Zenserp Agentic Access
  operation_count: 13
  slug: zenserp-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.zenserp.com/api/v1
  baseurl_source: declared
  description: 'Asynchronous batch endpoint for very large SERP datasets. Jobs are submitted together and results are POSTed back to a caller-supplied webhook_url, or polled by batch id. Available on the Medium plan '
  name: Zenserp Batch API
  phrasing_intents:
  - id: listBatches
    intent: List my submitted SERP batches
    question: Which SERP batches have I submitted?
  - id: submitBatch
    intent: Submit a batch of SERP jobs
    question: How do I fetch a large number of SERP results in one go?
  - id: getBatch
    intent: Check a batch's status and results
    question: Has my batch finished yet?
  phrasing_ops: 3
  slug: zenserp-batch-api
- baseURL: https://app.zenserp.com/api/v2
  baseurl_source: declared
  description: 'Reference list endpoints publishing the enumerations the Search API parameters must draw from: supported interface languages (hl), countries (gl), canonical Google geo-targeting locations, and search-'
  name: Zenserp Lists API
  phrasing_intents:
  - id: listLanguages
    intent: List supported Google search languages
    question: Which language codes can I use for Google search results?
  - id: listCountries
    intent: List supported Google search countries
    question: Which country codes can I use for Google search results?
  - id: listLocations
    intent: List supported Google geo locations
    question: Which locations can I target for Google search results?
  - id: listEngines
    intent: List supported Google search engines
    question: Which Google search engines can I use for results?
  phrasing_ops: 4
  slug: zenserp-lists-api
- baseURL: https://app.zenserp.com/api/v2
  baseurl_source: declared
  description: Core search endpoint. One GET operation returns Google web, image, video, news, shopping and maps results (selected with tbm) plus Bing, Yandex, DuckDuckGo and YouTube results (selected with search_en
  name: Zenserp Search API
  phrasing_intents:
  - id: search
    intent: Search Google, Bing, Yandex or DuckDuckGo
    question: How do I search Google for a keyword and get the top results?
  - id: getStatus
    intent: Check how many API requests remain
    question: How many search requests are left on my API key?
  - id: getStatusPost
    intent: Check remaining requests with a POST
    question: Can I check my remaining request quota with a POST request?
  phrasing_ops: 3
  slug: zenserp-search-api
- baseURL: https://app.zenserp.com/api/v1
  baseurl_source: declared
  description: Google Shopping product page endpoint, resolving a single product variant by product_id or a full product cluster across all merchants by gpc_id. Product ids are obtained from a shopping search. Serve
  name: Zenserp Shopping Product Page API
  phrasing_intents:
  - id: shoppingProductPage
    intent: Get a shopping product page
    question: How do I get the product details for a Google Shopping product ID?
  phrasing_ops: 1
  slug: zenserp-shopping-api
- baseURL: https://app.zenserp.com/api/v1
  baseurl_source: declared
  description: Google Trends endpoints exposing keyword interest over time for one or more keywords, and the currently trending searches for a category, language and region. Served from the v1 base, not v2.
  name: Zenserp Trends API
  phrasing_intents:
  - id: trendsSearch
    intent: Get Google Trends for keywords
    question: How do I compare Google Trends for several keywords?
  - id: trendsTrending
    intent: Get currently trending Google searches
    question: What are the hottest trending searches right now?
  phrasing_ops: 2
  slug: zenserp-trends-api
artifact_total: 27
asyncapis:
- description: ''
  name: Zenserp Batch Webhooks
  slug: zenserp-batch-webhooks
collections:
- collection_type: open
  name: Zenserp Batch API
  slug: open-zenserp-batch-api
- collection_type: open
  name: Zenserp Lists API
  slug: open-zenserp-lists-api
- collection_type: open
  name: Zenserp Search API
  slug: open-zenserp-search-api
- collection_type: open
  name: Zenserp Shopping Product Page API
  slug: open-zenserp-shopping-api
- collection_type: open
  name: Zenserp Trends API
  slug: open-zenserp-trends-api
common:
- group: agent
  href: https://artifacts.apis.io/zenserp/agentic-access/zenserp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenserp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zenserp/security/zenserp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenserp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zenserp/authentication/zenserp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenserp-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://zenserp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.zenserp.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://zenserp.com/pricing-plans/
- group: company
  title: ''
  type: Blog
  url: https://zenserp.com/blog/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zenserp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apilayer/
- group: other
  title: ''
  type: X
  url: https://twitter.com/apilayer
- group: commercial
  href: https://artifacts.apis.io/zenserp/plans/zenserp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenserp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zenserp/rate-limits/zenserp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zenserp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zenserp/finops/zenserp-finops.yml
  title: ''
  type: FinOps
  url: finops/zenserp-finops.yml
- group: build
  href: https://artifacts.apis.io/zenserp/packages/zenserp-packages.yml
  title: ''
  type: Packages
  url: packages/zenserp-packages.yml
- group: build
  href: https://artifacts.apis.io/zenserp/packages/zenserp-packages.yml
  title: ''
  type: SDKs
  url: packages/zenserp-packages.yml
- group: agent
  href: https://artifacts.apis.io/zenserp/llms/zenserp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenserp-llms.txt
- group: design
  href: https://artifacts.apis.io/zenserp/conventions/zenserp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenserp-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenserp/errors/zenserp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zenserp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zenserp/lifecycle/zenserp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zenserp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zenserp/conformance/zenserp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenserp-conformance.yml
- group: design
  href: https://artifacts.apis.io/zenserp/data-model/zenserp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zenserp-data-model.yml
- group: start
  href: https://artifacts.apis.io/zenserp/sandbox/zenserp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zenserp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zenserp/asyncapi/zenserp-batch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zenserp-batch-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zenserp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/zenserp/overlays/zenserp-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zenserp-search-overlay.yaml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/collections/a888b56749cd50cc525d
- group: docs
  title: ''
  type: APIReference
  url: https://app.zenserp.com/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.zenserp.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.zenserp.com/register
- group: start
  title: ''
  type: Login
  url: https://app.zenserp.com/login
- group: operate
  title: ''
  type: Support
  url: https://apilayer.com/support
- group: operate
  title: ''
  type: Contact
  url: https://zenserp.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zenserp.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zenserp.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenserp
created: '2026-06-13'
description: Zenserp is a Google SERP API that enables developers to fetch live, structured search engine results in real time without interruption. The API supports web, image, video, news, shopping, maps, YouTube, Bing, Yandex, DuckDuckGo, reverse image, and trends search types across 200+ countries, returning clean JSON responses. It offers geolocation-based queries, batch endpoints, keyword search volume and CPC data, and a bulk index checker tool, with a 99.9% uptime SLA.
examples:
- key_count: 2
  name: Zenserp Batch Search Example
  slug: zenserp-batch-search-example
- key_count: 3
  name: Zenserp Image Search Example
  slug: zenserp-image-search-example
- key_count: 6
  name: Zenserp Web Search Example
  slug: zenserp-web-search-example
finops:
- has_sources: true
  method: derived
  name: Zenserp Finops
  primary_unit: searches
  service_category: ''
  slug: zenserp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenserp.png
json_schemas:
- name: Zenserp Search Response
  property_count: 14
  slug: zenserp-search-response
jsonld:
- class_count: 17
  name: Zenserp Context
  property_count: 59
  slug: zenserp-context
layout: provider
modified: '2026-08-13'
name: Zenserp
nav: Providers
network: true
overview: 'Zenserp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Batch API, Lists API, Search API, and 2 more. Tagged areas include SERP, Search Engine Results, Google Search, Web Scraping, and SEO.


  The Zenserp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zenserp''s developer surface includes authentication, documentation, pricing, engineering blog, sandbox, API reference, signup flow, and 28 more developer resources.'
plans:
- name: Zenserp Plans Pricing
  plan_count: 7
  slug: zenserp-plans-pricing
- name: Zenserp Price Estimates
  plan_count: 0
  slug: zenserp-price-estimates
random_paper: 15
rate_limits:
- limit_count: 7
  name: Zenserp Rate Limits
  slug: zenserp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zenserp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zenserp-jsonschema-spectral-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.39
  coverage:
    artifact_dirs: 36
    catalog_earned: 78.3
    catalog_earned_first_party: 24.0
    catalog_gap: 36.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 14.4
    contract_quality: 63.9
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zenserp/zenserp-2026-06-20T201820.png
security:
- kind: authentication
  name: Zenserp Authentication
  slug: zenserp-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Zenserp Domain Security
  slug: zenserp-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: zenserp-ad-verification
  slug: zenserp-ad-verification
  url: https://artifacts.apis.io/zenserp/skills/zenserp-ad-verification.md
- name: zenserp-bulk-serp-batch
  slug: zenserp-bulk-serp-batch
  url: https://artifacts.apis.io/zenserp/skills/zenserp-bulk-serp-batch.md
- name: zenserp-rank-tracking
  slug: zenserp-rank-tracking
  url: https://artifacts.apis.io/zenserp/skills/zenserp-rank-tracking.md
slug: zenserp
tags:
- SERP
- Search Engine Results
- Google Search
- Web Scraping
- SEO
- Image Search
- News Search
- Shopping Search
- Maps
- YouTube Search
- Bing
- Yandex
- DuckDuckGo
- Geolocation
- Keyword Research
website: https://zenserp.com/
---
