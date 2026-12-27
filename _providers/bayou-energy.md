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
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Bayou Energy Agentic Access
  operation_count: 12
  slug: bayou-energy-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://bayou.energy/api/v2
  baseurl_source: declared
  description: The Bills API from Bayou Energy — 4 operation(s) for bills.
  name: Bayou Energy Bills API
  slug: bayou-energy-bills-api
- baseURL: https://bayou.energy/api/v2
  baseurl_source: declared
  description: The Customers API from Bayou Energy — 2 operation(s) for customers.
  name: Bayou Energy Customers API
  slug: bayou-energy-customers-api
- baseURL: https://bayou.energy/api/v2
  baseurl_source: declared
  description: The Intervals API from Bayou Energy — 1 operation(s) for intervals.
  name: Bayou Energy Intervals API
  slug: bayou-energy-intervals-api
- baseURL: https://bayou.energy/api/v2
  baseurl_source: declared
  description: The Utilities API from Bayou Energy — 2 operation(s) for utilities.
  name: Bayou Energy Utilities API
  slug: bayou-energy-utilities-api
artifact_total: 16
collections:
- collection_type: open
  name: Bayou Energy Bills API
  slug: open-bayou-energy-bills-api
- collection_type: open
  name: Bayou Energy Bills Customers API
  slug: open-bayou-energy-customers-api
- collection_type: open
  name: Bayou Energy Bills Intervals API
  slug: open-bayou-energy-intervals-api
- collection_type: open
  name: Bayou Energy Bills Utilities API
  slug: open-bayou-energy-utilities-api
- collection_type: open
  name: Bayou Energy API
  slug: open-bayou-energy
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.bayou.energy/feed/
- group: agent
  href: https://artifacts.apis.io/bayou-energy/agentic-access/bayou-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bayou-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bayou-energy/security/bayou-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayou-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bayou-energy/authentication/bayou-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bayou-energy-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bayouenergy
- group: company
  title: ''
  type: Website
  url: https://www.bayou.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bayou.energy/
- group: commercial
  href: https://artifacts.apis.io/bayou-energy/plans/bayou-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bayou-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bayou-energy/rate-limits/bayou-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bayou-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bayou-energy/finops/bayou-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/bayou-energy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.bayou.energy/feed
created: '2026-06-21'
description: Bayou Energy provides a utility-bill and usage-data API that lets companies collect their customers' utility account, bill, and interval meter data from US utilities. Customers link their utility credentials through a hosted onboarding flow, and Bayou continuously fetches the full bill and interval history, exposing it through a REST API secured with HTTP Basic authentication.
finops:
- has_sources: true
  method: generated
  name: Bayou Energy Finops
  primary_unit: ''
  service_category: Analytics
  slug: bayou-energy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bayou-energy.png
layout: provider
modified: '2026-10-06'
name: Bayou Energy
nav: Providers
network: true
overview: 'Bayou Energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bills API, Customers API, Intervals API, and 1 more. Tagged areas include Utility Data, Energy, Utility Bills, Interval Data, and Metering.


  The Bayou Energy catalog on APIs.io includes 1 Spectral governance ruleset.


  Bayou Energy''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Bayou Energy Plans Pricing
  plan_count: 2
  slug: bayou-energy-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Bayou Energy Rate Limits
  slug: bayou-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Bayou Energy API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: bayou-energy-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 13.2
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.79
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
    contract_quality: 52.0
    developer_ergonomics: 26.7
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.8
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bayou-energy/bayou-energy-2026-07-25T202450.png
security:
- kind: authentication
  name: Bayou Energy Authentication
  slug: bayou-energy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bayou Energy Domain Security
  slug: bayou-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bayou-energy
tags:
- Utility Data
- Energy
- Utility Bills
- Interval Data
- Metering
- Utilities
website: https://www.bayou.energy/
---
