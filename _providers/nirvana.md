---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
    operation_distinctiveness: na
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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nirvana Health Agentic Access
  operation_count: 4
  slug: nirvana-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://coverage-api.meetnirvana.com/v1
  baseurl_source: declared
  description: Real-time per-session patient cost estimates.
  name: Nirvana Health Cost Estimation API
  slug: nirvana-cost-estimation-api
- baseURL: https://coverage-api.meetnirvana.com/v1
  baseurl_source: declared
  description: Multi-payer coverage discovery.
  name: Nirvana Health Coverage Scan API
  slug: nirvana-coverage-scan-api
- baseURL: https://coverage-api.meetnirvana.com/v1
  baseurl_source: declared
  description: Active-coverage discovery and eligibility verification.
  name: Nirvana Health Eligibility API
  slug: nirvana-eligibility-api
- baseURL: https://coverage-api.meetnirvana.com/v1
  baseurl_source: declared
  description: Medicaid coverage and eligibility.
  name: Nirvana Health Medicaid API
  slug: nirvana-medicaid-api
artifact_total: 16
collections:
- collection_type: open
  name: Nirvana Coverage Cost Estimation API
  slug: open-nirvana-cost-estimation-api
- collection_type: open
  name: Nirvana Coverage Cost Estimation Coverage Scan API
  slug: open-nirvana-coverage-scan-api
- collection_type: open
  name: Nirvana Coverage Cost Estimation Eligibility API
  slug: open-nirvana-eligibility-api
- collection_type: open
  name: Nirvana Coverage Cost Estimation Medicaid API
  slug: open-nirvana-medicaid-api
- collection_type: open
  name: Nirvana Coverage API
  slug: open-nirvana
common:
- group: other
  href: https://artifacts.apis.io/nirvana/capabilities/nirvana-capability-edges.yml
  title: Nirvana Health Business Capability Map
  type: CapabilityMap
  url: capabilities/nirvana-capability-edges.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nirvana-hlth
- group: company
  title: ''
  type: Website
  url: https://www.meetnirvana.com
- group: docs
  title: ''
  type: Documentation
  url: https://nirvana-docs.readme.io/docs/nirvana-overview-v2
- group: commercial
  href: https://artifacts.apis.io/nirvana/plans/nirvana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nirvana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nirvana/rate-limits/nirvana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nirvana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nirvana/finops/nirvana-finops.yml
  title: ''
  type: FinOps
  url: finops/nirvana-finops.yml
- group: agent
  href: https://artifacts.apis.io/nirvana/agentic-access/nirvana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nirvana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nirvana/security/nirvana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nirvana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nirvana/authentication/nirvana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nirvana-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.meetnirvana.com/blog
created: '2026-06-21'
description: Nirvana is a real-time insurance eligibility, benefits, and patient cost-estimation platform purpose-built for behavioral and mental health. Its Coverage API normalizes complex payer data into structured JSON, returning eligibility, plan-level benefits, patient cost-share, session limits, and prior authorization details, and can recover active coverage from only basic patient demographics.
finops:
- has_sources: true
  method: generated
  name: Nirvana Health Finops
  primary_unit: ''
  service_category: Healthcare and Insurance
  slug: nirvana-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nirvana.png
layout: provider
modified: '2026-06-21'
name: Nirvana Health
nav: Providers
network: true
overview: 'Nirvana Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cost Estimation API, Coverage Scan API, Eligibility API, and 1 more. Tagged areas include Healthcare, Insurance, Eligibility, Benefits, and Cost Estimation.


  The Nirvana Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Nirvana Health''s developer surface includes documentation, authentication, engineering blog, and 8 more developer resources.'
plans:
- name: Nirvana Health Plans Pricing
  plan_count: 1
  slug: nirvana-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Nirvana Health Rate Limits
  slug: nirvana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Nirvana Health API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: nirvana-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nirvana/nirvana-2026-08-07T185339.png
security:
- kind: authentication
  name: Nirvana Health Authentication
  slug: nirvana-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nirvana Health Domain Security
  slug: nirvana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nirvana
tags:
- Healthcare
- Insurance
- Eligibility
- Benefits
- Cost Estimation
- Behavioral Health
website: https://www.meetnirvana.com
---
