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
  href: https://artifacts.apis.io/biocoach/hosts/biocoach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biocoach-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://biocoach.health/news/
- group: auth
  href: https://artifacts.apis.io/biocoach/security/biocoach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biocoach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biocoach.health
coverage:
  checked: '2026-09-28'
  detail: No OpenAPI or other machine‑readable contract was found at typical endpoints.
  evidence:
  - status: 404
    url: https://api.biocoach.health/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: BioCoach is a digital health company based in Minneapolis, Minnesota, offering personalized nutrition and metabolic health support through AI‑driven meal planning, glucose and ketone monitoring hardware, and subscription‑based coaching. It aims to help employees stay healthy year‑round, reducing healthcare costs for employers while providing tools for pre‑diabetes, obesity, and overall wellness.
layout: provider
modified: '2026-09-28'
name: BioCoach
nav: Providers
network: true
overview: BioCoach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Digital Health, Nutrition, Artificial Intelligence, and Longevity.
random_paper: 24
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 12.1
      score: 2.1
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biocoach/biocoach-2026-10-11T102252.png
security:
- kind: domain-security
  name: BioCoach Domain Security
  slug: biocoach-domain-security
  summary_line: TLSv1.3 · DMARC
slug: biocoach
tags:
- Health
- Digital Health
- Nutrition
- Artificial Intelligence
- Longevity
- Company
website: https://biocoach.health
---
