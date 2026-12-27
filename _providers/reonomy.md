---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Reonomy Agentic Access
  operation_count: 5
  slug: reonomy-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.reonomy.com/v2
  baseurl_source: declared
  description: Retrieve detailed property records by ID.
  name: Reonomy Property API
  slug: reonomy-property-api
- baseURL: https://api.reonomy.com/v2
  baseurl_source: declared
  description: Search and resolve commercial real-estate properties.
  name: Reonomy Search API
  slug: reonomy-search-api
artifact_total: 12
collections:
- collection_type: open
  name: Reonomy Property API
  slug: open-reonomy-property-api
- collection_type: open
  name: Reonomy Property Search API
  slug: open-reonomy-search-api
- collection_type: open
  name: Reonomy Property API
  slug: open-reonomy
common:
- group: agent
  href: https://artifacts.apis.io/reonomy/agentic-access/reonomy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reonomy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reonomy/security/reonomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reonomy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reonomy/authentication/reonomy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reonomy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reonomy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reonomy
- group: company
  title: ''
  type: Website
  url: https://www.reonomy.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.reonomy.com/v2/docs/
- group: commercial
  href: https://artifacts.apis.io/reonomy/plans/reonomy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reonomy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reonomy/rate-limits/reonomy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reonomy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reonomy/finops/reonomy-finops.yml
  title: ''
  type: FinOps
  url: finops/reonomy-finops.yml
created: '2026-06-21'
description: Reonomy (an Altus Group company) is a commercial real-estate property-intelligence platform whose REST API delivers property search, property detail, ownership, mortgage, sales and debt, tax, tenant, and contact / skip-trace data across U.S. commercial real estate. The API resolves addresses to a stable Reonomy property ID and returns rich detail records keyed by that ID.
finops:
- has_sources: true
  method: generated
  name: Reonomy Finops
  primary_unit: ''
  service_category: Data and Analytics
  slug: reonomy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reonomy.png
layout: provider
modified: '2026-06-21'
name: Reonomy
nav: Providers
network: true
overview: 'Reonomy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Property API and Search API. Tagged areas include Commercial Real Estate, Property Data, Property Intelligence, Ownership, and Skip Trace.


  The Reonomy catalog on APIs.io includes 1 Spectral governance ruleset.


  Reonomy''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Reonomy Plans Pricing
  plan_count: 2
  slug: reonomy-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Reonomy Rate Limits
  slug: reonomy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Reonomy API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: reonomy-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.44
  coverage:
    artifact_dirs: 13
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reonomy/reonomy-2026-09-02T153447.png
security:
- kind: authentication
  name: Reonomy Authentication
  slug: reonomy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reonomy Domain Security
  slug: reonomy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reonomy
tags:
- Commercial Real Estate
- Property Data
- Property Intelligence
- Ownership
- Skip Trace
website: https://www.reonomy.com
---
