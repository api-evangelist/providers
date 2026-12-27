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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/oishikenko/well-known/oishikenko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oishikenko-well-known.yml
- group: other
  href: https://artifacts.apis.io/oishikenko/hosts/oishikenko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oishikenko-hosts.yml
- group: other
  href: https://artifacts.apis.io/oishikenko/vendors/oishikenko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oishikenko-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.oishi-kenko.com/hc/ja
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oishi-kenko.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://corp.oishi-kenko.com/news/
- group: auth
  href: https://artifacts.apis.io/oishikenko/security/oishikenko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oishikenko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corp.oishi-kenko.com/en/
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or machine-readable contract was found on the company's website.
  evidence:
  - status: 200
    url: https://corp.oishi-kenko.com/en/
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: Oishi Kenko provides a personalized meal‑planning and nutrition‑management app for consumers, supporting health maintenance, weight management, and medical nutrition for chronic conditions, older adults, and pregnant women. It also offers Kakaris, a cloud‑based system for medical institutions and health insurers to manage dietary counseling, reimbursement claims, and health‑guidance services. The company partners with pharmaceutical, medical‑device, food‑beverage, retail, and health‑insurance firms to deliver evidence‑based dietary solutions.
image: https://corp.oishi-kenko.com/wp-content/themes/oishi-kenko/images/og-default.jpg
layout: provider
modified: '2026-12-17'
name: Oishi Kenko
nav: Providers
network: true
overview: 'Oishi Kenko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Nutrition, Food as Medicine, Data Analytics, and Japan.


  Oishi Kenko''s developer surface includes support and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 7.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.22
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oishi Kenko Domain Security
  slug: oishikenko-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oishikenko
tags:
- Health
- Nutrition
- Food as Medicine
- Data Analytics
- Japan
website: https://corp.oishi-kenko.com/en/
---
