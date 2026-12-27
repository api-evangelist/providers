---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: GetKin Agentic Access
  operation_count: 8
  slug: getkin-io-agentic-access
  summary_line: 8 operations · 8 acting
api_count: 1
apis:
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Check Checkout API from GetKin, for check checkout.
  name: GetKin Check Checkout API
  slug: getkin-io-check-checkout-api
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Check Mcp Server API from GetKin, for check mcp server.
  name: GetKin Check Mcp Server API
  slug: getkin-io-check-mcp-server-api
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Check Page API from GetKin, for check page.
  name: GetKin Check Page API
  slug: getkin-io-check-page-api
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Check Payee API from GetKin, for check payee.
  name: GetKin Check Payee API
  slug: getkin-io-check-payee-api
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Check X402 Endpoint API from GetKin, for check x402 endpoint.
  name: GetKin Check X402 Endpoint API
  slug: getkin-io-check-x402-endpoint-api
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Report Missing API from GetKin, for report missing.
  name: GetKin Report Missing API
  slug: getkin-io-report-missing-api
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Scan Tool Definitions API from GetKin, for scan tool definitions.
  name: GetKin Scan Tool Definitions API
  slug: getkin-io-scan-tool-definitions-api
- baseURL: https://getkin-trust-check.getkin.workers.dev
  baseurl_source: declared
  description: The Verify Report API from GetKin, for verify report.
  name: GetKin Verify Report API
  slug: getkin-io-verify-report-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/getkin-io/mcp/getkin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getkin-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/getkin-io/integrations/getkin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getkin-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/getkin-io/agentic-access/getkin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getkin-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getkin-io/rate-limits/getkin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getkin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getkin-io/plans/getkin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getkin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getkin-io/rules/getkin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getkin-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/getkin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getkin-io/conventions/getkin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getkin-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getkin-io/security/getkin-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getkin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getkin-io/authentication/getkin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getkin-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/getkin-io/lifecycle/getkin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getkin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getkin-io/errors/getkin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getkin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getkin-io/conformance/getkin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getkin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getkin-io/llms/getkin-io-trust-check-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getkin-io-trust-check-llms.txt
- group: agent
  href: https://artifacts.apis.io/getkin-io/llms/getkin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getkin-io-llms.txt
- group: build
  href: https://artifacts.apis.io/getkin-io/mcp/getkin-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getkin-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/getkin-io/well-known/getkin-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getkin-io-security.txt
- group: agent
  href: https://artifacts.apis.io/getkin-io/well-known/getkin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getkin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getkin-io/hosts/getkin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getkin-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/getkin-io/vendors/getkin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getkin-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getkin-io/security/getkin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getkin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getkin-io/security/getkin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getkin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getkin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://getkin.io/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getkin.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getkin.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://getkin.io/contact/
- group: company
  title: ''
  type: About
  url: https://getkin.io/about/
created: '2026-12-25'
description: 'GetKin (GetKin LLC) builds the checks AI agents run before they trust something. Its product, Trust Check, is a passive pre-flight service offered as a remote MCP server and a REST API: it inspects an MCP server''s tool definitions for prompt injection, hidden Unicode, schema poisoning and shadowing, reads x402 payment challenges, wallets, web pages and online checkouts, and returns Ed25519-signed reports. Paid checks are priced per call in USDC on Base through x402 with no account or API key; Trust Check Monitor is a weekly subscription for MCP server operators.'
image: https://getkin.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at getkin-trust-check.getkin.workers.dev; 8 tools listed.
  name: GetKin Trust Check MCP server
  slug: getkin-trust-check
modified: '2026-12-25'
name: GetKin
nav: Providers
network: true
overview: 'GetKin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Check Checkout API, Check Mcp Server API, Check Page API, and 5 more. Tagged areas include Company, AI Agents, MCP, Security, and Trust.


  The GetKin catalog on APIs.io includes 1 Spectral governance ruleset.


  GetKin''s developer surface includes authentication, documentation, support, and 25 more developer resources.'
plans:
- name: GetKin Plans Pricing
  plan_count: 8
  slug: getkin-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: GetKin Rate Limits
  slug: getkin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: GetKin API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: getkin-io-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GetKin Authentication
  slug: getkin-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GetKin Domain Security
  slug: getkin-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: GetKin Vulnerability Disclosure
  slug: getkin-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: getkin-io-check-before-paying
  slug: getkin-io-check-before-paying
  url: https://artifacts.apis.io/getkin-io/skills/getkin-io-check-before-paying.md
- name: getkin-io-check-page
  slug: getkin-io-check-page
  url: https://artifacts.apis.io/getkin-io/skills/getkin-io-check-page.md
- name: getkin-io-vet-mcp-server
  slug: getkin-io-vet-mcp-server
  url: https://artifacts.apis.io/getkin-io/skills/getkin-io-vet-mcp-server.md
slug: getkin-io
tags:
- Company
- AI Agents
- MCP
- Security
- Trust
- x402
- Payments
- Prompt Injection
website: https://getkin.io/
---
