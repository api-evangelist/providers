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
    agent_skills: verified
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bigmodel/llms/bigmodel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bigmodel-llms.txt
- group: other
  href: https://artifacts.apis.io/bigmodel/a2a/bigmodel-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bigmodel-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bigmodel/well-known/bigmodel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bigmodel-well-known.yml
- group: other
  href: https://artifacts.apis.io/bigmodel/hosts/bigmodel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigmodel-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bigmodel.cn/cn/guide/start/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bigmodel.cn/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bigmodel.cn/llms.txt
- group: auth
  href: https://artifacts.apis.io/bigmodel/security/bigmodel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigmodel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bigmodel.cn/
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.bigmodel.cn/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://docs.bigmodel.cn/.well-known/skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://bigmodel.cn/
  reason: no-developer-program
  state: none
created: '2026-10-20'
description: 'Zhipu AI is a company surfaced via the API Evangelist harvest backlog (source: g2-catalog) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-20'
name: Zhipu AI
nav: Providers
network: true
overview: 'Zhipu AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Zhipu AI''s developer surface includes getting-started guide, documentation, API reference, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bigmodel/bigmodel-2026-11-03T121721.png
security:
- kind: domain-security
  name: Zhipu AI Domain Security
  slug: bigmodel-domain-security
  summary_line: TLSv1.3
slug: bigmodel
tags:
- Company
website: https://bigmodel.cn/
---
