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
    agentic_commerce: platform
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API reference page exists but provides no machine‑readable contract.
  name: Hyperreal Digital API
  slug: hyperreal-digital-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hyperreal-digital/llms/hyperreal-digital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperreal-digital-llms.txt
- group: agent
  href: https://artifacts.apis.io/hyperreal-digital/well-known/hyperreal-digital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperreal-digital-well-known.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hyperreal.io/blog
- group: other
  href: https://artifacts.apis.io/hyperreal-digital/hosts/hyperreal-digital-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hyperreal-digital-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyperreal-digital/vendors/hyperreal-digital-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hyperreal-digital-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hyperreal-digital/security/hyperreal-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperreal-digital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyperreal.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.hyperreal.io
- group: docs
  title: ''
  type: APIReference
  url: https://www.hyperreal.io/_api/mcp
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI or other machine‑readable contract discovered at known API hosts.
  evidence:
  - status: 404
    url: https://www.hyperreal.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hyperreal Digital is an immersive avatar entertainment company that creates digital human performances for live concerts, events, and media. Leveraging its patented Digital DNA platform, Hyperreal builds realistic avatar shows featuring legendary artists, delivering end‑to‑end production, lighting, sound, and immersive experiences. The company aims to fill the void left by unavailable performers, scaling avatar concerts globally through its HyperSpace ecosystem.
image: https://static.wixstatic.com/media/af7938_e6032f419c424d1da082dd8b02bdb267~mv2.png/v1/fill/w_1200,h_628,al_c/af7938_e6032f419c424d1da082dd8b02bdb267~mv2.png
layout: provider
modified: '2026-12-03'
name: Hyperreal Digital
nav: Providers
network: true
overview: 'Hyperreal Digital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Avatars, Immersive, Entertainment, and Digital Human.


  Hyperreal Digital''s developer surface includes engineering blog, documentation, API reference, and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 11.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperreal-digital/hyperreal-digital-2026-12-08T215641.png
security:
- kind: domain-security
  name: Hyperreal Digital Domain Security
  slug: hyperreal-digital-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hyperreal-digital
tags:
- Company
- Avatars
- Immersive
- Entertainment
- Digital Human
website: https://hyperreal.io
---
