---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
- description: REST API (/api/v1) behind Provenonce's agent identity registry, covering agent registration, heartbeat liveness, SIGIL naming, signed passports, verification, lineage and spawn, beats proof-of-work su
  name: Provenonce Registry API
  slug: provenonce-registry-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/provenonce-dev/rate-limits/provenonce-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/provenonce-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/provenonce-dev/plans/provenonce-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/provenonce-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/provenonce-dev/changelog/provenonce-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/provenonce-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/provenonce-dev/conventions/provenonce-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/provenonce-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/provenonce-dev/conventions/provenonce-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/provenonce-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/provenonce-dev/sandbox/provenonce-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/provenonce-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/provenonce-dev/authentication/provenonce-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/provenonce-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/provenonce-dev/lifecycle/provenonce-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/provenonce-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/provenonce-dev/lifecycle/provenonce-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/provenonce-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/provenonce-dev/errors/provenonce-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/provenonce-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/provenonce-dev/conformance/provenonce-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/provenonce-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/provenonce-dev/mcp/provenonce-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/provenonce-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/provenonce-dev/hosts/provenonce-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/provenonce-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/provenonce-dev/integrations/provenonce-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/provenonce-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/provenonce-dev/vendors/provenonce-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/provenonce-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/provenonce-dev/packages/provenonce-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/provenonce-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/provenonce-dev/packages/provenonce-dev-packages.yml
  title: ''
  type: Packages
  url: packages/provenonce-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/provenonce-dev/security/provenonce-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provenonce-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://provenonce.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProvenonceAI
coverage:
  checked: '2026-12-24'
  detail: Provenonce's API had a public reference (provenonce.dev/api-reference, Wayback-archived 2026-04-12) and a contract linked from its MCP README at provenonce.io/openapi.yaml, but on 2026-12-24 provenonce.dev, provenonce.io and beats.provenonce.dev all return Vercel HTTP 402 DEPLOYMENT_DISABLED on every path, the spec included, and no archived copy of the spec exists.
  evidence:
  - status: 402
    url: https://provenonce.io/openapi.yaml
  - status: 402
    url: https://provenonce.io/api/v1/fees/summary
  - status: 402
    url: https://provenonce.dev/
  - status: 402
    url: https://provenonce.dev/openapi.json
  - status: 402
    url: https://provenonce.io/
  - status: 402
    url: https://beats.provenonce.dev/
  - status: 402
    url: https://beats.provenonce.dev/openapi.json
  - status: 200
    url: https://github.com/ProvenonceAI/provenonce-mcp
  reason: defunct
  state: none
created: '2026-12-24'
description: 'Provenonce provides cryptographic identity infrastructure for AI agents: a permanent agent hash, SIGIL naming (a verified identity class and tier), signed passports verifiable offline by third parties, heartbeat liveness proofs, VDF-based beats proofs of computational work, and lineage chains for spawned child agents, with some operations settled via Solana (SOL) transactions. It publishes the open-source @provenonce/mcp server (MIT, npm, stdio) listed in the official MCP Registry. As of 2026-12-24 its websites provenonce.dev and provenonce.io return HTTP 402 DEPLOYMENT_DISABLED on every path.'
image: https://avatars.githubusercontent.com/u/267448115?v=4
layout: provider
mcp_servers:
- description: Official open-source Provenonce MCP server (@provenonce/mcp, MIT), published to npm and listed in the official MCP Registry as io.github.ProvenonceAI/provenonce. It runs locally over stdio and calls t
  name: Provenonce MCP Server
  slug: provenonce-mcp-server
modified: '2026-12-24'
name: Provenonce
nav: Providers
network: true
overview: 'Provenonce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Identity, Cryptography, and MCP.


  Provenonce''s developer surface includes changelog, sandbox, authentication, and 17 more developer resources.'
plans:
- name: Provenonce Plans Pricing
  plan_count: 4
  slug: provenonce-dev-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 29
  name: Provenonce Rate Limits
  slug: provenonce-dev-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 25.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.97
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 65.0
    operational_transparency: 54.8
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
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Provenonce Authentication
  slug: provenonce-dev-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Provenonce Domain Security
  slug: provenonce-dev-domain-security
  summary_line: TLSv1.3
slug: provenonce-dev
tags:
- Company
- AI Agents
- Agent Identity
- Cryptography
- MCP
- Provenance
- Solana
website: https://provenonce.dev/
---
