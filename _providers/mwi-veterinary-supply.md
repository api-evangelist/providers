---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.mwivet.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.mwiah.com/ — a different registrable domain (mwivet.com -> mwiah.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/mwi-veterinary-supply/security/mwi-veterinary-supply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mwi-veterinary-supply-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mwianimalhealth
- group: company
  title: ''
  type: Website
  url: https://www.mwivet.com
- group: company
  title: ''
  type: About
  url: https://www.mwivet.com/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.mwivet.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mwivet.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mwivet.com/terms-and-conditions
created: '2024-03-30'
description: MWI Veterinary Supply, a subsidiary of AmerisourceBergen, is a leading distributor of animal health products to veterinarians across the United States and the United Kingdom, providing pharmaceuticals, vaccines, supplies, diagnostics, and practice management software to veterinary practices.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mwi-veterinary-supply.png
layout: provider
modified: '2026-04-28'
name: MWI Veterinary Supply
nav: Providers
network: true
overview: MWI Veterinary Supply is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Animal Health, Distribution, Pharmaceuticals, Veterinary, and Veterinary Supply.
press:
- date: ''
  title: Summary Annual Report 2025
  url: https://s203.q4cdn.com/785768684/files/doc_financials/2025/ar/tm2533035d4_ars.pdf
- date: ''
  title: Animal Health
  url: https://octanecdn.com/cfawcom/cfawcom_926533952.pdf
- date: ''
  title: Additional Tick Coverage for Merck's BRAVECTO QUANTUM
  url: https://brakkeconsulting.com/this-week-in-animal-health-additional-tick-coverage-for-mercks-bravecto-quantum/
- date: ''
  title: JAVMA News in - AVMA Journals
  url: https://avmajournals.avma.org/view/journals/javma/242/7/javma.242.7.868.xml
- date: ''
  title: MWI - Furscription Asset Purchase Agreement.
  url: https://www.sec.gov/Archives/edgar/data/1842356/000184235625000088/furscription-assetpurchase.htm
random_paper: 5
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mwi-veterinary-supply/mwi-veterinary-supply-2026-06-20T185912.png
security:
- kind: domain-security
  name: MWI Veterinary Supply Domain Security
  slug: mwi-veterinary-supply-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mwi-veterinary-supply
tags:
- Animal Health
- Distribution
- Pharmaceuticals
- Veterinary
- Veterinary Supply
website: https://www.mwivet.com
---
