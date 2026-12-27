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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ion Group Agentic Access
  operation_count: 3
  slug: ion-group-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Detailed profiling of Special Purpose Acquisition Companies (SPACs). Gain access to real-time content and analytics covering the full spectrum of the SPAC market, from IPO Filing/Pricing, additional f
  name: Ion Group Dealogic Analytics SPAC API
  slug: dealogic-analytics-spac-api
- baseURL: https://api.acuris.com
  baseurl_source: declared
  description: Get list of entities
  name: Ion Group Entities API
  slug: ion-group-entities-api
artifact_total: 11
collections:
- collection_type: open
  name: Ion Group Acuris Entities API
  slug: open-ion-group-entities-api
- collection_type: open
  name: Ion Group Acuris Entities API
  slug: open-ion-group
common:
- group: commercial
  href: https://artifacts.apis.io/ion-group/plans/ion-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ion-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ion-group/rate-limits/ion-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ion-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ion-group/finops/ion-group-finops.yml
  title: ''
  type: FinOps
  url: finops/ion-group-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://iongroup.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/ion-group/agentic-access/ion-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ion-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ion-group/security/ion-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ion-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ion-group/authentication/ion-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ion-group-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iongroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iongroup
- group: company
  title: ''
  type: Website
  url: https://iongroup.com/
- group: start
  title: ''
  type: Portal
  url: https://iongroup.com/analytics/data-portal/
- group: build
  title: ''
  type: Integrations
  url: https://iongroup.com/partners/
created: '2024-04-14'
description: ION Group is a visionary innovator delivering mission-critical trading and workflow automation software to financial institutions, corporations, central banks, and governments. ION helps customers improve decision-making, simplify complex processes, and empower people through automation.
finops:
- has_sources: false
  method: generated
  name: Ion Group Finops
  primary_unit: request
  service_category: API
  slug: ion-group-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ion-group.png
layout: provider
modified: '2026-10-06'
name: Ion Group
nav: Providers
network: true
overview: 'Ion Group publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Entities API, and 1 more. Tagged areas include Analytics, Finance, Financial Services, and Trading.


  The Ion Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Ion Group''s developer surface includes authentication, developer portal, and 10 more developer resources.'
plans:
- name: Ion Group Plans Pricing
  plan_count: 3
  slug: ion-group-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Ion Group Rate Limits
  slug: ion-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Ion Group API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: ion-group-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.6
      score: 12.6
      weight: 0.15
    base: 29.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ion-group/ion-group-2026-06-20T183527.png
security:
- kind: authentication
  name: Ion Group Authentication
  slug: ion-group-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ion Group Domain Security
  slug: ion-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ion-group
tags:
- Analytics
- Finance
- Financial Services
- Trading
website: https://iongroup.com/
---
