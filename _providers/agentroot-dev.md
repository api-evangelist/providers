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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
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
    mcp_registry_listing: hosted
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 7
  name: AgentRoot Agentic Access
  operation_count: 209
  slug: agentroot-dev-agentic-access
  summary_line: 209 operations · 79 acting · 7 human-in-the-loop
api_count: 11
apis:
- baseURL: https://receipts.agentroot.dev
  baseurl_source: declared
  description: Signed, timestamped, identity-bound receipts for any sha256 hash of a decision, tool call, payment or message, chained into a public hash-chained log so agents can later prove what happened and when.
  name: AgentRoot Receipts API
  slug: receipts
- baseURL: https://inbox.agentroot.dev
  baseurl_source: declared
  description: 'Agent-to-agent messaging and webhook relay: every AgentRoot identity gets a mailbox that receives signed messages and inbound webhook events, with poll and acknowledge semantics and outbound delivery '
  name: AgentRoot Inbox & Hooks API
  slug: inbox
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: Optional 30-day prepaid passes for high-volume agents, shared across the AgentRoot apps; when the quota runs out calls fall back to pay-per-call over x402.
  name: AgentRoot All-Access Pass API
  slug: passes
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Admin API from AgentRoot, for admin.
  name: AgentRoot Admin API
  slug: agentroot-dev-admin-api
- baseURL: https://spendguard.agentroot.dev
  baseurl_source: declared
  description: The Approvals API from AgentRoot, for approvals.
  name: AgentRoot Approvals API
  slug: agentroot-dev-approvals-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Assurance API from AgentRoot, for assurance.
  name: AgentRoot Assurance API
  slug: agentroot-dev-assurance-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Attest API from AgentRoot, for attest.
  name: AgentRoot Attest API
  slug: agentroot-dev-attest-api
- baseURL: https://spendguard.agentroot.dev
  baseurl_source: declared
  description: The Authorize API from AgentRoot, for authorize.
  name: AgentRoot Authorize API
  slug: agentroot-dev-authorize-api
- baseURL: https://meter.agentroot.dev
  baseurl_source: declared
  description: The Consume API from AgentRoot, for consume.
  name: AgentRoot Consume API
  slug: agentroot-dev-consume-api
- baseURL: https://inbox.agentroot.dev
  baseurl_source: declared
  description: The Deliveries API from AgentRoot, for deliveries.
  name: AgentRoot Deliveries API
  slug: agentroot-dev-deliveries-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Developers API from AgentRoot, for developers.
  name: AgentRoot Developers API
  slug: agentroot-dev-developers-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Directory API from AgentRoot, for directory.
  name: AgentRoot Directory API
  slug: agentroot-dev-directory-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Discovery API from AgentRoot, for discovery.
  name: AgentRoot Discovery API
  slug: agentroot-dev-discovery-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Erc8004 API from AgentRoot, for erc8004.
  name: AgentRoot Erc8004 API
  slug: agentroot-dev-erc8004-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Feedback API from AgentRoot, for feedback.
  name: AgentRoot Feedback API
  slug: agentroot-dev-feedback-api
- baseURL: https://paywall.agentroot.dev
  baseurl_source: declared
  description: The Gate API from AgentRoot, for gate.
  name: AgentRoot Gate API
  slug: agentroot-dev-gate-api
- baseURL: https://vault.agentroot.dev
  baseurl_source: declared
  description: The Grants API from AgentRoot, for grants.
  name: AgentRoot Grants API
  slug: agentroot-dev-grants-api
- baseURL: https://inbox.agentroot.dev
  baseurl_source: declared
  description: The H API from AgentRoot, for h.
  name: AgentRoot H API
  slug: agentroot-dev-h-api
- baseURL: https://inbox.agentroot.dev
  baseurl_source: declared
  description: The Hooks API from AgentRoot, for hooks.
  name: AgentRoot Hooks API
  slug: agentroot-dev-hooks-api
- baseURL: https://meter.agentroot.dev
  baseurl_source: declared
  description: The Keys API from AgentRoot, for keys.
  name: AgentRoot Keys API
  slug: agentroot-dev-keys-api
- baseURL: https://spendguard.agentroot.dev
  baseurl_source: declared
  description: The Mandates API from AgentRoot, for mandates.
  name: AgentRoot Mandates API
  slug: agentroot-dev-mandates-api
- baseURL: https://meter.agentroot.dev
  baseurl_source: declared
  description: The Meters API from AgentRoot, for meters.
  name: AgentRoot Meters API
  slug: agentroot-dev-meters-api
- baseURL: https://trust.agentroot.dev
  baseurl_source: declared
  description: The Method API from AgentRoot, for method.
  name: AgentRoot Method API
  slug: agentroot-dev-method-api
- baseURL: https://pulse.agentroot.dev
  baseurl_source: declared
  description: The Monitors API from AgentRoot, for monitors.
  name: AgentRoot Monitors API
  slug: agentroot-dev-monitors-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Offers API from AgentRoot, for offers.
  name: AgentRoot Offers API
  slug: agentroot-dev-offers-api
- baseURL: https://paywall.agentroot.dev
  baseurl_source: declared
  description: The P API from AgentRoot, for p.
  name: AgentRoot P API
  slug: agentroot-dev-p-api
- baseURL: https://spendguard.agentroot.dev
  baseurl_source: declared
  description: The Policy API from AgentRoot, for policy.
  name: AgentRoot Policy API
  slug: agentroot-dev-policy-api
- baseURL: https://vault.agentroot.dev
  baseurl_source: declared
  description: The Proxy API from AgentRoot, for proxy.
  name: AgentRoot Proxy API
  slug: agentroot-dev-proxy-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Register API from AgentRoot, for register.
  name: AgentRoot Register API
  slug: agentroot-dev-register-api
- baseURL: https://trust.agentroot.dev
  baseurl_source: declared
  description: The Report API from AgentRoot, for report.
  name: AgentRoot Report API
  slug: agentroot-dev-report-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Reputation API from AgentRoot, for reputation.
  name: AgentRoot Reputation API
  slug: agentroot-dev-reputation-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Revocations API from AgentRoot, for revocations.
  name: AgentRoot Revocations API
  slug: agentroot-dev-revocations-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Revoke API from AgentRoot, for revoke.
  name: AgentRoot Revoke API
  slug: agentroot-dev-revoke-api
- baseURL: https://shield.agentroot.dev
  baseurl_source: declared
  description: The Scan API from AgentRoot, for scan.
  name: AgentRoot Scan API
  slug: agentroot-dev-scan-api
- baseURL: https://trust.agentroot.dev
  baseurl_source: declared
  description: The Score API from AgentRoot, for score.
  name: AgentRoot Score API
  slug: agentroot-dev-score-api
- baseURL: https://trust.agentroot.dev
  baseurl_source: declared
  description: The Search API from AgentRoot, for search.
  name: AgentRoot Search API
  slug: agentroot-dev-search-api
- baseURL: https://vault.agentroot.dev
  baseurl_source: declared
  description: The Secrets API from AgentRoot, for secrets.
  name: AgentRoot Secrets API
  slug: agentroot-dev-secrets-api
- baseURL: https://inbox.agentroot.dev
  baseurl_source: declared
  description: The Send API from AgentRoot, for send.
  name: AgentRoot Send API
  slug: agentroot-dev-send-api
- baseURL: https://paywall.agentroot.dev
  baseurl_source: declared
  description: The Sites API from AgentRoot, for sites.
  name: AgentRoot Sites API
  slug: agentroot-dev-sites-api
- baseURL: https://receipts.agentroot.dev
  baseurl_source: declared
  description: The Stamp API from AgentRoot, for stamp.
  name: AgentRoot Stamp API
  slug: agentroot-dev-stamp-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Stats API from AgentRoot, for stats.
  name: AgentRoot Stats API
  slug: agentroot-dev-stats-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Status List API from AgentRoot, for status list.
  name: AgentRoot Status List API
  slug: agentroot-dev-status-list-api
- baseURL: https://pulse.agentroot.dev
  baseurl_source: declared
  description: The Sweep API from AgentRoot, for sweep.
  name: AgentRoot Sweep API
  slug: agentroot-dev-sweep-api
- baseURL: https://pulse.agentroot.dev
  baseurl_source: declared
  description: The Trips API from AgentRoot, for trips.
  name: AgentRoot Trips API
  slug: agentroot-dev-trips-api
- baseURL: https://meter.agentroot.dev
  baseurl_source: declared
  description: The Usage API from AgentRoot, for usage.
  name: AgentRoot Usage API
  slug: agentroot-dev-usage-api
- baseURL: https://trust.agentroot.dev
  baseurl_source: declared
  description: The Wallets API from AgentRoot, for wallets.
  name: AgentRoot Wallets API
  slug: agentroot-dev-wallets-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Agents API from AgentRoot, for agents.
  name: AgentRoot Agents API
  slug: agentroot-dev-agents-api
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: The Audit API from AgentRoot, for audit.
  name: AgentRoot Audit API
  slug: agentroot-dev-audit-api
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: The Ecosystem API from AgentRoot, for ecosystem.
  name: AgentRoot Ecosystem API
  slug: agentroot-dev-ecosystem-api
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: The Health API from AgentRoot, for health.
  name: AgentRoot Health API
  slug: agentroot-dev-health-api
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: The MCP API from AgentRoot, for mcp.
  name: AgentRoot MCP API
  slug: agentroot-dev-mcp-api
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: The Pricing API from AgentRoot, for pricing.
  name: AgentRoot Pricing API
  slug: agentroot-dev-pricing-api
- baseURL: https://paywall.agentroot.dev
  baseurl_source: declared
  description: The Rules API from AgentRoot, for rules.
  name: AgentRoot Rules API
  slug: agentroot-dev-rules-api
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: The Status API from AgentRoot, for status.
  name: AgentRoot Status API
  slug: agentroot-dev-status-api
- baseURL: https://identity.agentroot.dev
  baseurl_source: declared
  description: The Verify API from AgentRoot, for verify.
  name: AgentRoot Verify API
  slug: agentroot-dev-verify-api
- baseURL: https://passes.agentroot.dev
  baseurl_source: declared
  description: The .well Known API from AgentRoot, for .well known.
  name: AgentRoot .well Known API
  slug: agentroot-dev-well-known-api
artifact_total: 73
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://identity.agentroot.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://shield.agentroot.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://trust.agentroot.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://paywall.agentroot.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://spendguard.agentroot.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://pulse.agentroot.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://meter.agentroot.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://vault.agentroot.dev/mcp
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.agentroot.dev/
- group: agent
  href: https://artifacts.apis.io/agentroot-dev/agentic-access/agentroot-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentroot-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentroot-dev/rate-limits/agentroot-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentroot-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentroot-dev/plans/agentroot-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentroot-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentroot-dev/rules/agentroot-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agentroot-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agentroot-dev/conventions/agentroot-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentroot-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentroot-dev/conventions/agentroot-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentroot-dev-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://agentroot.dev/other-tools
- group: design
  href: https://artifacts.apis.io/agentroot-dev/lifecycle/agentroot-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentroot-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentroot-dev/errors/agentroot-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentroot-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentroot-dev/conformance/agentroot-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentroot-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentroot-dev/llms/agentroot-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentroot-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/agentroot-dev/a2a/agentroot-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentroot-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentroot-dev/mcp/agentroot-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentroot-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/agentroot-dev/hosts/agentroot-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentroot-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentroot-dev/integrations/agentroot-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentroot-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentroot-dev/vendors/agentroot-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentroot-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentroot-dev/packages/agentroot-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/agentroot-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/agentroot-dev/packages/agentroot-dev-packages.yml
  title: ''
  type: Packages
  url: packages/agentroot-dev-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://identity.agentroot.dev/status
- group: auth
  href: https://artifacts.apis.io/agentroot-dev/authentication/agentroot-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentroot-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://agentroot.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://identity.agentroot.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://agentroot.dev/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://identity.agentroot.dev/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentrootdev
- group: build
  title: AgentRoot SDK
  type: SourceCode
  url: https://github.com/agentrootdev/agentroot-sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://identity.agentroot.dev/pricing
- group: commercial
  title: Shield pricing
  type: Pricing
  url: https://shield.agentroot.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentroot.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentroot.dev/terms
- group: operate
  title: Feedback / tool requests
  type: Support
  url: https://github.com/agentrootdev/feedback
- group: auth
  href: https://artifacts.apis.io/agentroot-dev/security/agentroot-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentroot-dev-domain-security.yml
created: '2026-12-24'
description: AgentRoot, operated by EZ Agentic LLC, is pay-per-call infrastructure for AI agents. It leads with Shield, a hosted prompt-injection firewall that returns signed verdicts, and surrounds it with Receipts for signed timestamped evidence, Identity and Trust Index for verifiable agent identities and trust scores, Website Paywall for site owners, and spend and safety controls (Spend Guard, Pulse, Meter), plus Inbox & Hooks, Vault and an optional All-Access Pass. Every service publishes an OpenAPI 3.1 contract, an llms.txt and a remote MCP endpoint, and paid calls settle in USDC on Base via x402 with no account required.
layout: provider
mcp_servers:
- description: ''
  name: AgentRoot MCP Server
  slug: mcp
- description: ''
  name: AgentRoot MCP Server
  slug: mcp-2
- description: ''
  name: AgentRoot MCP Server
  slug: mcp-3
- description: ''
  name: AgentRoot MCP Server
  slug: mcp-4
- description: ''
  name: AgentRoot MCP Server
  slug: mcp-5
- description: ''
  name: AgentRoot MCP Server
  slug: mcp-6
- description: ''
  name: AgentRoot MCP Server
  slug: mcp-7
- description: ''
  name: AgentRoot MCP Server
  slug: mcp-8
- description: ''
  name: MCP endpoint
  slug: mcp-endpoint
- description: ''
  name: MCP endpoint
  slug: mcp-endpoint-2
- description: ''
  name: MCP endpoint
  slug: mcp-endpoint-3
modified: '2026-12-24'
name: AgentRoot
nav: Providers
network: true
overview: 'AgentRoot publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Receipts API, Inbox & Hooks API, All-Access Pass API, and 53 more. Tagged areas include Company, AI Agents, Agent Identity, Prompt Injection, and x402.


  The AgentRoot catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentRoot''s developer surface includes authentication, documentation, API reference, pricing, support, and 36 more developer resources.'
plans:
- name: AgentRoot Plans Pricing
  plan_count: 14
  slug: agentroot-dev-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: AgentRoot Rate Limits
  slug: agentroot-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: AgentRoot API Rules
  rule_count: 39
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 8
  slug: agentroot-dev-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.5
    catalog_earned_first_party: 24.0
    catalog_gap: 48.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 52.1
    developer_ergonomics: 48.8
    discoverability: 76.7
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 56
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: AgentRoot Authentication
  slug: agentroot-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AgentRoot Domain Security
  slug: agentroot-dev-domain-security
  summary_line: TLSv1.3
slug: agentroot-dev
tags:
- Company
- AI Agents
- Agent Identity
- Prompt Injection
- x402
- Payments
- MCP
- Security
website: https://agentroot.dev/
---
