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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Equitus.ai platform, as described in the Getting Started page.
  name: Equitus Platform API
  slug: equitus-platform-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/equitusai/llms/equitusai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equitusai-llms.txt
- group: agent
  href: https://artifacts.apis.io/equitusai/well-known/equitusai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/equitusai-well-known.yml
- group: other
  href: https://artifacts.apis.io/equitusai/hosts/equitusai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equitusai-hosts.yml
- group: other
  href: https://artifacts.apis.io/equitusai/vendors/equitusai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/equitusai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.equitus.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.equitus.ai/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.equitus.ai/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.equitus.ai/blog
- group: auth
  href: https://artifacts.apis.io/equitusai/security/equitusai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equitusai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equitus.ai
coverage:
  checked: '2026-12-01'
  detail: Getting Started page returns HTML rendered via JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://www.equitus.ai/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Equitus.ai provides an AI‑ready data platform that builds knowledge graphs and neural network models for enterprise use. Their solution enables organizations to unlock the power of their own data with built‑in explainability, traceability, robust privacy controls, and the ability to fine‑tune large language models and knowledge graphs to meet specific regulatory and business requirements. The platform supports imagery analytics, data integration, and customizable AI pipelines for a wide range of industries.
image: https://static.wixstatic.com/media/f0a851_9763ac70ed1f49198bbcb90f4d0761d3%7Emv2.png/v1/fit/w_2500,h_1330,al_c/f0a851_9763ac70ed1f49198bbcb90f4d0761d3%7Emv2.png
layout: provider
modified: '2026-12-01'
name: Equitus.ai
nav: Providers
network: true
overview: 'Equitus.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Platform, Knowledge Graph, Enterprise, and Privacy.


  Equitus.ai''s developer surface includes getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Equitus.ai Domain Security
  slug: equitusai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: equitusai
tags:
- Artificial Intelligence
- Data Platform
- Knowledge Graph
- Enterprise
- Privacy
website: https://equitus.ai
---
