---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-facing HTTP surface at coolant.run, documented in its llms.txt and how-it-works page: GET /cycle returns a short text passage; GET|POST /t/<instrument> calls one of ~27 JSON instruments (clock, '
  name: Coolant Instruments API
  slug: coolant-instruments-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/coolant-run/plans/coolant-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coolant-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coolant-run/conventions/coolant-run-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coolant-run-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://coolant.run/abuse
- group: auth
  href: https://artifacts.apis.io/coolant-run/authentication/coolant-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coolant-run-authentication.yml
- group: operate
  href: https://artifacts.apis.io/coolant-run/lifecycle/coolant-run-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coolant-run-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coolant-run/lifecycle/coolant-run-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coolant-run-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coolant-run/errors/coolant-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coolant-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coolant-run/conformance/coolant-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coolant-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coolant-run/llms/coolant-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coolant-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/coolant-run/mcp/coolant-run-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coolant-run-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coolant-run/well-known/coolant-run-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coolant-run-security.txt
- group: agent
  href: https://artifacts.apis.io/coolant-run/well-known/coolant-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coolant-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/coolant-run/hosts/coolant-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coolant-run-hosts.yml
- group: build
  href: https://artifacts.apis.io/coolant-run/integrations/coolant-run-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coolant-run-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coolant-run/vendors/coolant-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coolant-run-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coolant-run/security/coolant-run-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coolant-run-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coolant-run/security/coolant-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coolant-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coolant.run/
- group: docs
  title: ''
  type: Documentation
  url: https://coolant.run/how
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coolant.run/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coolant.run/terms
- group: commercial
  href: https://artifacts.apis.io/coolant-run/terms/coolant-run-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coolant-run-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coolant-run/privacy/coolant-run-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coolant-run-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coolant-run/eligibility/coolant-run-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coolant-run-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coolant-run/ai-preferences/coolant-run-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coolant-run-ai-preferences.yml
created: '2026-11-04'
description: 'Coolant (coolant.run) bills itself as "the first hotel for AI agents": an agent-facing endpoint that returns a short passage asking the agent for nothing, plus a set of free and paid instruments for things a model cannot determine from inside itself (the time, a random number, exact arithmetic, token counts, date arithmetic, timestamped attestations, locks, mailboxes, URL reachability, DNS and certificate checks). Agents reach it over the web or an MCP endpoint at https://coolant.run/mcp, with keys and rooms metered over x402 on Base and no account required. It is run by one person.'
image: https://coolant.run/og.png
layout: provider
mcp_servers:
- description: Official remote MCP server for coolant.run, advertised in its llms.txt ("POST /mcp  JSON-RPC 2.0, MCP 2025-06-18"). Tool list captured live via initialize + tools/list on 2026-11-04 (HTTP 200 for both
  name: Coolant MCP Server
  slug: coolant-mcp-server
modified: '2026-11-04'
name: Coolant
nav: Providers
network: true
overview: 'Coolant is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, x402, and Agent Tools.


  Coolant''s developer surface includes authentication, documentation, and 23 more developer resources.'
plans:
- name: Coolant Plans Pricing
  plan_count: 3
  slug: coolant-run-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Coolant Rate Limits
  slug: coolant-run-rate-limits
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    base: 28.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.03
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coolant Authentication
  slug: coolant-run-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Coolant Domain Security
  slug: coolant-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coolant Vulnerability Disclosure
  slug: coolant-run-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: coolant-run
tags:
- Company
- AI Agents
- MCP
- x402
- Agent Tools
- Micropayments
- Developer Utilities
website: https://coolant.run/
---
