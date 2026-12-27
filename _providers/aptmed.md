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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/aptmed/security/aptmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aptmed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aptmed.com
- group: company
  title: ''
  type: About
  url: https://aptmed.com/who-we-are
- group: company
  title: ''
  type: Blog
  url: https://aptmed.com/news
- group: operate
  title: ''
  type: Contact
  url: https://aptmed.com/contact
- group: company
  title: ''
  type: Careers
  url: https://aptmed.com/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://aptmed.com/investors
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aptmed.com/privacy
- group: other
  href: https://artifacts.apis.io/aptmed/privacy/aptmed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aptmed-privacy-policy.yml
created: '2026-07-17'
description: APT Medical (Suzhou APT Medical Inc., Shanghai Stock Exchange STAR Market 688617.SH) is a Chinese interventional medical-device manufacturer specializing in electrophysiology and cardiovascular intervention. Its product portfolio spans electrophysiology navigation systems, navigated, mapping and ablation catheters, transseptal needles and steerable sheaths, interventional cardiology access, diagnostic and therapeutic products (guiding catheters, PTCA balloon catheters, guidewires), peripheral intervention devices, and OEM/ODM catheter and nitinol components. The company sells globally and publishes clinical cases, expert education, and investor relations material. It is a hardware medical-device manufacturer and does not currently expose a public developer API, developer portal, or machine-readable API artifacts. This profile was surfaced as a portfolio company of Qiming Venture Partners and enriched from public company properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aptmed.png
layout: provider
modified: '2026-07-18'
name: APT Medical
nav: Providers
network: true
overview: 'APT Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Technology, and Electrophysiology.


  APT Medical''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 7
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
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aptmed/aptmed-2026-07-25T200931.png
security:
- kind: domain-security
  name: APT Medical Domain Security
  slug: aptmed-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aptmed
tags:
- Company
- Medical Devices
- Healthcare
- Medical Technology
- Electrophysiology
- Interventional Cardiology
- Medical Device Manufacturer
- Cardiovascular
website: https://aptmed.com
---
