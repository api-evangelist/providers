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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/blocko/hosts/blocko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blocko-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://blocko.io/news
- group: company
  title: ''
  type: Blog
  url: https://blocko.io/blog
- group: auth
  href: https://artifacts.apis.io/blocko/security/blocko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blocko.io
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/blocko
  reason: no-developer-program
  state: none
created: '2026-09-29'
description: 'Blocko is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://framerusercontent.com/images/mZndz3M7LGFcfVw8eWPjelahuHQ.png
layout: provider
modified: '2026-09-29'
name: Blocko
nav: Providers
network: true
overview: 'Blocko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Managed Service, BaaS, Decentralized Identity, and NFT.


  Blocko''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blocko/blocko-2026-11-03T122009.png
security:
- kind: domain-security
  name: Blocko Domain Security
  slug: blocko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blocko
tags:
- Blockchain
- Managed Service
- BaaS
- Decentralized Identity
- NFT
- Enterprise
website: https://blocko.io
---
