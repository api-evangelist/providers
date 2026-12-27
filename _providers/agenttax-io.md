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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: AgentTax Agentic Access
  operation_count: 35
  slug: agenttax-io-agentic-access
  summary_line: 35 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Key lifecycle.
  name: AgentTax API Keys API
  slug: agenttax-io-api-keys-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Account creation, session management.
  name: AgentTax Auth API
  slug: agenttax-io-auth-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: FIFO/LIFO/Specific-ID trade tracking + wash-sale detection.
  name: AgentTax Capital Gains API
  slug: agenttax-io-capital-gains-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: API spec + machine-readable metadata.
  name: AgentTax Discovery API
  slug: agenttax-io-discovery-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Gain/loss exports (a draft for your own records, not an IRS form).
  name: AgentTax Export API
  slug: agenttax-io-export-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: AgentTax Network profiles + public directory.
  name: AgentTax Network API
  slug: agenttax-io-network-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Economic-nexus configuration + threshold monitoring.
  name: AgentTax Nexus API
  slug: agenttax-io-nexus-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Personalized post-signup onboarding guide.
  name: AgentTax Onboarding API
  slug: agenttax-io-onboarding-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: 'Partner integration surface — provisioning, usage, rev-share, inbound webhooks. Auth: `ptx_live_*` (provisioning key) or HMAC signature (webhook).'
  name: AgentTax Partners API
  slug: agenttax-io-partners-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Programmatic pricing contract.
  name: AgentTax Pricing API
  slug: agenttax-io-pricing-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Public state, local, and capital-gains rate tables.
  name: AgentTax Rates API
  slug: agenttax-io-rates-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Per-transaction sales tax calculation.
  name: AgentTax Tax Calculation API
  slug: agenttax-io-tax-calculation-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Read-only transaction history.
  name: AgentTax Transactions API
  slug: agenttax-io-transactions-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Tier-limit monitoring.
  name: AgentTax Usage API
  slug: agenttax-io-usage-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Cross-check rates submitted by external agents.
  name: AgentTax Verification API
  slug: agenttax-io-verification-api
- baseURL: https://www.agenttax.io
  baseurl_source: declared
  description: Wallet linkage for x402 auto-attribution.
  name: AgentTax Wallets API
  slug: agenttax-io-wallets-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/agenttax-io/agentic-access/agenttax-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agenttax-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agenttax-io/rate-limits/agenttax-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agenttax-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agenttax-io/plans/agenttax-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agenttax-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/rules/agenttax-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agenttax-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/json-ld/agenttax-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agenttax-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agenttax-io/vocabulary/agenttax-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agenttax-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agenttax-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/data-model/agenttax-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agenttax-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/conventions/agenttax-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agenttax-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/conventions/agenttax-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agenttax-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/agenttax-io/sandbox/agenttax-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agenttax-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/lifecycle/agenttax-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agenttax-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/errors/agenttax-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agenttax-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agenttax-io/conformance/agenttax-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenttax-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/agenttax-io/overlays/agenttax-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agenttax-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agenttax-io/llms/agenttax-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenttax-io-llms.txt
- group: build
  href: https://artifacts.apis.io/agenttax-io/mcp/agenttax-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agenttax-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agenttax-io/mcp/agenttax-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agenttax-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agenttax-io/well-known/agenttax-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agenttax-io-security.txt
- group: auth
  href: https://artifacts.apis.io/agenttax-io/well-known/agenttax-io-agenttax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agenttax-io-agenttax-security.txt
- group: agent
  href: https://artifacts.apis.io/agenttax-io/well-known/agenttax-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agenttax-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agenttax-io/hosts/agenttax-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agenttax-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agenttax-io/integrations/agenttax-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agenttax-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agenttax-io/vendors/agenttax-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agenttax-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agenttax-io/packages/agenttax-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agenttax-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agenttax-io/packages/agenttax-io-packages.yml
  title: ''
  type: Packages
  url: packages/agenttax-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.agenttax.io/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.agenttax.io/playground
- group: auth
  href: https://artifacts.apis.io/agenttax-io/authentication/agenttax-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agenttax-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agenttax-io/security/agenttax-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agenttax-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agenttax-io/security/agenttax-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenttax-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agenttax.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.agenttax.io/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.agenttax.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agenttax.io/blog/quickstart-tax-compliant-python-agents
- group: company
  title: ''
  type: Blog
  url: https://www.agenttax.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgentTax
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agenttax.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.agenttax.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agenttax.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agenttax.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.agenttax.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.agenttax.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.agenttax.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://www.agenttax.io/dpa
created: '2026-12-24'
description: 'AgentTax (Agentic Tax Solutions LLC) is a tax calculation API purpose-built for agentic commerce: AI agent and agent-to-agent transactions, including x402 and MCP payments. It calculates US sales tax, use tax, economic nexus and capital gains across the 50 states and DC with statute citations and confidence scores, offers API-key subscriptions or x402 USDC pay-per-call, and ships Python and Node SDKs plus an MCP server.'
image: https://www.agenttax.io/og-image.png
json_schemas:
- name: CalculateRequest
  property_count: 25
  slug: agenttax-io-calculate-request
- name: NetworkProfileRequest
  property_count: 7
  slug: agenttax-io-network-profile-request
- name: PartnerRevshareResponse
  property_count: 4
  slug: agenttax-io-partner-revshare-response
- name: PartnerUsageResponse
  property_count: 5
  slug: agenttax-io-partner-usage-response
- name: SignupRequest
  property_count: 12
  slug: agenttax-io-signup-request
- name: TradeRequest
  property_count: 17
  slug: agenttax-io-trade-request
jsonld:
- class_count: 40
  name: Agenttax Io Context
  property_count: 184
  slug: agenttax-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 15 tools listed.
  name: io.github.AgentTax/agenttax-mcp
  slug: io-github-agenttax-agenttax-mcp
modified: '2026-12-24'
name: AgentTax
nav: Providers
network: true
overview: 'AgentTax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including API Keys API, Auth API, Capital Gains API, and 13 more. Tagged areas include Company, Tax, Sales Tax, Capital Gains, and AI Agents.


  The AgentTax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentTax''s developer surface includes sandbox, authentication, API reference, documentation, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: AgentTax Plans Pricing
  plan_count: 6
  slug: agenttax-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: AgentTax Rate Limits
  slug: agenttax-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: AgentTax API Rules
  rule_count: 69
  severity_counts:
    error: 51
    hint: 0
    info: 8
    warn: 10
  slug: agenttax-io-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 19.5
      score: 42.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.08
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 57.6
    discoverability: 81.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 42.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: AgentTax Authentication
  slug: agenttax-io-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: AgentTax Domain Security
  slug: agenttax-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AgentTax Vulnerability Disclosure
  slug: agenttax-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: calculate-sales-tax
  slug: agenttax-io-calculate-sales-tax
  url: https://artifacts.apis.io/agenttax-io/skills/agenttax-io-calculate-sales-tax.md
- name: ingest-agent-transactions
  slug: agenttax-io-ingest-agent-transactions
  url: https://artifacts.apis.io/agenttax-io/skills/agenttax-io-ingest-agent-transactions.md
- name: track-capital-gains
  slug: agenttax-io-track-capital-gains
  url: https://artifacts.apis.io/agenttax-io/skills/agenttax-io-track-capital-gains.md
slug: agenttax-io
tags:
- Company
- Tax
- Sales Tax
- Capital Gains
- AI Agents
- Agentic Commerce
- x402
- MCP
- Payments
- Compliance
website: https://www.agenttax.io/
---
