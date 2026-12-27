---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Papaya's fleet intelligence platform.
  name: Papaya GraphQL API
  slug: graphql-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/papayadash-com/llms/papayadash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/papayadash-com-llms.txt
- group: other
  href: https://artifacts.apis.io/papayadash-com/hosts/papayadash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/papayadash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/papayadash-com/vendors/papayadash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/papayadash-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://papayadash.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://papayadash.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/papayadash-com/security/papayadash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papayadash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://papayadash.com
- group: commercial
  href: https://artifacts.apis.io/papayadash-com/terms/papayadash-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/papayadash-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/papayadash-com/privacy/papayadash-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/papayadash-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/papayadash-com/eligibility/papayadash-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/papayadash-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/papayadash-com/data-license/papayadash-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/papayadash-com-data-license.yml
created: '2026-10-28'
description: Papayadash provides AI‑powered fleet intelligence software that helps fleet operators streamline data collection, reduce total cost of ownership, maximize vehicle uptime, and accelerate the transition to sustainable, electric fleets. The platform offers real‑time analytics, predictive maintenance, and a unified data layer for fleet management across diverse vehicle types.
image: https://framerusercontent.com/images/vn4AlVs0TX2Hnag2cP2swOh2gg.png
layout: provider
modified: '2026-10-28'
name: Papaya
nav: Providers
network: true
overview: Papaya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fleet Management, Logistics, and Software-as-a-Service.
plans:
- name: Papaya Plans Pricing
  plan_count: 0
  slug: papayadash-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Papaya Rate Limits
  slug: papayadash-com-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/papayadash-com/papayadash-com-2026-11-03T140921.png
security:
- kind: authentication
  name: Papaya Authentication
  slug: papayadash-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Papaya Domain Security
  slug: papayadash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: papayadash-com
tags:
- Company
- Artificial Intelligence
- Fleet Management
- Logistics
- Software-as-a-Service
- Transportation
website: https://papayadash.com
---
