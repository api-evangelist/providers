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
  href: https://artifacts.apis.io/cellchorus/hosts/cellchorus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellchorus-hosts.yml
- group: other
  href: https://artifacts.apis.io/cellchorus/vendors/cellchorus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cellchorus-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cellchorus.com/news
- group: auth
  href: https://artifacts.apis.io/cellchorus/security/cellchorus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellchorus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cellchorus.com
- group: company
  title: ''
  type: About
  url: https://cellchorus.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cellchorus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cellchorus.com/s/CellChorus-Inc-FCOI-Policy-2024.pdf
- group: operate
  title: ''
  type: Contact
  url: https://cellchorus.com/contact
coverage:
  checked: '2026-12-14'
  detail: CellChorus provides no public API developer program or documentation.
  evidence:
  - status: 200
    url: https://cellchorus.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: CellChorus is a dynamic single‑cell analysis company based in Houston, Texas. It offers the TIMING™ platform, a visual‑AI system that quantifies cell movement, activation, interaction, killing and survival over time. The technology enables researchers and biotech firms to evaluate immune‑cell performance, accelerate candidate selection for clinical trials, and improve manufacturing consistency. CellChorus originated as a spin‑out from the University of Houston Single Cell Lab and is backed by Y‑Combinator.
image: http://static1.squarespace.com/static/5f467c6b965b0814b9e0ee96/t/613b8b6fbcf2475b96a94c4b/1631292271944/CellChorus_logo_1500x500_JPG.jpg?format=1500w
layout: provider
modified: '2026-12-13'
name: CellChorus
nav: Providers
network: true
overview: CellChorus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Single Cell, Artificial Intelligence, and Healthcare.
random_paper: 36
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 12.1
      score: 8.8
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CellChorus Domain Security
  slug: cellchorus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cellchorus
tags:
- Company
- Biotechnology
- Single Cell
- Artificial Intelligence
- Healthcare
website: https://cellchorus.com
---
