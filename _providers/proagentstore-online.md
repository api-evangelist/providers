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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.proagentstore.online
  baseurl_source: declared
  description: API for ProAgentStore platform
  name: ProAgentStore API
  slug: proagentstore-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/proagentstore-online/llms/proagentstore-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proagentstore-online-llms.txt
- group: other
  href: https://artifacts.apis.io/proagentstore-online/hosts/proagentstore-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proagentstore-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/proagentstore-online/vendors/proagentstore-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proagentstore-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/proagentstore-online/security/proagentstore-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proagentstore-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proagentstore.online/
- group: docs
  title: ''
  type: Documentation
  url: https://proagentstore.online/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://proagentstore.online/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://proagentstore.online/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://proagentstore.online/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProAgentStore
- group: start
  title: ''
  type: Sandbox
  url: https://proagentstore.online/console/
created: '2026-11-21'
description: ProAgentStore is an MCP‑first marketplace and runtime platform for server‑powered AI agents. Creators publish agent templates, users subscribe to private agent instances, and each instance maintains its own state, knowledge, memory, credentials, and runtime tasks. The console, API, MCP server, connectors, and local runner all operate on this private instance model, separating account connections from agent permissions.
image: https://proagentstore.online/og-image.png?v=2026-11-18
layout: provider
modified: '2026-11-21'
name: ProAgentStore
nav: Providers
network: true
overview: 'ProAgentStore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Agents, MCP, and Platform.


  ProAgentStore''s developer surface includes documentation, API reference, getting-started guide, changelog, sandbox, and 6 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 25.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 35.7
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProAgentStore Domain Security
  slug: proagentstore-online-domain-security
  summary_line: TLSv1.3 · HSTS
slug: proagentstore-online
tags:
- Artificial Intelligence
- Marketplace
- Agents
- MCP
- Platform
website: https://proagentstore.online/
---
