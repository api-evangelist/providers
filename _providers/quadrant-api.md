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
    operation_distinctiveness: na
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
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Quadrant API Agentic Access
  operation_count: 1
  slug: quadrant-api-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.qis.io
  baseurl_source: declared
  description: The v2 alerts API from Quadrant API — 1 operation(s) for v2 alerts.
  name: Quadrant API v2 alerts API
  slug: quadrant-api-v2-alerts-api
artifact_total: 10
collections:
- collection_type: open
  name: Quadrant v2 alerts API
  slug: open-quadrant-api-v2-alerts-api
- collection_type: open
  name: Quadrant API
  slug: open-quadrant-api
common:
- group: commercial
  href: https://artifacts.apis.io/quadrant-api/plans/quadrant-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quadrant-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quadrant-api/rate-limits/quadrant-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quadrant-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quadrant-api/finops/quadrant-api-finops.yml
  title: ''
  type: FinOps
  url: finops/quadrant-api-finops.yml
- group: other
  href: https://artifacts.apis.io/quadrant-api/capabilities/quadrant-api-capability-edges.yml
  title: Quadrant API Business Capability Map
  type: CapabilityMap
  url: capabilities/quadrant-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quadrant-api/agentic-access/quadrant-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quadrant-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quadrant-api/security/quadrant-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quadrant-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quadrant-api/authentication/quadrant-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quadrant-api-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quadrantprotocol
created: '2025-02-12'
description: The Quadrant API currently allows users to retrieve alert data by their client ID.
finops:
- has_sources: false
  method: generated
  name: Quadrant API Finops
  primary_unit: request
  service_category: API
  slug: quadrant-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quadrant-api.png
layout: provider
modified: '2026-05-19'
name: Quadrant API
nav: Providers
network: true
overview: 'Quadrant API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: v2 alerts API. Tagged areas include Alerts, Security, and Threat Intelligence.


  The Quadrant API catalog on APIs.io includes 1 Spectral governance ruleset.


  Quadrant API''s developer surface includes authentication and 7 more developer resources.'
plans:
- name: Quadrant API Plans Pricing
  plan_count: 3
  slug: quadrant-api-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Quadrant API Rate Limits
  slug: quadrant-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Quadrant API API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: quadrant-api-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.3
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 25.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/quadrant-api/quadrant-api-2026-06-20T192357.png
security:
- kind: authentication
  name: Quadrant API Authentication
  slug: quadrant-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Quadrant API Domain Security
  slug: quadrant-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quadrant-api
tags:
- Alerts
- Security
- Threat Intelligence
---
