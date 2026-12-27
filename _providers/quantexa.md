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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Quantexa Decision Intelligence Platform combines data ingestion, entity resolution, graph analytics, and Quantexa AI (Q Assist and Agent Gateway) to surface connected, contextual decisions. Progra
  name: Quantexa Decision Intelligence Platform
  slug: platform
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/quantexa/plans/quantexa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantexa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quantexa/rate-limits/quantexa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quantexa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quantexa/finops/quantexa-finops.yml
  title: ''
  type: FinOps
  url: finops/quantexa-finops.yml
- group: auth
  href: https://artifacts.apis.io/quantexa/security/quantexa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quantexa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quantexa/security/quantexa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quantexa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quantexa/security/quantexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantexa-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quantexa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantexa
- group: company
  title: ''
  type: Website
  url: https://www.quantexa.com/
- group: other
  title: ''
  type: Platform
  url: https://www.quantexa.com/platform/
- group: operate
  title: ''
  type: Community
  url: https://community.quantexa.com/
- group: learn
  title: ''
  type: Academy
  url: https://www.quantexa.com/academy/
- group: company
  title: ''
  type: Blog
  url: https://www.quantexa.com/resources/blog/
created: '2025-02-09'
description: Quantexa provides decision intelligence solutions using entity resolution and network analytics to help organizations connect disparate data and make better decisions across financial crime, risk, customer intelligence, and public sector use cases.
finops:
- has_sources: false
  method: generated
  name: Quantexa Finops
  primary_unit: request
  service_category: API
  slug: quantexa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quantexa.png
layout: provider
modified: '2026-04-28'
name: Quantexa
nav: Providers
network: true
overview: 'Quantexa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Analytics, Decision Intelligence, Entity Resolution, Graph Analytics, and Financial Crime.


  Quantexa''s developer surface includes academy / training, engineering blog, and 11 more developer resources.'
plans:
- name: Quantexa Plans Pricing
  plan_count: 3
  slug: quantexa-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Quantexa Rate Limits
  slug: quantexa-rate-limits
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quantexa/quantexa-2026-06-20T192412.png
security:
- kind: domain-security
  name: Quantexa Domain Security
  slug: quantexa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quantexa Vulnerability Disclosure
  slug: quantexa-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Quantexa Trust Center
  slug: quantexa-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, GDPR
slug: quantexa
tags:
- Data Analytics
- Decision Intelligence
- Entity Resolution
- Graph Analytics
- Financial Crime
- Risk Management
- Customer Intelligence
- Artificial Intelligence
website: https://www.quantexa.com/
---
