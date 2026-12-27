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
- description: API for Work Context Protocol providing endpoints for managing work items, memory, and tool integrations.
  name: Work Context Protocol API
  slug: work-context-protocol-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/workcontextprotocol-io/well-known/workcontextprotocol-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workcontextprotocol-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/workcontextprotocol-io/hosts/workcontextprotocol-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workcontextprotocol-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workcontextprotocol.io/terms
- group: auth
  title: ''
  type: Security
  url: https://workcontextprotocol.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workcontextprotocol.io/privacy
- group: start
  title: ''
  type: Login
  url: https://workcontextprotocol.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://workcontextprotocol.io/docs/setup
- group: start
  title: ''
  type: GettingStarted
  url: https://workcontextprotocol.io/docs/setup/claude-code
- group: auth
  href: https://artifacts.apis.io/workcontextprotocol-io/security/workcontextprotocol-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workcontextprotocol-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workcontextprotocol.io/
coverage:
  checked: '2026-11-29'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://workcontextprotocol.io/docs/setup
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Work Context Protocol (WCP) provides a cloud platform that enables AI agents to maintain persistent memory across sessions, allowing seamless continuation of work items, documents, and tool interactions. Users can create, store, and retrieve work artifacts, configure tool calls, and integrate with popular AI assistants such as Claude, Cursor, and Codex. The service emphasizes privacy, data ownership, and secure handling, with no advertising or AI model training on user data.
layout: provider
modified: '2026-11-28'
name: Work Context Protocol
nav: Providers
network: true
overview: 'Work Context Protocol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Persistence, Workflows, and Cloud.


  Work Context Protocol''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Work Context Protocol Domain Security
  slug: workcontextprotocol-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workcontextprotocol-io
tags:
- Company
- Artificial Intelligence
- Persistence
- Workflows
- Cloud
website: https://workcontextprotocol.io/
---
