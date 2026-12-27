---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/signaldaemon-com/changelog/signaldaemon-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signaldaemon-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/signaldaemon-com/authentication/signaldaemon-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signaldaemon-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/signaldaemon-com/llms/signaldaemon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signaldaemon-com-llms.txt
- group: other
  href: https://artifacts.apis.io/signaldaemon-com/hosts/signaldaemon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signaldaemon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signaldaemon-com/vendors/signaldaemon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signaldaemon-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://signaldaemon.com/narratives/security
- group: start
  title: ''
  type: Sandbox
  url: https://signaldaemon.com/console
- group: commercial
  title: ''
  type: Pricing
  url: https://signaldaemon.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://signaldaemon.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://signaldaemon.com/quickstart
- group: auth
  href: https://artifacts.apis.io/signaldaemon-com/security/signaldaemon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signaldaemon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signaldaemon.com/
coverage:
  checked: '2026-11-24'
  detail: API documentation pages are served as HTML shells requiring JavaScript rendering, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://signaldaemon.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Signaldaemon provides market narrative signals for AI agents, delivering clean crypto, AI, and macro narratives with derived signals that agents cannot compute from raw search. It aggregates cross‑source convergence and capital divergence, offering de‑noised, source‑attributed data for machine consumption. The platform offers a REST and MCP interface, with a quick‑start guide, pricing, and documentation available online.
image: https://signaldaemon.com/assets/og.png
layout: provider
modified: '2026-11-24'
name: signaldaemon
nav: Providers
network: true
overview: 'signaldaemon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Signal Intelligence, AI Agents, and Cryptocurrency.


  signaldaemon''s developer surface includes changelog, authentication, sandbox, pricing, getting-started guide, and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 46.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: signaldaemon Authentication
  slug: signaldaemon-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: signaldaemon Domain Security
  slug: signaldaemon-com-domain-security
  summary_line: TLSv1.3
slug: signaldaemon-com
tags:
- Signal Intelligence
- AI Agents
- Cryptocurrency
website: https://signaldaemon.com/
---
