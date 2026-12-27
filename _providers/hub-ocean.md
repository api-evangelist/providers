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
- description: HUB Ocean provides data access via its website and documentation.
  name: HUB Ocean API
  slug: hub-ocean-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hub-ocean/llms/hub-ocean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hub-ocean-llms.txt
- group: other
  href: https://artifacts.apis.io/hub-ocean/hosts/hub-ocean-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hub-ocean-hosts.yml
- group: other
  href: https://artifacts.apis.io/hub-ocean/vendors/hub-ocean-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hub-ocean-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hubocean.earth/press/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/C4IROcean
- group: company
  title: ''
  type: Blog
  url: https://www.hubocean.earth/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hubocean.earth/reference/sdk/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hubocean.earth/
- group: auth
  href: https://artifacts.apis.io/hub-ocean/security/hub-ocean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hub-ocean-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hubocean.earth/
coverage:
  checked: '2026-10-23'
  detail: The HUB Ocean website is a Squarespace site delivering HTML with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.hubocean.earth/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-23'
description: HUB Ocean is an independent, non-profit foundation focused on unlocking ocean data. It operates a global partner community to create the Ocean Data Platform, applications, and tools that support innovative ocean governance and research. The organization collaborates with stakeholders worldwide to pilot new approaches for sustainable ocean management and data-driven decision making.
image: http://static1.squarespace.com/static/60d9cb21964164103233a604/t/629aa705ad3eca53f4fc4dae/1654302469697/Deeptrekker.png?format=1500w
layout: provider
modified: '2026-10-23'
name: HUB Ocean
nav: Providers
network: true
overview: 'HUB Ocean is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Ocean, Data, Non-Profit, Foundations, and Community.


  HUB Ocean''s developer surface includes engineering blog, API reference, documentation, and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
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
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hub-ocean/hub-ocean-2026-11-03T133510.png
security:
- kind: domain-security
  name: HUB Ocean Domain Security
  slug: hub-ocean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hub-ocean
tags:
- Ocean
- Data
- Non-Profit
- Foundations
- Community
- Open Source
website: https://www.hubocean.earth/
---
