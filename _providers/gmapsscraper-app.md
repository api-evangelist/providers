---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides REST endpoints to search Google Maps business listings and retrieve data such as name, phone, website, rating, and place ID. Free tier allows 1,000 results per month with a demo API key.
  name: GMapsScraper API
  slug: gmapsscraper-api
- description: GMapsScraper API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: GMapsScraper API
  slug: gmapsscraper-app-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/gmapsscraper-app/plans/gmapsscraper-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gmapsscraper-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-app/rules/gmapsscraper-app-rules.yml
  title: ''
  type: Spectral
  url: rules/gmapsscraper-app-rules.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-app/json-ld/gmapsscraper-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gmapsscraper-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/gmapsscraper-app/vocabulary/gmapsscraper-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gmapsscraper-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-app/data-model/gmapsscraper-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gmapsscraper-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/gmapsscraper-app/conformance/gmapsscraper-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gmapsscraper-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gmapsscraper-app/llms/gmapsscraper-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmapsscraper-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/gmapsscraper-app/mcp/gmapsscraper-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gmapsscraper-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/gmapsscraper-app/hosts/gmapsscraper-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gmapsscraper-app-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://gmapsscraper.app/account/login/
- group: company
  title: ''
  type: Blog
  url: https://gmapsscraper.app/blog/
- group: auth
  href: https://artifacts.apis.io/gmapsscraper-app/security/gmapsscraper-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmapsscraper-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gmapsscraper.app
- group: docs
  title: ''
  type: Documentation
  url: https://gmapsscraper.app/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gmapsscraper.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gmapsscraper.app/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://gmapsscraper.app/pricing/
coverage:
  checked: '2026-12-25'
  detail: API documentation is public HTML but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is provided.
  evidence:
  - status: 200
    url: https://gmapsscraper.app/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: GMapsScraper provides a web‑based service and API that scrapes public Google Maps business listings and exports the data as CSV, Excel or JSON. Users can specify keywords, locations and filters to collect business names, addresses, phone numbers, websites and ratings. The platform offers a free tier with up to 1,000 results per month and paid plans starting at $19 for larger volumes. It runs the scraping on its own cloud servers, avoiding the need for users to manage proxies or code, and includes tools such as a Place ID finder and email extractor. The service is not affiliated with Google and explicitly states it operates independently.
image: https://gmapsscraper.app/og-image.jpg
json_schemas:
- name: GetApiV1EmailsResponse
  property_count: 7
  slug: gmapsscraper-app-get-api-v1-emails-response
- name: GetApiV1PlaceIdResponse
  property_count: 9
  slug: gmapsscraper-app-get-api-v1-place-id-response
- name: GetApiV1PlacesPlaceidResponse
  property_count: 1
  slug: gmapsscraper-app-get-api-v1-places-placeid-response
- name: GetApiV1SearchJobsIdResponse
  property_count: 7
  slug: gmapsscraper-app-get-api-v1-search-jobs-id-response
- name: PostApiV1SearchJobsRequest
  property_count: 4
  slug: gmapsscraper-app-post-api-v1-search-jobs-request
- name: PostApiV1SearchJobsResponse
  property_count: 1
  slug: gmapsscraper-app-post-api-v1-search-jobs-response
jsonld:
- class_count: 6
  name: Gmapsscraper App Context
  property_count: 28
  slug: gmapsscraper-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at gmapsscraper.app.
  name: GMapsScraper MCP Server
  slug: gmapsscraper-app-mcp-yml
modified: '2026-12-25'
name: GMapsScraper
nav: Providers
network: true
overview: 'GMapsScraper is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Scraping, Business Leads, and Google Maps.


  The GMapsScraper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GMapsScraper''s developer surface includes engineering blog, documentation, pricing, and 14 more developer resources.'
plans:
- name: GMapsScraper Plans Pricing
  plan_count: 4
  slug: gmapsscraper-app-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: GMapsScraper API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 1
  slug: gmapsscraper-app-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 29.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.68
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GMapsScraper Domain Security
  slug: gmapsscraper-app-domain-security
  summary_line: TLSv1.3
slug: gmapsscraper-app
tags:
- Company
- Web Scraping
- Business Leads
- Google Maps
website: https://gmapsscraper.app
---
