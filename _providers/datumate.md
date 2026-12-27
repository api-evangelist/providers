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
    agentic_commerce: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/datumate/security/datumate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datumate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datumate.com/
- group: start
  title: ''
  type: Login
  url: https://bim.datumate.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.datumate.com/demo/
- group: company
  title: ''
  type: Blog
  url: https://www.datumate.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.datumate.com/company/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datumate.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datumate.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.datumate.com/company/about-us/
- group: commercial
  href: https://artifacts.apis.io/datumate/terms/datumate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datumate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datumate/privacy/datumate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datumate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datumate/eligibility/datumate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datumate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/datumate/data-license/datumate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datumate-data-license.yml
created: '2026-07-17'
description: Datumate is a construction technology company whose cloud-native SaaS platform, DatuBIM, turns drone imagery, laser-scanning, and site data into real-time progress tracking, deviation detection, automated reporting, and actionable analytics for heavy civil infrastructure projects. It serves asset owners, general contractors, and engineering and consulting firms across roads, highways, rail, bridges, and earthworks, giving multi-site visibility from design validation through construction to final inspection. The company reports 125+ active customers, thousands of managed sites, and tens of thousands of processed drone flights. Datumate has Israeli engineering roots (Technion) with leadership based in Miami, Florida, and is backed by Battery Ventures.
image: https://www.datumate.com/wp-content/uploads/2023/07/logo.svg
layout: provider
modified: '2026-07-18'
name: Datumate
nav: Providers
network: true
overview: 'Datumate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction Technology, Construction, Infrastructure, and Civil Engineering.


  Datumate''s developer surface includes signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 13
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
    artifact_dirs: 10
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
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
screenshot: https://apis.io/screenshots/datumate/datumate-2026-07-25T211426.png
security:
- kind: domain-security
  name: Datumate Domain Security
  slug: datumate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datumate
tags:
- Company
- Construction Technology
- Construction
- Infrastructure
- Civil Engineering
- Drones
- Reality Capture
- BIM
- Geospatial
- Analytics
- Software-as-a-Service
- Surveying
website: https://www.datumate.com/
---
