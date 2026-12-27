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
- description: API for Nextkidney's platform, as documented on their website. No public machine‑readable contract was found.
  name: Nextkidney API
  slug: nextkidney-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nextkidney/hosts/nextkidney-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextkidney-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://nextkidney.com/news/
- group: auth
  href: https://artifacts.apis.io/nextkidney/security/nextkidney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextkidney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextkidney.com
coverage:
  checked: '2026-12-17'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other spec files were accessible on the API host.
  evidence:
  - status: 404
    url: https://api.nextkidney.com/openapi.json
  - status: 404
    url: https://api.nextkidney.com/openapi.yaml
  - status: 404
    url: https://api.nextkidney.com/asyncapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Nextkidney is a Dutch company developing the first truly portable home hemodialysis device, Neokidney. It aims to give patients autonomy by allowing dialysis anywhere, improving quality of life, reducing treatment costs, and supporting frequent dialysis for better health outcomes. The company operates in the Netherlands, Switzerland, and Singapore, collaborating with health insurers, patient associations, and medical professionals worldwide.
layout: provider
modified: '2026-12-17'
name: Nextkidney
nav: Providers
network: true
overview: Nextkidney is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Devices, Home Hemodialysis, Neokidney, and Dutch.
random_paper: 11
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.24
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nextkidney Domain Security
  slug: nextkidney-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nextkidney
tags:
- Healthcare
- Medical Devices
- Home Hemodialysis
- Neokidney
- Dutch
website: https://nextkidney.com
---
