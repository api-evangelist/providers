---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/shiped-app/plans/shiped-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shiped-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/shiped-app/llms/shiped-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shiped-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/shiped-app/mcp/shiped-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shiped-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shiped-app/well-known/shiped-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shiped-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/shiped-app/hosts/shiped-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shiped-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/shiped-app/vendors/shiped-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shiped-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://shiped.app/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://shiped.app/docs/agent-setup
- group: auth
  href: https://artifacts.apis.io/shiped-app/security/shiped-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiped-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shiped.app/
- group: docs
  title: ''
  type: Documentation
  url: https://shiped.app/docs/agent-setup/cloud-agents
- group: commercial
  title: ''
  type: Pricing
  url: https://shiped.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shiped.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shiped.app/privacy
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on shiped.app or its API host.
  evidence:
  - status: 0
    url: https://api.shiped.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shiped provides a platform to deploy AI‑generated code and run AI agents in the cloud. Users can upload code produced by Claude, ChatGPT, or other models, and Shiped hosts it on a subdomain, offering free and paid plans with varying project limits, storage, and agent hours. The service includes a web‑based workspace, MCP integration, and tools for quick deployment without needing Git or configuration files.
image: https://shiped.app/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at shiped.app requiring OAuth.
  name: Shiped MCP Server
  slug: shiped-app-mcp-yml
modified: '2026-11-24'
name: Shiped
nav: Providers
network: true
overview: 'Shiped is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Shiped''s developer surface includes getting-started guide, documentation, pricing, and 11 more developer resources.'
plans:
- name: Shiped Plans Pricing
  plan_count: 3
  slug: shiped-app-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shiped Domain Security
  slug: shiped-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shiped-app
tags:
- Company
website: https://shiped.app/
---
