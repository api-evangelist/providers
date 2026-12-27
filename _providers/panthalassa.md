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
- group: company
  title: ''
  type: Website
  url: https://panthalassa.com/
- group: company
  title: ''
  type: Careers
  url: https://panthalassa.com/join
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/p9a/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/_panthalassa
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@panthalassa.energy
- group: auth
  href: https://artifacts.apis.io/panthalassa/security/panthalassa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panthalassa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/panthalassa/llms/panthalassa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panthalassa-llms.txt
coverage:
  checked: '2026-08-26'
  detail: Panthalassa is a pre-commercial ocean wave-energy hardware company whose entire public web presence is two Prismic-backed pages (a homepage and a Greenhouse-fed careers page); it resolves no api/docs/developer/app/mcp subdomain, has no GitHub organization, and every /.well-known/ and spec path on panthalassa.com returns a hard 404.
  evidence:
  - status: 200
    url: https://panthalassa.com/
  - status: 404
    url: https://panthalassa.com/openapi.json
  - status: 404
    url: https://panthalassa.com/.well-known/api-catalog
  - status: 404
    url: https://panthalassa.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/panthalassa
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Panthalassa is a Portland, Oregon public-benefit corporation founded in 2016 that builds ocean wave-energy "nodes" — a buoyant sphere and central tube that convert deep-water wave motion into electricity in the open ocean. Rather than transmitting power to shore, the company pairs each node with sealed, seawater-cooled compute containers so the electrons power AI and data-center workloads at sea, backhauled over satellite link. It has run the Ocean-2 Pacific pilot and markets no public API, SDK, developer portal or machine-readable contract; this profile records that absence and the company's public web surface.
image: https://panthalassa.com/images/favicon.png
layout: provider
modified: '2026-08-26'
name: Panthalassa
nav: Providers
network: true
overview: 'Panthalassa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Wave Energy, and Ocean.


  Panthalassa''s developer surface includes YouTube channel and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/panthalassa/panthalassa-2026-09-02T150905.png
security:
- kind: domain-security
  name: Panthalassa Domain Security
  slug: panthalassa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: panthalassa
tags:
- Company
- Energy
- Renewable Energy
- Wave Energy
- Ocean
- Data Center
- Compute
- Climate Tech
- Hardware
- Public Benefit Corporation
website: https://panthalassa.com/
---
