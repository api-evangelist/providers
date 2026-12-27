---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  - '{''url'': ''https://projectwren.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.wren.co/ — a different registrable domain (projectwren.com -> wren.co), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    dry_run_mode: true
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
    openapi_examples: partial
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
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.wren.co
  baseurl_source: spec
  description: Manage the prepaid credit balance
  name: Wren Credits API
  slug: wren-credits-api
- baseURL: https://www.wren.co
  baseurl_source: spec
  description: Create and list carbon offset orders by tonnage
  name: Wren Offset Orders API
  slug: wren-offset-orders-api
- baseURL: https://www.wren.co
  baseurl_source: spec
  conformant_ops: 0
  description: List available portfolios and their projects
  name: Wren Portfolios API
  slug: wren-portfolios-api
- baseURL: https://www.wren.co
  baseurl_source: spec
  description: List non-offsettable project funding
  name: Wren Project Donations API
  slug: wren-project-donations-api
- baseURL: https://www.wren.co
  baseurl_source: spec
  description: Fund a specific project by dollar amount
  name: Wren Project Orders API
  slug: wren-project-orders-api
- baseURL: https://www.wren.co
  baseurl_source: spec
  description: List purchase summaries with certificate URLs
  name: Wren Purchases API
  slug: wren-purchases-api
- baseURL: https://www.wren.co
  baseurl_source: spec
  description: Create and list tree-planting orders
  name: Wren Tree Orders API
  slug: wren-tree-orders-api
artifact_total: 17
collections:
- collection_type: postman
  name: Wren API
  slug: postman-wren-api
- collection_type: open
  name: Wren Credits API
  slug: open-wren-credits-api
- collection_type: open
  name: Wren Credits Offset Orders API
  slug: open-wren-offset-orders-api
- collection_type: open
  name: Wren Credits Portfolios API
  slug: open-wren-portfolios-api
- collection_type: open
  name: Wren Credits Project Donations API
  slug: open-wren-project-donations-api
- collection_type: open
  name: Wren Credits Project Orders API
  slug: open-wren-project-orders-api
- collection_type: open
  name: Wren Credits Purchases API
  slug: open-wren-purchases-api
- collection_type: open
  name: Wren Credits Tree Orders API
  slug: open-wren-tree-orders-api
common:
- group: auth
  href: https://artifacts.apis.io/wren/security/wren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wren-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.wren.co/blog
- group: company
  title: ''
  type: Website
  url: https://projectwren.com
created: '2026-07-17'
description: Wren is a company surfaced as a portfolio company of union-square-ventures and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wren.png
layout: provider
modified: '2026-10-06'
name: Wren
nav: Providers
network: true
overview: 'Wren publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Credits API, Offset Orders API, Portfolios API, and 4 more. Tagged areas include Company.


  The Wren catalog on APIs.io includes 1 Spectral governance ruleset.


  Wren''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Wren API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 5
  slug: wren-rules
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 9.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.4
  coverage:
    artifact_dirs: 23
    catalog_earned: 21.5
    catalog_earned_first_party: 0.0
    catalog_gap: 93.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 16.3
    developer_ergonomics: 2.3
    discoverability: 30.4
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wren/wren-2026-09-02T171014.png
security:
- kind: domain-security
  name: Wren Domain Security
  slug: wren-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wren
tags:
- Company
website: https://projectwren.com
---
