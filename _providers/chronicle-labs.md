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
- group: company
  title: ''
  type: Blog
  url: https://chronicle-labs.com/blog
- group: auth
  href: https://artifacts.apis.io/chronicle-labs/security/chronicle-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chronicle-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chronicle-labs.com
- group: start
  title: ''
  type: SignUp
  url: https://www.app.chronicle-labs.com/signup
- group: operate
  title: ''
  type: Support
  url: https://chronicle-labs.com/book-call
- group: agent
  href: https://artifacts.apis.io/chronicle-labs/llms/chronicle-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chronicle-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/chronicle-labs/well-known/chronicle-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chronicle-labs-well-known.yml
created: '2026-07-17'
description: 'Chronicle Labs is a Y Combinator-backed (Spring 2026) company building infrastructure for teams running AI agents in production. The platform turns production data into staging environments: it reconstructs real end-to-end workflows from production data streams, generates test scenarios from those workflows, runs agents against replicated production environments (its Backtest Arena), and monitors live agents with autonomous fix and rollback. The pitch is to help engineering teams prove their AI agents work before they ship, replacing hand-built evals and "vibe-deploying" with backtesting against a team''s actual operational reality. Typical customers run AI agents in customer service, payments, refunds, and other high-stakes workflows, and Chronicle Labs reports integrating with 100+ production tools. Founded in San Francisco by Ayman Saleh (CEO) and Rowan Zyadeh. At profiling time the product is accessed via a hosted web application behind sign-up; there is no public API,
  OpenAPI specification, or SDK, and the company publishes an llms.txt at its primary host.'
image: https://framerusercontent.com/images/eQyquoU7a6oSDASVNxovJDx70.png
layout: provider
modified: '2026-10-06'
name: Chronicle Labs
nav: Providers
network: true
overview: 'Chronicle Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Testing, Agent Evaluation, and Observability.


  Chronicle Labs'' developer surface includes engineering blog, signup flow, support, and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chronicle-labs/chronicle-labs-2026-07-25T205305.png
security:
- kind: domain-security
  name: Chronicle Labs Domain Security
  slug: chronicle-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chronicle-labs
tags:
- Company
- AI Agents
- Agent Testing
- Agent Evaluation
- Observability
- Staging Environments
- Backtesting
- LLMOps
- Y Combinator
- Artificial Intelligence
website: https://chronicle-labs.com
---
