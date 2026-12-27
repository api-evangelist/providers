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
  href: https://artifacts.apis.io/flease/security/flease-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flease-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flease.fr/
- group: start
  title: ''
  type: Login
  url: https://webapp.flease.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.flease.fr/blog
- group: operate
  title: ''
  type: Support
  url: https://www.flease.fr/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flease.fr/legal/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flease.fr/legal/conditions-generales-dutilisation
- group: commercial
  href: https://artifacts.apis.io/flease/terms/flease-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flease-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flease/privacy/flease-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flease-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flease/eligibility/flease-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flease-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flease/data-license/flease-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flease-data-license.yml
created: '2026-07-17'
description: Flease is a French vehicle-leasing marketplace offering flexible long-term (LLD, 24-50 month) and medium-term (LMD, 1-12 month) car and utility-vehicle rental to SMEs and small businesses. It sources quasi-new vehicles (under two years old, fewer than 30,000 km), delivers within a week for LMD and a month for LLD, and bundles a fleet-management web application (webapp.flease.fr) for tracking mileage, drivers, maintenance, contracts, and invoices. Flease positions on transparent pricing and a roughly 20% lower total cost of ownership versus traditional leasing, with a circular-economy angle of redeploying used vehicles. Backed by Partech. No public developer API or documentation is published; the customer-facing webapp is a Vue single-page app authenticated with AWS Cognito.
image: https://www.flease.fr/img/icons/favicon.ico
layout: provider
modified: '2026-07-19'
name: Flease
nav: Providers
network: true
overview: 'Flease is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Automotive, Vehicle Leasing, and Fleet Management.


  Flease''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 13.5
  provenance: null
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
screenshot: https://apis.io/screenshots/flease/flease-2026-07-25T214726.png
security:
- kind: domain-security
  name: Flease Domain Security
  slug: flease-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flease
tags:
- Company
- Marketplace
- Automotive
- Vehicle Leasing
- Fleet Management
- Mobility
- France
website: https://www.flease.fr/
---
