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
- description: CIF AI provides AI services including translation, sign language interpretation, and memory system APIs.
  name: CIF AI API
  slug: cif-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/thexi-dev/hosts/thexi-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thexi-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/thexi-dev/vendors/thexi-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thexi-dev-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thexi.dev/
- group: auth
  href: https://artifacts.apis.io/thexi-dev/security/thexi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thexi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thexi.dev/
coverage:
  checked: '2026-11-26'
  detail: The provider's OpenAPI endpoints return HTML pages instead of machine‑readable specs.
  evidence:
  - status: 200
    url: https://thexi.dev/openapi.json
  - status: 200
    url: https://thexi.dev/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: CIF AI is a Nairobi‑based organization that builds, tests, and validates artificial intelligence systems for real‑world conditions in Africa. It offers a neural machine translation API covering 16 African languages, a browser‑based Kenyan Sign Language interpreter, and a persistent memory system for AI tools. The team measures performance, safety, and bias, publishing benchmarks and research to ensure AI works where it is used.
layout: provider
modified: '2026-11-26'
name: CIF AI
nav: Providers
network: true
overview: 'CIF AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Translation, Accessibility, and Memory.


  CIF AI''s developer surface includes documentation and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CIF AI Domain Security
  slug: thexi-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thexi-dev
tags:
- Company
- Artificial Intelligence
- Translation
- Accessibility
- Memory
- Research
website: https://thexi.dev/
---
