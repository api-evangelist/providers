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
    auth_clarity: false
    cli: half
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: StateLode provides a Model Context Protocol (MCP) API for developers. Documentation is at https://statelode.dev/docs/.
  name: StateLode API
  slug: statelode-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/statelode-dev/cli/statelode-dev-cli.yml
  title: ''
  type: CLI
  url: cli/statelode-dev-cli.yml
- group: agent
  href: https://artifacts.apis.io/statelode-dev/llms/statelode-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statelode-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/statelode-dev/well-known/statelode-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statelode-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/statelode-dev/hosts/statelode-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statelode-dev-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.statelode.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://statelode.dev/docs/agent-setup
- group: auth
  href: https://artifacts.apis.io/statelode-dev/security/statelode-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statelode-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statelode.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://statelode.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://statelode.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statelode.dev/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statelode.dev/terms/
- group: other
  title: ''
  type: Image
  url: https://statelode.dev/brand/og-home.png
coverage:
  checked: '2026-11-25'
  detail: All API endpoints require authentication and no public contract is available.
  evidence:
  - status: 401
    url: https://api.statelode.dev/mcp
  reason: auth-required
  state: gated
created: '2026-11-25'
description: 'statelode-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://statelode.dev/brand/og-home.png
layout: provider
modified: '2026-11-25'
name: StateLode
nav: Providers
network: true
overview: 'StateLode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Task Board, AI Coding Agents, Developer Tools, and Shared Workspace.


  StateLode''s developer surface includes CLI, getting-started guide, documentation, pricing, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StateLode Domain Security
  slug: statelode-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: statelode-dev
tags:
- Task Board
- AI Coding Agents
- Developer Tools
- Shared Workspace
website: https://statelode.dev/
---
