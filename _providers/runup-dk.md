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
api_count: 1
apis:
- description: API for Runup services
  name: Runup API
  slug: runup-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/runup-dk/hosts/runup-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runup-dk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/runup-dk/security/runup-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runup-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runup.dk/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI or other machine‑readable contract discovered at https://api.runup.dk/ after probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.runup.dk/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Emil Hyltoft Eriksen is a Danish technologist and problem‑solver who blends design, code, data and AI to create practical solutions. With over ten years of experience developing business‑critical software for Danish eye‑care providers, he also runs his own projects ranging from web design and photography to AI models and hardware. His work emphasizes security, reliability and user‑focused design, aiming to bridge disciplines for effective outcomes.
layout: provider
modified: '2026-11-24'
name: Emil Hyltoft Eriksen
nav: Providers
network: true
overview: Emil Hyltoft Eriksen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Artificial Intelligence, Web Development, Photography, and Danish.
random_paper: 22
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emil Hyltoft Eriksen Domain Security
  slug: runup-dk-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: runup-dk
tags:
- Technology
- Artificial Intelligence
- Web Development
- Photography
- Danish
website: https://runup.dk/
---
