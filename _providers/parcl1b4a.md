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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Parcl Labs Agentic Access
  operation_count: 56
  slug: parcl1b4a-agentic-access
  summary_line: 56 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: For-sale listings activity — new listings, rolling counts, days on market, and inventory.
  name: Parcl Labs For Sale Market Metrics API
  slug: parcl1b4a-for-sale-market-metrics-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: 'Investor and operator activity in residential housing: purchase and sale ratios, owner names, portfolio composition.'
  name: Parcl Labs Investor Metrics API
  slug: parcl1b4a-investor-metrics-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: 'Aggregate market activity: housing stock, housing event counts, and all-cash share.'
  name: Parcl Labs Market Metrics API
  slug: parcl1b4a-market-metrics-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: Single-family new construction activity by market.
  name: Parcl Labs New Construction Metrics API
  slug: parcl1b4a-new-construction-metrics-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: 'Single-family portfolio rollups by investor: housing stock ownership, rental and sale listings counts, and event counts.'
  name: Parcl Labs Portfolio Metrics API
  slug: parcl1b4a-portfolio-metrics-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: Daily and monthly sale and rental price indices at the market and property level.
  name: Parcl Labs Price Feed API
  slug: parcl1b4a-price-feed-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: 'Unit-level property data: search by address or ID, retrieve event histories, and pull property metadata.'
  name: Parcl Labs Property API
  slug: parcl1b4a-property-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: Rental listings activity, gross yield, and motivation indices for renters and sellers.
  name: Parcl Labs Rental Market Metrics API
  slug: parcl1b4a-rental-market-metrics-api
- baseURL: https://api.parcllabs.com
  baseurl_source: declared
  description: Resolve place names, addresses, and IDs to `parcl_id`s. Search calls do not consume credits, so use them freely to locate the markets and properties you want to analyze.
  name: Parcl Labs Search API
  slug: parcl1b4a-search-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/parcl1b4a/agentic-access/parcl1b4a-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parcl1b4a-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/parcl1b4a/plans/parcl1b4a-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parcl1b4a-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parcl1b4a/rules/parcl1b4a-rules.yml
  title: ''
  type: Spectral
  url: rules/parcl1b4a-rules.yml
- group: design
  href: https://artifacts.apis.io/parcl1b4a/json-ld/parcl1b4a-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parcl1b4a-context.jsonld
- group: design
  href: https://artifacts.apis.io/parcl1b4a/vocabulary/parcl1b4a-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parcl1b4a-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parcl1b4a/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parcl1b4a/data-model/parcl1b4a-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parcl1b4a-data-model.yml
- group: operate
  href: https://artifacts.apis.io/parcl1b4a/changelog/parcl1b4a-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parcl1b4a-changelog.yml
- group: design
  href: https://artifacts.apis.io/parcl1b4a/errors/parcl1b4a-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parcl1b4a-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parcl1b4a/conformance/parcl1b4a-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parcl1b4a-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parcl1b4a/llms/parcl1b4a-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcl1b4a-llms.txt
- group: agent
  href: https://artifacts.apis.io/parcl1b4a/well-known/parcl1b4a-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parcl1b4a-well-known.yml
- group: other
  href: https://artifacts.apis.io/parcl1b4a/hosts/parcl1b4a-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parcl1b4a-hosts.yml
- group: other
  href: https://artifacts.apis.io/parcl1b4a/vendors/parcl1b4a-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parcl1b4a-vendors.yml
- group: build
  href: https://artifacts.apis.io/parcl1b4a/packages/parcl1b4a-packages.yml
  title: ''
  type: SDKs
  url: packages/parcl1b4a-packages.yml
- group: build
  href: https://artifacts.apis.io/parcl1b4a/packages/parcl1b4a-packages.yml
  title: ''
  type: Packages
  url: packages/parcl1b4a-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parcllabs.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.parcl.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parcl.co
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.parcllabs.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.parcl.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.parcl.co/getting-started/nxKkvMYVGNLScHEvioJKJe
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parcl.co/
- group: auth
  href: https://artifacts.apis.io/parcl1b4a/authentication/parcl1b4a-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parcl1b4a-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parcl1b4a/security/parcl1b4a-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcl1b4a-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcllabs.com
created: '2026-12-18'
description: Parcl Labs is a data‑analytics platform focused on the U.S. housing market. It provides live home‑price feeds, a Motivated Seller Index, price‑cut statistics, and supply metrics across metros, counties, cities, ZIP codes and states. The service aggregates daily updates from over a million listings, offering free searchable data and premium API access for developers building real‑estate applications, market research tools, and financial models.
image: https://parcllabs.com/images/og-imgs/og-default-compressed.jpg
json_schemas:
- name: ParclIdPFV3Params
  property_count: 4
  slug: parcl1b4a-parcl-id-pfv3-params
- name: PriceFeedV2GetPage
  property_count: 8
  slug: parcl1b4a-price-feed-v2-get-page
- name: PriceFeedV2Page
  property_count: 7
  slug: parcl1b4a-price-feed-v2-page
- name: PropertyEventsResponse
  property_count: 5
  slug: parcl1b4a-property-events-response
- name: QueryRequest
  property_count: 6
  slug: parcl1b4a-query-request
- name: SearchAddressQueryParams
  property_count: 6
  slug: parcl1b4a-search-address-query-params
jsonld:
- class_count: 120
  name: Parcl1B4A Context
  property_count: 95
  slug: parcl1b4a-context
layout: provider
modified: '2026-12-18'
name: Parcl Labs
nav: Providers
network: true
overview: 'Parcl Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including For Sale Market Metrics API, Investor Metrics API, Market Metrics API, and 6 more. Tagged areas include Real Estate, Data Analytics, Housing Market, and US Market.


  The Parcl Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parcl Labs'' developer surface includes changelog, support, engineering blog, getting-started guide, documentation, authentication, and 20 more developer resources.'
plans:
- name: Parcl Labs Plans Pricing
  plan_count: 5
  slug: parcl1b4a-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Parcl Labs API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 7
  slug: parcl1b4a-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.56
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Parcl Labs Authentication
  slug: parcl1b4a-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Parcl Labs Domain Security
  slug: parcl1b4a-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: parcl1b4a-for-sale-market-metrics-report
  slug: parcl1b4a-for-sale-market-metrics-report
  url: https://artifacts.apis.io/parcl1b4a/skills/parcl1b4a-for-sale-market-metrics-report.md
- name: parcl1b4a-investor-metrics-fetch-all
  slug: parcl1b4a-investor-metrics-fetch-all
  url: https://artifacts.apis.io/parcl1b4a/skills/parcl1b4a-investor-metrics-fetch-all.md
- name: parcl1b4a-market-metrics-sync
  slug: parcl1b4a-market-metrics-sync
  url: https://artifacts.apis.io/parcl1b4a/skills/parcl1b4a-market-metrics-sync.md
- name: parcl1b4a-portfolio-metrics-sync
  slug: parcl1b4a-portfolio-metrics-sync
  url: https://artifacts.apis.io/parcl1b4a/skills/parcl1b4a-portfolio-metrics-sync.md
- name: parcl1b4a-rental-market-metrics-fetch
  slug: parcl1b4a-rental-market-metrics-fetch
  url: https://artifacts.apis.io/parcl1b4a/skills/parcl1b4a-rental-market-metrics-fetch.md
slug: parcl1b4a
tags:
- Real Estate
- Data Analytics
- Housing Market
- US Market
website: https://parcllabs.com
---
