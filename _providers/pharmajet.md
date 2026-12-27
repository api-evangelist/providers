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
- group: other
  href: https://artifacts.apis.io/pharmajet/hosts/pharmajet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pharmajet-hosts.yml
- group: other
  href: https://artifacts.apis.io/pharmajet/vendors/pharmajet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pharmajet-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://pharmajet.com/news/
- group: auth
  href: https://artifacts.apis.io/pharmajet/security/pharmajet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pharmajet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pharmajet.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pharmajet.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pharmajet.com/privacy-statement-us/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://pharmajet.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: PharmaJet is a commercial-stage MedTech company that develops needle‑free injection systems for vaccines and therapeutics. Based in Golden, Colorado, the company partners with pharmaceutical manufacturers to improve delivery efficacy, reduce sharps injuries, and streamline manufacturing. Its FDA‑cleared and CE‑marked devices, such as the Tropis® intradermal injector, are used globally for immunization programs and clinical trials. PharmaJet offers a proven regulatory pathway, reusable devices, and scalable production, aiming to enhance patient experience and accelerate market access for injectable medicines.
image: https://pharmajet.com/wp-content/uploads/2021/11/tropis.png
layout: provider
modified: '2026-12-18'
name: Pharmajet
nav: Providers
network: true
overview: Pharmajet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Needle‑Free Injection, Vaccines, Therapeutics, and Patient Delivery.
random_paper: 36
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 7.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pharmajet Domain Security
  slug: pharmajet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pharmajet
tags:
- Needle‑Free Injection
- Vaccines
- Therapeutics
- Patient Delivery
website: https://pharmajet.com
---
