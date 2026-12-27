---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://datafr.ee'', ''status'': 301, ''note'': ''declared website redirects to https://datafree.tech/ — a different registrable domain (datafr.ee -> datafree.tech), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://datafr.ee
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.datafree.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datafree.tech/
- group: start
  title: ''
  type: Login
  url: https://portal.datafree.tech/login
- group: operate
  title: ''
  type: Support
  url: https://datafree.tech/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datafree.tech/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datafree.tech/wp-content/uploads/2025/09/UPDATED-Datafree-Terms-and-Conditions-updated-11-September-2025-FINAL.docx.pdf
- group: auth
  href: https://artifacts.apis.io/binu/security/binu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binu-domain-security.yml
created: '2026-07-17'
description: 'Datafree Technologies (originally biNu, founded 2008 and headquartered in Sydney, Australia) operates a #datafree reverse-billing connectivity platform that lets enterprises sponsor the mobile data cost of their websites, apps and portals so end users can reach those digital services without spending their own airtime or data - much like a toll-free number, but for the mobile internet. Widely deployed across South African mobile networks, the platform works on any device with no new SIM, top-up or contract, and layers on security controls, allowlist management, time windows, usage caps and audit logging. Products include the Datafree Platform and Datafree Connect. Backed by 500 Global.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/binu.png
layout: provider
modified: '2026-07-18'
name: Binu
nav: Providers
network: true
overview: 'Binu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Connectivity, Mobile Data, Reverse Billing, and Zero Rating.


  Binu''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 20.4
      score: 6.0
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.42
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - anz
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/binu/binu-2026-07-25T203046.png
security:
- kind: domain-security
  name: Binu Domain Security
  slug: binu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: binu
tags:
- Company
- Connectivity
- Mobile Data
- Reverse Billing
- Zero Rating
- Telecommunications
- Africa
- Data Sponsorship
- Digital Inclusion
website: https://datafr.ee
---
