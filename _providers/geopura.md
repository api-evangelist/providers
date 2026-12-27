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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for GeoPura renewable energy solutions and emissions tools
  name: GeoPura API
  slug: geopura-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/geopura/well-known/geopura-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geopura-well-known.yml
- group: other
  href: https://artifacts.apis.io/geopura/hosts/geopura-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geopura-hosts.yml
- group: other
  href: https://artifacts.apis.io/geopura/vendors/geopura-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geopura-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geopura.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geopura.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.geopura.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.geopura.com/news/blog/
- group: auth
  href: https://artifacts.apis.io/geopura/security/geopura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geopura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geopura.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.geopura.com despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.geopura.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GeoPura Ltd provides renewable energy solutions, focusing on hydrogen-powered generators, zero‑emission fuels, and emissions‑calculating tools for data centres, maritime, utilities and film‑TV sectors. The company offers engineering, design, and deployment services to help clients reduce carbon footprints and meet sustainability goals, leveraging partnerships with leading technology firms.
image: https://www.geopura.com/wp-content/uploads/2026/01/siemens-energy.jpg
layout: provider
modified: '2026-12-02'
name: GeoPura Ltd
nav: Providers
network: true
overview: 'GeoPura Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Renewable Energy, Hydrogen, Sustainability, Engineering, and Cleantech.


  GeoPura Ltd''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 13.2
      score: 11.9
      weight: 0.15
    base: 10.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geopura/geopura-2026-12-08T211817.png
security:
- kind: domain-security
  name: GeoPura Ltd Domain Security
  slug: geopura-domain-security
  summary_line: TLSv1.3 · DMARC
slug: geopura
tags:
- Renewable Energy
- Hydrogen
- Sustainability
- Engineering
- Cleantech
website: https://www.geopura.com
---
