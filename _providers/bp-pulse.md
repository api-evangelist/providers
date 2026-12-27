---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bp-pulse/hosts/bp-pulse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bp-pulse-hosts.yml
- group: other
  href: https://artifacts.apis.io/bp-pulse/vendors/bp-pulse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bp-pulse-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bppulse.com/en-us/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://www.bppulse.com/en-au/help-and-support/charging-on-the-go/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bppulse.com/en-us/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bppulse.com/en-us/public-ev-charging/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.bppulse.com/en-us/going-electric/news
- group: auth
  href: https://artifacts.apis.io/bp-pulse/security/bp-pulse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bp-pulse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bppulse.com/
- group: commercial
  href: https://artifacts.apis.io/bp-pulse/terms/bp-pulse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bp-pulse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bp-pulse/privacy/bp-pulse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bp-pulse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bp-pulse/eligibility/bp-pulse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bp-pulse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bp-pulse/ai-preferences/bp-pulse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bp-pulse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bp-pulse/data-license/bp-pulse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bp-pulse-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.bppulse.com/mcp
  - status: 200
    url: https://www.bppulse.com/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: bp pulse provides public EV charging stations and fleet management solutions across multiple countries. It offers businesses and consumers fast, reliable charging infrastructure, mobile app integration, and tools to monitor and optimize electric vehicle usage. The company leverages over a century of energy expertise to deliver scalable charging networks, supporting sustainability and the transition to electric mobility.
image: http://localhost:3000/en-us/bp-pulse-eom.png
layout: provider
modified: '2026-10-13'
name: bp pulse
nav: Providers
network: true
overview: 'bp pulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Fleet Management, Sustainability, and Energy.


  bp pulse''s developer surface includes support, pricing, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 14.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: bp pulse Domain Security
  slug: bp-pulse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bp-pulse
tags:
- Company
- EV Charging
- Fleet Management
- Sustainability
- Energy
website: https://www.bppulse.com/
---
