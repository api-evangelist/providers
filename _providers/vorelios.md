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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vorelios/hosts/vorelios-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vorelios-hosts.yml
- group: other
  href: https://artifacts.apis.io/vorelios/vendors/vorelios-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vorelios-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vorelios/security/vorelios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vorelios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vorelios.com
- group: company
  title: ''
  type: Blog
  url: https://vorelios.com/writing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vorelios
coverage:
  checked: '2026-12-24'
  detail: Vorelios is a two-person YC Fall 2026 physics-AI research lab whose site is three pages (home, writing index, investor memo) with no docs, API reference, llms.txt or contract; its GitHub org has no public repositories and api.vorelios.com does not resolve.
  evidence:
  - status: 200
    url: https://vorelios.com
  - status: 200
    url: https://vorelios.com/sitemap.xml
  - status: 404
    url: https://vorelios.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/vorelios/repos
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Vorelios, Inc. is a San Francisco research lab (Y Combinator Fall 2026) building AI that understands the physical world and engineers in it: a single learned model of physics covering fluids, structures and heat together, trained on solver-generated physics data, and AI that uses it to search, invent and engineer designs. It publishes no public API, SDK or developer program; its site carries research writing and a founders contact address.'
image: https://vorelios.com/assets/vorelios-card.jpg?v=bd9e084211
layout: provider
modified: '2026-12-24'
name: Vorelios
nav: Providers
network: true
overview: 'Vorelios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Physics Simulation, Engineering, and Hardtech.


  Vorelios'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.95
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vorelios Domain Security
  slug: vorelios-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vorelios
tags:
- Company
- Artificial Intelligence
- Physics Simulation
- Engineering
- Hardtech
- Research Lab
- Y Combinator
website: https://vorelios.com
---
