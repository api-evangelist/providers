---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ClearVIN Agentic Access
  operation_count: 2
  slug: clearvin-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.clearvin.com/rest/vendor
  baseurl_source: declared
  description: The Authentication API from ClearVIN — 1 operation(s) for authentication.
  name: ClearVIN Authentication API
  slug: clearvin-authentication-api
- baseURL: https://www.clearvin.com/rest/vendor
  baseurl_source: declared
  description: The Report API from ClearVIN — 1 operation(s) for report.
  name: ClearVIN Report API
  slug: clearvin-report-api
artifact_total: 12
collections:
- collection_type: open
  name: ClearVIN Vendor Authentication API
  slug: open-clearvin-authentication-api
- collection_type: open
  name: ClearVIN Vendor Authentication Report API
  slug: open-clearvin-report-api
- collection_type: open
  name: ClearVIN Vendor API
  slug: open-clearvin
common:
- group: agent
  href: https://artifacts.apis.io/clearvin/agentic-access/clearvin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearvin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clearvin/security/clearvin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearvin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clearvin/authentication/clearvin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearvin-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearvin
- group: company
  title: ''
  type: Website
  url: https://www.clearvin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clearvin.com/en/api-subscribers/
- group: commercial
  href: https://artifacts.apis.io/clearvin/plans/clearvin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearvin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clearvin/rate-limits/clearvin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clearvin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clearvin/finops/clearvin-finops.yml
  title: ''
  type: FinOps
  url: finops/clearvin-finops.yml
created: '2026-06-21'
description: ClearVIN is a vehicle-history and VIN data provider and an approved NMVTIS data provider. Its REST API decodes North American (U.S. and Canada) VINs into 100+ specification data points and returns full vehicle history reports - title, junk / salvage / total-loss records, odometer events, and market valuation - sourced directly from government and industry data, covering model years 1981 to present.
finops:
- has_sources: true
  method: generated
  name: ClearVIN Finops
  primary_unit: ''
  service_category: Data and Analytics
  slug: clearvin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clearvin.png
layout: provider
modified: '2026-06-21'
name: ClearVIN
nav: Providers
network: true
overview: 'ClearVIN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authentication API and Report API. Tagged areas include VIN, Vehicle History, Automotive, NMVTIS, and Vehicle Data.


  The ClearVIN catalog on APIs.io includes 1 Spectral governance ruleset.


  ClearVIN''s developer surface includes authentication, documentation, and 7 more developer resources.'
plans:
- name: ClearVIN Plans Pricing
  plan_count: 5
  slug: clearvin-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: ClearVIN Rate Limits
  slug: clearvin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ClearVIN API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: clearvin-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.3
    developer_ergonomics: 22.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 26.6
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
    score: 7.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clearvin/clearvin-2026-07-25T205553.png
security:
- kind: authentication
  name: ClearVIN Authentication
  slug: clearvin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ClearVIN Domain Security
  slug: clearvin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clearvin
tags:
- VIN
- Vehicle History
- Automotive
- NMVTIS
- Vehicle Data
website: https://www.clearvin.com/
---
