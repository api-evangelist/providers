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
    consent_identity: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zippedi provides AI‑powered retail inventory APIs as described in their developer portal.
  name: Zippedi API
  slug: zippedi-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/zippedi/llms/zippedi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zippedi-llms.txt
- group: agent
  href: https://artifacts.apis.io/zippedi/well-known/zippedi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zippedi-well-known.yml
- group: other
  href: https://artifacts.apis.io/zippedi/hosts/zippedi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zippedi-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://home.zippedi.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://home.zippedi.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://home.zippedi.com/blog/
- group: auth
  href: https://artifacts.apis.io/zippedi/security/zippedi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zippedi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://home.zippedi.com/
coverage:
  checked: '2026-12-25'
  detail: No public developer program or API documentation found on the provider's website.
  evidence:
  - status: 200
    url: https://home.zippedi.com/
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Zippedi is a Silicon Valley‑based company founded in 2018 that provides AI‑powered robotics and computer‑vision solutions to digitize retail stores. Its platform creates digital twins of physical stores, captures high‑resolution imagery with autonomous robots, and delivers real‑time inventory insights via open APIs. Deployed in hundreds of locations worldwide, Zippedi helps retailers reduce stock‑outs, improve shelf availability, and increase sales while lowering operational costs.
layout: provider
modified: '2026-12-25'
name: Zippedi
nav: Providers
network: true
overview: 'Zippedi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Store Digitization, Robotics, and Computer Vision.


  Zippedi''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 7.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zippedi Domain Security
  slug: zippedi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zippedi
tags:
- Retail
- Store Digitization
- Robotics
- Computer Vision
website: https://home.zippedi.com/
---
