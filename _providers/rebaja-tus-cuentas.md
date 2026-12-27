---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://rebajatuscuentas.com'', ''status'': 301, ''note'': ''declared website redirects to https://rtc.pe/ — a different registrable domain (rebajatuscuentas.com -> rtc.pe), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://rebajatuscuentas.com
- group: company
  title: ''
  type: Website
  url: https://rtc.pe
- group: company
  title: ''
  type: Blog
  url: https://rtc.pe/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://rtc.pe/ayuda/
- group: auth
  href: https://artifacts.apis.io/rebaja-tus-cuentas/security/rebaja-tus-cuentas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebaja-tus-cuentas-domain-security.yml
created: '2026-07-17'
description: Rebaja Tus Cuentas is a Latin American consumer fintech, backed by 500 Global, that helps individuals lower their debt and monthly loan payments. Through its website (rebajatuscuentas.com, redirecting to rtc.pe in Peru) it lets people compare refinancing and debt-consolidation offers from banks and lenders to reduce the cost of their existing loans, credit cards, and other obligations. It operates as a business-to-consumer marketing and lead-generation platform built on WordPress and fronted by Cloudflare, with a public blog and help center but no publicly documented developer program, API, or integration surface at the time of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rebaja-tus-cuentas.png
layout: provider
modified: '2026-07-21'
name: Rebaja Tus Cuentas
nav: Providers
network: true
overview: 'Rebaja Tus Cuentas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Consumer Finance, Lending, and Debt Refinancing.


  Rebaja Tus Cuentas'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rebaja-tus-cuentas/rebaja-tus-cuentas-2026-09-02T153025.png
security:
- kind: domain-security
  name: Rebaja Tus Cuentas Domain Security
  slug: rebaja-tus-cuentas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rebaja-tus-cuentas
tags:
- Company
- Fintech
- Consumer Finance
- Lending
- Debt Refinancing
- Personal Finance
- Latin America
- Peru
website: https://rebajatuscuentas.com
---
