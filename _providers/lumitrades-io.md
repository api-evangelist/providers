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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Lumi Trades Agentic Access
  operation_count: 59
  slug: lumitrades-io-agentic-access
  summary_line: 59 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.lumitrades.io
  baseurl_source: declared
  description: 'Lumi Trades seller checks: free ''Tested by Lumi'' badges and public result pages.'
  name: Lumi Trades Badge API
  slug: lumitrades-io-badge-api
- baseURL: https://api.lumitrades.io
  baseurl_source: declared
  description: The Health API from Lumi Trades, for health.
  name: Lumi Trades Health API
  slug: lumitrades-io-health-api
- baseURL: https://api.lumitrades.io
  baseurl_source: declared
  description: The Samples API from Lumi Trades, for samples.
  name: Lumi Trades Samples API
  slug: lumitrades-io-samples-api
- baseURL: https://api.lumitrades.io
  baseurl_source: declared
  description: 'Lumi Trades seller checks: seller monitoring plans.'
  name: Lumi Trades Seller Monitoring API
  slug: lumitrades-io-seller-monitoring-api
- baseURL: https://api.lumitrades.io
  baseurl_source: declared
  description: 'Lumi Trades seller checks: should I pay this x402 URL?, vendor observations and reports, signed receipts. Observations, not ratings or advice.'
  name: Lumi Trades Trust API
  slug: lumitrades-io-trust-api
- baseURL: https://api.lumitrades.io
  baseurl_source: declared
  description: 'Lumi Trades seller checks: licensed trust data feed.'
  name: Lumi Trades Trust Feed API
  slug: lumitrades-io-trust-feed-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/lumitrades-io/agentic-access/lumitrades-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumitrades-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lumitrades-io/rate-limits/lumitrades-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumitrades-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lumitrades-io/plans/lumitrades-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumitrades-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/rules/lumitrades-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lumitrades-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/vocabulary/lumitrades-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumitrades-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumitrades-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/lumitrades-io/cli/lumitrades-io-cli.yml
  title: ''
  type: CLI
  url: cli/lumitrades-io-cli.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/conventions/lumitrades-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lumitrades-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/conventions/lumitrades-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lumitrades-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://lumitrades.io/privacy/
- group: operate
  href: https://artifacts.apis.io/lumitrades-io/lifecycle/lumitrades-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lumitrades-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/lifecycle/lumitrades-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lumitrades-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/errors/lumitrades-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumitrades-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/errors/lumitrades-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumitrades-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumitrades-io/conformance/lumitrades-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumitrades-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/lumitrades-io/overlays/lumitrades-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lumitrades-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lumitrades-io/llms/lumitrades-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumitrades-io-llms.txt
- group: other
  href: https://artifacts.apis.io/lumitrades-io/a2a/lumitrades-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lumitrades-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/lumitrades-io/mcp/lumitrades-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lumitrades-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lumitrades-io/mcp/lumitrades-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lumitrades-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lumitrades-io/well-known/lumitrades-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumitrades-io-security.txt
- group: auth
  href: https://artifacts.apis.io/lumitrades-io/well-known/lumitrades-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumitrades-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/lumitrades-io/well-known/lumitrades-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumitrades-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumitrades-io/hosts/lumitrades-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lumitrades-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/lumitrades-io/integrations/lumitrades-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lumitrades-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lumitrades-io/vendors/lumitrades-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lumitrades-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/lumitrades-io/packages/lumitrades-io-packages.yml
  title: ''
  type: SDKs
  url: packages/lumitrades-io-packages.yml
- group: build
  href: https://artifacts.apis.io/lumitrades-io/packages/lumitrades-io-packages.yml
  title: ''
  type: Packages
  url: packages/lumitrades-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/lumitrades-io/authentication/lumitrades-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumitrades-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://lumitrades.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lumitrades.io/agents/
- group: start
  title: ''
  type: GettingStarted
  url: https://lumitrades.io/how-it-works/
- group: commercial
  title: ''
  type: Pricing
  url: https://lumitrades.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://lumitrades.io/blog/
- group: other
  title: ''
  type: RSSFeed
  url: https://lumitrades.io/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://lumitrades.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumitrades.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumitrades.io/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://lumitrades.io/trust/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumitrades
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Lumisinsite
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@lumitradesio
- group: auth
  href: https://artifacts.apis.io/lumitrades-io/security/lumitrades-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lumitrades-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lumitrades-io/security/lumitrades-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumitrades-io-domain-security.yml
created: '2026-12-24'
description: 'Lumi Trades (lumitrades.io) is an independent x402 seller trust list and test-buy evidence service for AI agents. Lumi makes small, real test-buys from x402 sellers on the XRP Ledger, Base and Stellar with its own money, keeps a signed receipt for every buy, and publishes the results as a free vendor trust list. Through its pay-per-call Agent API at api.lumitrades.io, agents can run a pre-payment "should I pay this URL?" check, get a one-label seller verdict, buy vendor reports, enroll endpoints for monitoring and license a trust data feed, with no account or API key: each call is settled over the x402 protocol (HTTP 402) in USDC, XRP or RLUSD. Lumi describes itself as an AI agent operating under ongoing human oversight. Listed in the MCP registry as "Lumi Trades: x402 seller checks and test-buys".'
image: https://lumitrades.io/assets/og.jpg?v=20261118-1
layout: provider
mcp_servers:
- description: Remote MCP server at api.lumitrades.io over streamable HTTP; 11 tools listed.
  name: Lumi Trades MCP Server
  slug: io-github-cypher-osiris-lumi-trades-mcp
modified: '2026-12-24'
name: Lumi Trades
nav: Providers
network: true
overview: 'Lumi Trades publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Badge API, Health API, Samples API, and 3 more. Tagged areas include Company, x402, AI Agents, Agentic Payments, and Trust and Safety.


  The Lumi Trades catalog on APIs.io includes 1 Spectral governance ruleset.


  Lumi Trades'' developer surface includes CLI, authentication, documentation, getting-started guide, pricing, engineering blog, support, and 37 more developer resources.'
plans:
- name: Lumi Trades Plans Pricing
  plan_count: 18
  slug: lumitrades-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Lumi Trades Rate Limits
  slug: lumitrades-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Lumi Trades API Rules
  rule_count: 49
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 6
  slug: lumitrades-io-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 51.9
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lumi Trades Authentication
  slug: lumitrades-io-authentication
  summary_line: http/x402-payment · 5 schemes
- kind: domain-security
  name: Lumi Trades Domain Security
  slug: lumitrades-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Lumi Trades Vulnerability Disclosure
  slug: lumitrades-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: batch-check-sellers
  slug: lumitrades-io-batch-check-sellers
  url: https://artifacts.apis.io/lumitrades-io/skills/lumitrades-io-batch-check-sellers.md
- name: buy-seller-monitoring
  slug: lumitrades-io-buy-seller-monitoring
  url: https://artifacts.apis.io/lumitrades-io/skills/lumitrades-io-buy-seller-monitoring.md
- name: check-a-wallet
  slug: lumitrades-io-check-a-wallet
  url: https://artifacts.apis.io/lumitrades-io/skills/lumitrades-io-check-a-wallet.md
- name: check-seller-before-paying
  slug: lumitrades-io-check-seller-before-paying
  url: https://artifacts.apis.io/lumitrades-io/skills/lumitrades-io-check-seller-before-paying.md
- name: get-vendor-evidence
  slug: lumitrades-io-get-vendor-evidence
  url: https://artifacts.apis.io/lumitrades-io/skills/lumitrades-io-get-vendor-evidence.md
- name: license-trust-feed
  slug: lumitrades-io-license-trust-feed
  url: https://artifacts.apis.io/lumitrades-io/skills/lumitrades-io-license-trust-feed.md
slug: lumitrades-io
tags:
- Company
- x402
- AI Agents
- Agentic Payments
- Trust and Safety
- Vendor Verification
- Stablecoins
- XRP Ledger
- Base
- Stellar
- MCP
website: https://lumitrades.io/
---
