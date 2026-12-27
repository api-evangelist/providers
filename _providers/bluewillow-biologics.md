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
- description: API documentation not publicly available; no machine-readable contract discovered.
  name: BlueWillow Biologics API
  slug: bluewillow-biologics-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://bluewillow.com/feed/
- group: other
  href: https://artifacts.apis.io/bluewillow-biologics/hosts/bluewillow-biologics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluewillow-biologics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bluewillow-biologics/security/bluewillow-biologics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluewillow-biologics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluewillow.com/
- group: company
  title: ''
  type: About
  url: https://bluewillow.com/about-nanobio/
- group: company
  title: ''
  type: News
  url: https://bluewillow.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://bluewillow.com/contact/
coverage:
  checked: '2026-09-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.bluewillow.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: BlueWillow Biologics is a clinical‑stage biotechnology company pioneering intranasal vaccine technology. Their NanoVax® platform delivers antigens via an oil‑in‑water emulsion, aiming to transform prevention and treatment of infectious diseases, pandemic preparedness, and food allergies. The company originated from University of Michigan research and now advances human clinical trials of its adjuvant and delivery system.
image: https://bluewillow.com/wp-content/uploads/2020/03/BlueWillow-Logo.jpg
layout: provider
modified: '2026-10-06'
name: BlueWillow Biologics
nav: Providers
network: true
overview: 'BlueWillow Biologics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Intranasal Vaccines, Clinical Stage, Nanotechnology, and Health.


  BlueWillow Biologics'' developer surface includes product news and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluewillow-biologics/bluewillow-biologics-2026-10-11T102515.png
security:
- kind: domain-security
  name: BlueWillow Biologics Domain Security
  slug: bluewillow-biologics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bluewillow-biologics
tags:
- Biotechnology
- Intranasal Vaccines
- Clinical Stage
- Nanotechnology
- Health
- Company
website: https://bluewillow.com/
---
