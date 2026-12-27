---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only Base Mainnet (chain_id 8453) API for AI agents. Preflight (POST /v2/execution/preflight) simulates one unsigned candidate transaction before signing and Verification (POST /v2/execution/veri
  name: DLL Execution API
  slug: dll-execution
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/dll-io/rate-limits/dll-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dll-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dll-io/plans/dll-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dll-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dll-io/conventions/dll-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dll-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/dll-io/conventions/dll-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dll-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dll-io/authentication/dll-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dll-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/dll-io/lifecycle/dll-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dll-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dll-io/errors/dll-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dll-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dll-io/conformance/dll-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dll-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/dll-io/mcp/dll-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dll-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dll-io/mcp/dll-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dll-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/dll-io/hosts/dll-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dll-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dll-io/integrations/dll-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dll-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dll-io/vendors/dll-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dll-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dll-io/security/dll-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dll-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dll.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/dllio/dll-execution-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dllio
- group: start
  title: ''
  type: SignUp
  url: https://dll.io/auth/register
- group: start
  title: ''
  type: Login
  url: https://dll.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dll.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dll.io/privacy
created: '2026-12-24'
description: DLL Systems, Inc. (dll.io) builds AI tools for agents and individuals. Its consumer product, DLL Position Engine (DLL 位置引擎), is a bilingual Chinese/English AI advisor that structures personal decisions around goals, resources and constraints, sold as monthly Plus and Pro point plans. Its developer product, DLL Execution, is a read-only Base Mainnet API and remote MCP service that lets AI agents preflight (simulate) an unsigned transaction before signing and verify an already-broadcast transaction afterward, returning structured judgments, reason codes and evidence without ever signing, broadcasting or taking custody.
image: https://dll.io/position-engine-og
layout: provider
mcp_servers:
- description: Official remote MCP adapter (version 0.1.0) for DLL Execution, documented by DLL Systems in its dll-execution-docs repository and published to the MCP registry as io.github.dllio/dll-execution. It exp
  name: DLL Execution MCP Server
  slug: dll-execution-mcp-server
modified: '2026-12-24'
name: DLL Systems
nav: Providers
network: true
overview: 'DLL Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Blockchain, and Base.


  DLL Systems'' developer surface includes authentication, documentation, signup flow, and 18 more developer resources.'
plans:
- name: DLL Systems Plans Pricing
  plan_count: 3
  slug: dll-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: DLL Systems Rate Limits
  slug: dll-io-rate-limits
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 26.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DLL Systems Authentication
  slug: dll-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DLL Systems Domain Security
  slug: dll-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dll-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- Blockchain
- Base
- Transaction Simulation
- MCP
- Decision Support
website: https://dll.io/
---
