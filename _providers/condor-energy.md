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
- group: auth
  href: https://artifacts.apis.io/condor-energy/security/condor-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/condor-energy-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.condor.energy/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/condor-energy/well-known/condor-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/condor-energy-security.txt
- group: agent
  href: https://artifacts.apis.io/condor-energy/well-known/condor-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/condor-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/condor-energy/security/condor-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/condor-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.condor.energy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.condor.energy/privacy
- group: start
  title: ''
  type: Login
  url: https://app.condor.energy/dashboard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/condorenergy
- group: commercial
  title: ''
  type: Legal
  url: https://www.condor.energy/legal
- group: other
  href: https://artifacts.apis.io/condor-energy/privacy/condor-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/condor-energy-privacy-policy.yml
created: '2026-07-17'
description: Condor Energy is an AI-powered energy management operating system for enterprise energy procurement, built for industrial companies, retailers, and data center operators who buy electricity at scale. The platform aggregates consumption data, PPAs, solar, batteries, and live market data into real-time dashboards; models load against market dynamics to execute hedging strategies and produce board-ready price-risk reporting; and analyzes granular load data to find flexibility opportunities and evaluate ROI on solar, battery, EV-charging, and hybrid investments. Founded in 2026 by former electricity traders and energy physicists, the Paris-based company is a Y Combinator Winter 2026 company. No public API, developer portal, or SDK is published as of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/condor-energy.png
layout: provider
modified: '2026-07-18'
name: Condor Energy
nav: Providers
network: true
overview: 'Condor Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Procurement, Energy Management, and Sustainability.


  Condor Energy''s developer surface includes legal docs and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 13.2
      score: 15.3
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/condor-energy/condor-energy-2026-07-25T210233.png
security:
- kind: domain-security
  name: Condor Energy Domain Security
  slug: condor-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Condor Energy Vulnerability Disclosure
  slug: condor-energy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: condor-energy
tags:
- Company
- Energy
- Energy Procurement
- Energy Management
- Sustainability
- Data Center
- Price Risk Management
- Artificial Intelligence
- Analytics
website: https://www.condor.energy
---
