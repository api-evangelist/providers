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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/reservoirhome-com/hosts/reservoirhome-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reservoirhome-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reservoirhome.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.reservoirhome.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reservoirhome.com/privacy
- group: auth
  href: https://artifacts.apis.io/reservoirhome-com/security/reservoirhome-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reservoirhome-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reservoirhome.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reservoirhome.com/how-it-works
- group: docs
  title: ''
  type: APIReference
  url: https://www.reservoirhome.com/specs-and-faq
- group: start
  title: ''
  type: GettingStarted
  url: https://assessment.reservoirhome.com/
- group: company
  title: ''
  type: Blog
  url: https://www.reservoirhome.com/knowledge-reservoir
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reservoirhome.com/specs-and-faq
- group: commercial
  href: https://artifacts.apis.io/reservoirhome-com/terms/reservoirhome-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reservoirhome-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reservoirhome-com/privacy/reservoirhome-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reservoirhome-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reservoirhome-com/eligibility/reservoirhome-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reservoirhome-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reservoirhome-com/ai-preferences/reservoirhome-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reservoirhome-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reservoirhome-com/data-license/reservoirhome-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reservoirhome-com-data-license.yml
created: '2026-10-24'
description: Reservoir makes home electrification easy, affordable, and awesome, starting with hot water—the fastest way to make the biggest impact. It offers solutions to save power and savor showers, aiming to accelerate the transition to clean energy in households.
image: https://framerusercontent.com/images/HQ8VpOXBqfoj2MH3aSqxTNpEPIs.png
layout: provider
modified: '2026-10-24'
name: Reservoir
nav: Providers
network: true
overview: 'Reservoir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Homes, Electrification, Clean Energy, and Water.


  Reservoir''s developer surface includes support, documentation, API reference, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.12
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reservoirhome-com/reservoirhome-com-2026-11-03T142210.png
security:
- kind: domain-security
  name: Reservoir Domain Security
  slug: reservoirhome-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reservoirhome-com
tags:
- Company
- Homes
- Electrification
- Clean Energy
- Water
website: https://www.reservoirhome.com/
---
