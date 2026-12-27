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
  href: https://artifacts.apis.io/chint/security/chint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chintglobal.com/global/en/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.chintglobal.com/global/en/about-us/news-center/blog.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chintglobal.com/global/en/about-us/privacy-policy.html
- group: other
  href: https://artifacts.apis.io/chint/privacy/chint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chint-privacy-policy.yml
created: '2026-07-17'
description: CHINT (Chint Group) is a global smart-energy and intelligent-electrical solutions provider founded in 1984 and headquartered in Wenzhou, China, with operations across more than 140 countries. Its portfolio spans low-voltage electrical equipment (IEC and UL), power transmission and distribution systems, switchgear, instruments and meters, EV charging, and clean-energy systems including solar PV and battery storage, serving power utilities, buildings, telecom and data centers, industrial, and OEM sectors. CHINT does not currently publish a public developer API, OpenAPI definition, or developer portal; this profile captures the company identity and its public web properties. Added to the API Evangelist network as a portfolio company of Hongshan (HongShan / former Sequoia China).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chint.png
layout: provider
modified: '2026-07-18'
name: CHINT
nav: Providers
network: true
overview: 'CHINT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Energy, Electrical Equipment, and Smart Energy.


  CHINT''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.61
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chint/chint-2026-07-25T205245.png
security:
- kind: domain-security
  name: CHINT Domain Security
  slug: chint-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chint
tags:
- Company
- Technology
- Energy
- Electrical Equipment
- Smart Energy
- Solar
- Clean Energy
- EV Charging
- Manufacturing
- Industrial
website: https://www.chintglobal.com/global/en/index.html
---
