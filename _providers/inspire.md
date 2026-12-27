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
- group: auth
  href: https://artifacts.apis.io/inspire/security/inspire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inspirecleanenergy.com
- group: company
  title: ''
  type: About
  url: https://www.inspirecleanenergy.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.inspirecleanenergy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inspirecleanenergy.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://helloinspire.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inspirecleanenergy.com/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inspirecleanenergy.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/inspire/terms/inspire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inspire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inspire/privacy/inspire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inspire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inspire/eligibility/inspire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inspire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inspire/ai-preferences/inspire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inspire-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inspire/data-license/inspire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inspire-data-license.yml
created: '2026-07-17'
description: Inspire (Inspire Clean Energy) is a consumer clean-energy company on a mission to transform the way people access clean energy and accelerate a net-zero carbon future. It gives residential customers access to renewable energy for their home electricity supply through flat-rate subscription plans designed to deliver predictability and reduce exposure to electricity rate volatility. Surfaced as a portfolio company of Obvious Ventures and added to the API Evangelist network; enrichment found no public API, developer portal, documentation, or OpenAPI surface — this is a non-API consumer brand.
image: https://www.inspirecleanenergy.com/_next/static/media/inspire-logo-primary.b2e4c3d1.svg
layout: provider
modified: '2026-07-19'
name: Inspire
nav: Providers
network: true
overview: 'Inspire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Renewable Energy, Electricity, and Utilities.


  Inspire''s developer surface includes engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance: null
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
screenshot: https://apis.io/screenshots/inspire/inspire-2026-07-25T222553.png
security:
- kind: domain-security
  name: Inspire Domain Security
  slug: inspire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inspire
tags:
- Company
- Clean Energy
- Renewable Energy
- Electricity
- Utilities
- Sustainability
- Climate
- Consumer
website: https://www.inspirecleanenergy.com
---
