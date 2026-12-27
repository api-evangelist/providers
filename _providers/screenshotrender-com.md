---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified API for web search, scrape, parse, map, crawl and screenshot services.
  name: ScreenshotRender API
  slug: screenshotrender-api
- baseURL: https://www.screenshotrender.com
  baseurl_source: declared
  description: ScreenshotRender API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: ScreenshotRender API
  slug: screenshotrender-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/screenshotrender-com/plans/screenshotrender-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenshotrender-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenshotrender-com/rules/screenshotrender-com-rules.yml
  title: ''
  type: Spectral
  url: rules/screenshotrender-com-rules.yml
- group: design
  href: https://artifacts.apis.io/screenshotrender-com/json-ld/screenshotrender-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/screenshotrender-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/screenshotrender-com/vocabulary/screenshotrender-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screenshotrender-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/screenshotrender-com/data-model/screenshotrender-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/screenshotrender-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/screenshotrender-com/authentication/screenshotrender-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screenshotrender-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/screenshotrender-com/conformance/screenshotrender-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenshotrender-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screenshotrender-com/llms/screenshotrender-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenshotrender-com-llms.txt
- group: other
  href: https://artifacts.apis.io/screenshotrender-com/hosts/screenshotrender-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenshotrender-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenshotrender-com/vendors/screenshotrender-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenshotrender-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/screenshotrender-com/packages/screenshotrender-com-packages.yml
  title: ''
  type: SDKs
  url: packages/screenshotrender-com-packages.yml
- group: build
  href: https://artifacts.apis.io/screenshotrender-com/packages/screenshotrender-com-packages.yml
  title: ''
  type: Packages
  url: packages/screenshotrender-com-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.screenshotrender.com/playground
- group: start
  title: ''
  type: Login
  url: https://www.screenshotrender.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.screenshotrender.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.screenshotrender.com/ai-onboarding
- group: auth
  href: https://artifacts.apis.io/screenshotrender-com/security/screenshotrender-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenshotrender-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.screenshotrender.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.screenshotrender.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.screenshotrender.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.screenshotrender.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.screenshotrender.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.screenshotrender.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@screenshotrender.com
coverage:
  checked: '2026-12-06'
  detail: Documentation is available as Markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://docs.screenshotrender.com/api-reference/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: ScreenshotRender provides a unified API that enables AI agents to search the web, scrape pages into Markdown, parse documents, map site structures, and capture screenshots. Users receive 100 free credits on signup without a credit card, and the service offers scalable pricing for higher usage.
image: https://www.screenshotrender.com/opengraph-image?9666608de454188b
json_schemas:
- name: GetApiV1CrawlCrawlidResponse
  property_count: 8
  slug: screenshotrender-com-get-api-v1-crawl-crawlid-response
- name: GetCrawlIdResponse
  property_count: 4
  slug: screenshotrender-com-get-crawl-id-response
- name: GetPdf170603762Response
  property_count: 3
  slug: screenshotrender-com-get-pdf170603762-response
- name: GetResponse
  property_count: 3
  slug: screenshotrender-com-get-response
- name: PostApiV1ParseResponse
  property_count: 4
  slug: screenshotrender-com-post-api-v1-parse-response
- name: PostApiV1SearchResponse
  property_count: 2
  slug: screenshotrender-com-post-api-v1-search-response
jsonld:
- class_count: 16
  name: Screenshotrender Com Context
  property_count: 20
  slug: screenshotrender-com-context
layout: provider
modified: '2026-12-06'
name: ScreenshotRender
nav: Providers
network: true
overview: 'ScreenshotRender is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Web Scraping, Search, and RAG.


  The ScreenshotRender catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScreenshotRender''s developer surface includes authentication, sandbox, API reference, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: ScreenshotRender Plans Pricing
  plan_count: 4
  slug: screenshotrender-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ScreenshotRender API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: screenshotrender-com-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ScreenshotRender Authentication
  slug: screenshotrender-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ScreenshotRender Domain Security
  slug: screenshotrender-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: screenshotrender-com
tags:
- Web Scraping
- Search
- RAG
website: https://www.screenshotrender.com
---
