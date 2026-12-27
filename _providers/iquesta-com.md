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
  href: https://artifacts.apis.io/iquesta-com/hosts/iquesta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iquesta-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://recruteurs.iquesta.com/login
- group: auth
  href: https://artifacts.apis.io/iquesta-com/security/iquesta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iquesta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iquesta.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at https://api.iquesta.com/openapi.json (404).
  evidence:
  - status: 404
    url: https://api.iquesta.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: iQuesta is a French platform that aggregates internship, apprenticeship, student job and entry‑level employment offers. It centralises thousands of listings across sectors such as commerce, engineering, finance and communication, providing resources like CV advice, interview tips and career guides. The site also offers company directories, training programmes and a recruiter portal, aiming to boost employability for students and recent graduates in France.
image: https://www.iquesta.com/assets/img/covers/home_background_1920.webp
layout: provider
modified: '2026-11-12'
name: iQuesta
nav: Providers
network: true
overview: iQuesta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Board, Internship, French, Education, and Recruiting.
random_paper: 8
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.51
  coverage:
    artifact_dirs: 7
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
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iquesta-com/iquesta-com-2026-12-08T221250.png
security:
- kind: domain-security
  name: iQuesta Domain Security
  slug: iquesta-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iquesta-com
tags:
- Job Board
- Internship
- French
- Education
- Recruiting
website: https://iquesta.com/
---
