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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for NiubiAgent platform, providing endpoints for lab searches, sponsor feeds, metrics, and content markdown.
  name: NiubiAgent API
  slug: niubiagent-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/niubiagent-com/llms/niubiagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/niubiagent-com-llms.txt
- group: other
  href: https://artifacts.apis.io/niubiagent-com/hosts/niubiagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/niubiagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/niubiagent-com/vendors/niubiagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/niubiagent-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/niubiagent-com/security/niubiagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niubiagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://niubiagent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.niubiagent.com/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.niubiagent.com/privacy
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.niubiagent.com/openapi.json
  - status: 0
    url: https://api.niubiagent.com/openapi.yaml
  - status: 0
    url: https://api.niubiagent.com/swagger.json
  - status: 404
    url: https://www.niubiagent.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NiubiAgent provides a platform for reproducible MCP compatibility experiments, aggregating agent ecosystem updates, health checks, and structured signals about tools, models, and safety research. It offers APIs for lab searches, sponsor feeds, metrics, and content markdown, supporting developers and researchers in the emerging agent economy.
image: https://www.niubiagent.com/icons/niubiagent-app-icon-512.png
layout: provider
modified: '2026-11-19'
name: niubiagent
nav: Providers
network: true
overview: 'niubiagent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Platform, MCP, Compatibility, and Signals.


  niubiagent''s developer surface includes documentation and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: niubiagent Domain Security
  slug: niubiagent-com-domain-security
  summary_line: TLSv1.3
slug: niubiagent-com
tags:
- Agents
- Platform
- MCP
- Compatibility
- Signals
website: https://niubiagent.com/
---
