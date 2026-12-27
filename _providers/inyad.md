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
- group: company
  title: ''
  type: Website
  url: https://www.inyad.com/
- group: company
  title: ''
  type: Blog
  url: https://inyad.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://inyad.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.inyad.com/
- group: auth
  href: https://artifacts.apis.io/inyad/security/inyad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inyad-domain-security.yml
created: '2026-07-17'
description: Inyad is an all-in-one business management and payments platform for small and medium businesses across Morocco, the Middle East, and Africa. Its mobile-first apps let merchants sell, get paid, and run their operations from one place — including a smart point-of-sale (POS Mahaal), automatic invoicing, an online store builder, employee attendance and payroll (Staff), a digital credit book (Konnash), in-store card terminals and terminal-free digital collection (Collect), professional business accounts, and money-transfer services. The company reports 250,000+ professionals on the platform and is backed by investors including Partech, Al Mada Ventures, CDG Invest, and FJ Labs. Inyad exposes an internal application backend (api.inyad.com) but publishes no public developer API, documentation, or SDKs at this time.
image: https://framerusercontent.com/assets/SRkWhHWfj2ffIcca9HpNTpDrjzI.png
layout: provider
modified: '2026-07-19'
name: Inyad
nav: Providers
network: true
overview: 'Inyad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Payments, Point-of-Sale, and Invoicing.


  Inyad''s developer surface includes engineering blog, pricing, signup flow, and 2 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.17
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inyad/inyad-2026-07-25T222810.png
security:
- kind: domain-security
  name: Inyad Domain Security
  slug: inyad-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inyad
tags:
- Company
- Financial Services
- Payments
- Point-of-Sale
- Invoicing
- Fintech
- Small Business
- Africa
website: https://www.inyad.com/
---
