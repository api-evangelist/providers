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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Compasscoffee e‑commerce platform
  name: Compasscoffee API
  slug: compasscoffee-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/compasscoffee/llms/compasscoffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compasscoffee-llms.txt
- group: agent
  href: https://artifacts.apis.io/compasscoffee/well-known/compasscoffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compasscoffee-well-known.yml
- group: other
  href: https://artifacts.apis.io/compasscoffee/hosts/compasscoffee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compasscoffee-hosts.yml
- group: other
  href: https://artifacts.apis.io/compasscoffee/vendors/compasscoffee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compasscoffee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compasscoffee.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compasscoffee.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/compasscoffee/security/compasscoffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compasscoffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compasscoffee.com
- group: commercial
  href: https://artifacts.apis.io/compasscoffee/terms/compasscoffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compasscoffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compasscoffee/privacy/compasscoffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compasscoffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compasscoffee/eligibility/compasscoffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compasscoffee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compasscoffee/ai-preferences/compasscoffee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compasscoffee-ai-preferences.yml
created: '2026-10-09'
description: Compasscoffee is a Washington, D.C.-based specialty coffee roaster and retailer offering a range of freshly roasted beans, single‑serve pods, and ready‑to‑drink coffee. Their online store provides subscription options, bulk purchases, and a loyalty program, while their physical cafés serve espresso drinks and pastries. The company emphasizes sustainable sourcing, direct trade relationships with farmers, and community engagement through coffee education and events.
image: http://www.compasscoffee.com/cdn/shop/files/2022_Compass_Coffee_Circle_Logo_12fd250c-18cc-4371-b0b5-bdce827e569d.png?v=1661638717
layout: provider
modified: '2026-10-09'
name: Compasscoffee
nav: Providers
network: true
overview: Compasscoffee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Coffee, Specialty, Retail, Subscription, and WashingtonDC.
random_paper: 14
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 13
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compasscoffee/compasscoffee-2026-11-03T125006.png
security:
- kind: domain-security
  name: Compasscoffee Domain Security
  slug: compasscoffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: compasscoffee
tags:
- Coffee
- Specialty
- Retail
- Subscription
- WashingtonDC
website: https://www.compasscoffee.com
---
