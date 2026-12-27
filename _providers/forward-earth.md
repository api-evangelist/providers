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
  href: https://artifacts.apis.io/forward-earth/security/forward-earth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forward-earth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forward-earth.com
- group: company
  title: ''
  type: Blog
  url: https://forward-earth.com/resources
- group: operate
  title: ''
  type: Support
  url: https://forward-earth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forward-earth.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forward-earth.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/forward-earth/terms/forward-earth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forward-earth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forward-earth/privacy/forward-earth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forward-earth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forward-earth/eligibility/forward-earth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forward-earth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/forward-earth/data-license/forward-earth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forward-earth-data-license.yml
created: '2026-07-17'
description: Forward Earth is a Berlin-based climate technology company building AI-automated carbon management software that helps businesses measure, track, and reduce their carbon footprint in line with environmental regulation. Its platform covers Corporate Carbon Footprint (CCF) accounting certified to the GHG Protocol, Product Carbon Footprint (PCF) calculation, and Carbon Border Adjustment Mechanism (CBAM) compliance reporting, with an emphasis on automating data collection and emissions calculation to save time and cost. Forward Earth also offers a white-label / partner offering that embeds its carbon management capabilities into GRC, ESG, supply-chain, and consultancy software, exposing environmental and partner-specific APIs plus single sign-on through a sandbox that partners access on request. The company is backed by Speedinvest and is moving toward agent-native product carbon footprinting.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forward-earth.png
layout: provider
modified: '2026-07-19'
name: Forward Earth
nav: Providers
network: true
overview: 'Forward Earth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Management, Sustainability, ESG, and Carbon Accounting.


  Forward Earth''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forward-earth/forward-earth-2026-07-25T215025.png
security:
- kind: domain-security
  name: Forward Earth Domain Security
  slug: forward-earth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forward-earth
tags:
- Company
- Carbon Management
- Sustainability
- ESG
- Carbon Accounting
- Climate Tech
- CBAM
- CSRD
- GHG Protocol
- Emissions
website: https://forward-earth.com
---
