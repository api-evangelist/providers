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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Neighbor Agentic Access
  operation_count: 2
  slug: neighbor-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.neighbor.com
  baseurl_source: declared
  description: The Public API from Neighbor — 2 operation(s) for public.
  name: Neighbor Public API
  slug: neighbor-public-api
artifact_total: 10
collections:
- collection_type: open
  name: Neighbor Public API
  slug: open-neighbor-public-api
- collection_type: open
  name: Neighbor API
  slug: open-neighbor
common:
- group: commercial
  href: https://artifacts.apis.io/neighbor/plans/neighbor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neighbor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/neighbor/rate-limits/neighbor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neighbor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neighbor/finops/neighbor-finops.yml
  title: ''
  type: FinOps
  url: finops/neighbor-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.neighbor.com/storage-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.neighbor.com/storage-blog/feed/
- group: company
  title: ''
  type: Website
  url: https://neighbor.com
- group: agent
  href: https://artifacts.apis.io/neighbor/agentic-access/neighbor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neighbor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neighbor/security/neighbor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neighbor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neighbor/authentication/neighbor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neighbor-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neiybor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neighbor
created: '2025-02-09'
description: The Neighbor API allows trusted hosts to retrieve reports related to their account, including active reservations and payout transfers.
finops:
- has_sources: false
  method: generated
  name: Neighbor Finops
  primary_unit: request
  service_category: API
  slug: neighbor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neighbor.png
layout: provider
modified: '2026-10-06'
name: Neighbor
nav: Providers
network: true
overview: 'Neighbor publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Storage, Marketplace, and Reporting.


  The Neighbor catalog on APIs.io includes 1 Spectral governance ruleset.


  Neighbor''s developer surface includes engineering blog, authentication, and 9 more developer resources.'
plans:
- name: Neighbor Plans Pricing
  plan_count: 3
  slug: neighbor-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Neighbor Rate Limits
  slug: neighbor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Neighbor API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: neighbor-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 28.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/neighbor/neighbor-2026-06-20T190130.png
security:
- kind: authentication
  name: Neighbor Authentication
  slug: neighbor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Neighbor Domain Security
  slug: neighbor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: neighbor
tags:
- Storage
- Marketplace
- Reporting
website: https://neighbor.com
---
