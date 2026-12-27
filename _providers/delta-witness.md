---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://delta-witness-api.ruphussten.workers.dev
  baseurl_source: spec
  description: The browser verification API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for browser verification.
  name: DELTA Witness — Trust Layer for Autonomous Actions browser verification API
  slug: delta-witness-browser-verification-api
- baseURL: https://delta-witness-partner-gateway.ruphussten.workers.dev
  baseurl_source: declared
  description: The Capture API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for capture.
  name: DELTA Witness — Trust Layer for Autonomous Actions Capture API
  slug: delta-witness-capture-api
- baseURL: https://delta-witness-api.ruphussten.workers.dev
  baseurl_source: spec
  conformant_ops: 0
  description: The Demo API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for demo.
  name: DELTA Witness — Trust Layer for Autonomous Actions Demo API
  slug: delta-witness-demo-api
- baseURL: https://delta-witness-api.ruphussten.workers.dev
  baseurl_source: spec
  description: The guarded-action-pilot API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for guarded-action-pilot.
  name: DELTA Witness — Trust Layer for Autonomous Actions Guarded Action Pilot API
  slug: delta-witness-guarded-action-pilot-api
- baseURL: https://delta-witness-partner-gateway.ruphussten.workers.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for health.
  name: DELTA Witness — Trust Layer for Autonomous Actions Health API
  slug: delta-witness-health-api
- baseURL: https://delta-witness-partner-gateway.ruphussten.workers.dev
  baseurl_source: declared
  description: The Preflight API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for preflight.
  name: DELTA Witness — Trust Layer for Autonomous Actions Preflight API
  slug: delta-witness-preflight-api
- baseURL: https://delta-witness-api.ruphussten.workers.dev
  baseurl_source: spec
  description: The preflight autonomous action API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for preflight autonomous action.
  name: DELTA Witness — Trust Layer for Autonomous Actions preflight autonomous action API
  slug: delta-witness-preflight-autonomous-action-api
- baseURL: https://delta-witness-api.ruphussten.workers.dev
  baseurl_source: spec
  conformant_ops: 0
  description: The Proofs API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for proofs.
  name: DELTA Witness — Trust Layer for Autonomous Actions Proofs API
  slug: delta-witness-proofs-api
- baseURL: https://delta-witness-api.ruphussten.workers.dev
  baseurl_source: spec
  conformant_ops: 0
  description: The Quote API from DELTA Witness — Trust Layer for Autonomous Actions — 1 operation(s) for quote.
  name: DELTA Witness — Trust Layer for Autonomous Actions Quote API
  slug: delta-witness-quote-api
- baseURL: https://delta-witness-partner-gateway.ruphussten.workers.dev
  baseurl_source: declared
  description: The Watch API from DELTA Witness — Trust Layer for Autonomous Actions — 2 operation(s) for watch.
  name: DELTA Witness — Trust Layer for Autonomous Actions Watch API
  slug: delta-witness-watch-api
artifact_total: 19
common:
- group: agent
  title: ''
  type: AgentSkill
  url: https://delta-witness-api.ruphussten.workers.dev/SKILL.md
- group: company
  title: ''
  type: Website
  url: https://delta-witness-api.ruphussten.workers.dev
- group: auth
  href: https://artifacts.apis.io/delta-witness/security/delta-witness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delta-witness-domain-security.yml
- group: build
  href: https://artifacts.apis.io/delta-witness/packages/delta-witness-packages.yml
  title: ''
  type: SDKs
  url: packages/delta-witness-packages.yml
- group: build
  href: https://artifacts.apis.io/delta-witness/packages/delta-witness-packages.yml
  title: ''
  type: Packages
  url: packages/delta-witness-packages.yml
- group: agent
  href: https://artifacts.apis.io/delta-witness/mcp/delta-witness-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/delta-witness-mcp.yml
- group: build
  href: https://artifacts.apis.io/delta-witness/mcp/delta-witness-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/delta-witness-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/delta-witness/a2a/delta-witness-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/delta-witness-a2a.yml
- group: agent
  href: https://artifacts.apis.io/delta-witness/well-known/delta-witness-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delta-witness-well-known.yml
- group: other
  href: https://artifacts.apis.io/delta-witness/overlays/delta-witness-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/delta-witness-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/delta-witness/conformance/delta-witness-conformance.yml
  title: ''
  type: Conformance
  url: conformance/delta-witness-conformance.yml
- group: design
  href: https://artifacts.apis.io/delta-witness/errors/delta-witness-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/delta-witness-problem-types.yml
- group: design
  href: https://artifacts.apis.io/delta-witness/lifecycle/delta-witness-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/delta-witness-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/delta-witness/authentication/delta-witness-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delta-witness-authentication.yml
- group: design
  href: https://artifacts.apis.io/delta-witness/conventions/delta-witness-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delta-witness-conventions.yml
- group: design
  href: https://artifacts.apis.io/delta-witness/conventions/delta-witness-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/delta-witness-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/delta-witness/plans/delta-witness-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delta-witness-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/delta-witness/rate-limits/delta-witness-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/delta-witness-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/delta-witness/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/15998194110/delta-witness
created: '2026-09-11'
description: Machine-verifiable capture and preflight verification of public web sources. Returns timestamped content hashes plus a public verifier, keeping raw capture artifacts private. Access is payment-gated via the x402 v2 protocol using USDC on Base mainnet. Proves observation and change, not truth.
layout: provider
mcp_servers:
- description: First-party MCP server exposing the paid DELTA Witness Capture and Guard (preflight) tools for public-source observation before autonomous actions.
  name: DELTA Witness MCP
  slug: delta-witness-mcp
modified: '2026-09-11'
name: DELTA Witness — Trust Layer for Autonomous Actions
nav: Providers
network: true
overview: 'DELTA Witness — Trust Layer for Autonomous Actions publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including browser verification API, Capture API, Demo API, and 7 more. Tagged areas include Web Verification, Proof of Observation, Page State Monitoring, Content Hashing, and Agent Guardrails.


  The DELTA Witness — Trust Layer for Autonomous Actions catalog on APIs.io includes 1 Spectral governance ruleset.


  DELTA Witness — Trust Layer for Autonomous Actions'' developer surface includes authentication and 19 more developer resources.'
plans:
- name: DELTA Witness — Trust Layer for Autonomous Actions Plans Pricing
  plan_count: 3
  slug: delta-witness-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: DELTA Witness — Trust Layer for Autonomous Actions Rate Limits
  slug: delta-witness-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: DELTA Witness — Trust Layer for Autonomous Actions API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: delta-witness-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 46.5
    catalog_earned_first_party: 12.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 54.2
    developer_ergonomics: 38.8
    discoverability: 60.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 70.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/delta-witness/delta-witness-2026-10-11T103646.png
security:
- kind: authentication
  name: DELTA Witness — Trust Layer for Autonomous Actions Authentication
  slug: delta-witness-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DELTA Witness — Trust Layer for Autonomous Actions Domain Security
  slug: delta-witness-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: delta-witness-guarded-action-pilot
  slug: delta-witness-guarded-action-pilot
  url: https://artifacts.apis.io/delta-witness/skills/delta-witness-guarded-action-pilot.md
- name: delta-witness-preflight-guard
  slug: delta-witness-preflight-guard
  url: https://artifacts.apis.io/delta-witness/skills/delta-witness-preflight-guard.md
- name: delta-witness
  slug: delta-witness-skill
  url: https://artifacts.apis.io/delta-witness/skills/delta-witness-skill.md
slug: delta-witness
tags:
- Web Verification
- Proof of Observation
- Page State Monitoring
- Content Hashing
- Agent Guardrails
- Preflight Checks
- x402 Payments
- Pay-per-use
- Base Usdc
- Autonomous Agents
- MCP
- A2A
- Agent Skills
- Trust and Safety
website: https://delta-witness-api.ruphussten.workers.dev
---
