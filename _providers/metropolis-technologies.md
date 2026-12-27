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
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metropolis.io/pricing
- group: commercial
  href: https://artifacts.apis.io/metropolis-technologies/plans/metropolis-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metropolis-technologies-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.metropolis.io/blog?format=rss
- group: company
  title: ''
  type: Website
  url: https://www.metropolis.io
- group: operate
  title: ''
  type: Support
  url: https://www.metropolis.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.metropolis.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metropolis.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metropolis.io/privacy
- group: auth
  href: https://artifacts.apis.io/metropolis-technologies/security/metropolis-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metropolis-technologies-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.metropolis.io/
- group: auth
  href: https://artifacts.apis.io/metropolis-technologies/security/metropolis-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metropolis-technologies-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/metropolis-technologies/terms/metropolis-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metropolis-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metropolis-technologies/privacy/metropolis-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metropolis-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metropolis-technologies/eligibility/metropolis-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/metropolis-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/metropolis-technologies/ai-preferences/metropolis-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/metropolis-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/metropolis-technologies/data-license/metropolis-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metropolis-technologies-data-license.yml
created: '2026-07-17'
description: Metropolis Technologies is an AI-powered recognition platform that uses computer vision to make real-world physical spaces responsive, best known as the largest U.S. parking operator with checkout-free parking across 4,200+ North American locations. Founded in 2017, the company powers what it calls the "Recognition Economy" — vehicles are recognized on entry and exit so members pay automatically without tickets, gates, or lines. Metropolis scaled through the acquisitions of Premier Parking (2022) and SP Plus Corporation (2024), raised $1.6 billion in financing in 2025, and was named a TIME100 Most Influential Company of 2026. It is backed by Dragoneer. No public developer API, OpenAPI specification, or SDK surface has been identified; this profile captures the company's public identity and security/compliance posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metropolis-technologies.png
layout: provider
modified: '2026-10-06'
name: Metropolis Technologies
nav: Providers
network: true
overview: 'Metropolis Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Parking, and Payments.


  Metropolis Technologies'' developer surface includes pricing, support, engineering blog, and 13 more developer resources.'
plans:
- name: Metropolis Technologies Plans Pricing
  plan_count: 4
  slug: metropolis-technologies-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metropolis-technologies/metropolis-technologies-2026-08-07T172755.png
security:
- kind: domain-security
  name: Metropolis Technologies Domain Security
  slug: metropolis-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Metropolis Technologies Trust Center
  slug: metropolis-technologies-trust-center
  summary_line: SOC 2, PCI DSS
slug: metropolis-technologies
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Parking
- Payments
- Mobility
- Recognition
website: https://www.metropolis.io
---
