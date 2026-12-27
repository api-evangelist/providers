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
artifact_total: 2
common:
- group: other
  title: NRG Energy
  type: ParentCompany
  url: https://apis.io/providers/nrg-energy/
- group: company
  title: ''
  type: Website
  url: https://cpowerenergy.com/
- group: company
  title: ''
  type: About
  url: https://cpowerenergy.com/who-we-are/
- group: company
  title: ''
  type: Blog
  url: https://cpowerenergy.com/the-current/
- group: operate
  title: ''
  type: Support
  url: https://cpowerenergy.com/contact/
- group: start
  title: ''
  type: Login
  url: https://portal.cpowercorp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cpowerenergy.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cpowerenergy.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://cpowerenergy.com/cpower-high-level-security/
- group: auth
  title: ''
  type: Compliance
  url: https://cpowerenergy.com/cpower-high-level-security/
- group: auth
  href: https://artifacts.apis.io/cpower-inc/security/cpower-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpower-inc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cpower-inc/terms/cpower-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cpower-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cpower-inc/privacy/cpower-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cpower-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cpower-inc/compliance/cpower-inc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cpower-inc-compliance.yml
- group: other
  href: https://artifacts.apis.io/cpower-inc/eligibility/cpower-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cpower-inc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cpower-inc/data-license/cpower-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cpower-inc-data-license.yml
created: '2026-07-17'
description: CPower Energy is a commercial and industrial (C&I) virtual power plant (VPP) operator that helps organizations monetize the flexibility of their energy assets through demand response and distributed energy resource (DER) programs. Its CPower CONNECT platform lets customers view, manage, and unlock revenue from energy assets while supporting grid reliability and sustainability goals. CPower serves data centers, crypto mining, healthcare, education, retail, commercial real estate, industrial operations, and the public sector, and has operated distributed energy programs across the U.S. since 2015. CPower was acquired by NRG Energy and operates a combined C&I VPP platform. This profile was surfaced as a portfolio-adjacent deep-tech lead and enriched by the API Evangelist pipeline; CPower publishes a customer portal and a security and compliance posture but no public developer API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cpower-inc.png
layout: provider
modified: '2026-07-18'
name: CPower
nav: Providers
network: true
overview: 'CPower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Energy, Demand Response, and Virtual Power Plant.


  CPower''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 13.2
      score: 11.1
      weight: 0.15
    base: 17.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cpower-inc/cpower-inc-2026-07-25T210624.png
security:
- kind: domain-security
  name: CPower Domain Security
  slug: cpower-inc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: CPower Trust Center
  slug: cpower-inc-trust-center
  summary_line: ISO 27001:2013, SOC 2
slug: cpower-inc
tags:
- Company
- Deep Tech
- Energy
- Demand Response
- Virtual Power Plant
- Distributed Energy Resources
- Grid Flexibility
- Sustainability
- Clean Energy
website: https://cpowerenergy.com/
---
