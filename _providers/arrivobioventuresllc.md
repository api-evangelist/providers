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
- description: API surface discovered via host api.arrivobio.com but no machine-readable spec found.
  name: Arrivo Bio API
  slug: arrivo-bio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/arrivobioventuresllc/hosts/arrivobioventuresllc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arrivobioventuresllc-hosts.yml
- group: other
  href: https://artifacts.apis.io/arrivobioventuresllc/vendors/arrivobioventuresllc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arrivobioventuresllc-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://arrivobio.com/news/
- group: auth
  href: https://artifacts.apis.io/arrivobioventuresllc/security/arrivobioventuresllc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrivobioventuresllc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arrivobio.com
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at api.arrivobio.com despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.arrivobio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Arrivobioventuresllc, operating as Arrivo BioVentures, is a holding company overseeing Sirtsei Pharmaceuticals and Panafina Inc., developing innovative medicines such as SP-624 for major depressive disorder and RABI-767 for severe acute pancreatitis. The company focuses on delivering meaningful health outcomes through advanced drug candidates and expanded access programs.
image: https://arrivobio.com/content/uploads/2025/01/Arrivo_transparent.png
layout: provider
modified: '2026-09-26'
name: Arrivobioventuresllc
nav: Providers
network: true
overview: Arrivobioventuresllc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Pharmaceuticals, Holding Company, Clinical Trials, and Mental Health.
random_paper: 20
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.21
  coverage:
    artifact_dirs: 7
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
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arrivobioventuresllc/arrivobioventuresllc-2026-10-11T100403.png
security:
- kind: domain-security
  name: Arrivobioventuresllc Domain Security
  slug: arrivobioventuresllc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arrivobioventuresllc
tags:
- Biotechnology
- Pharmaceuticals
- Holding Company
- Clinical Trials
- Mental Health
website: https://arrivobio.com
---
