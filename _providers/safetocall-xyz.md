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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: SafeToCall Agentic Access
  operation_count: 31
  slug: safetocall-xyz-agentic-access
  summary_line: 31 operations · 11 acting
api_count: 1
apis:
- description: Free remote MCP server (streamable HTTP, no account) exposing the read-only tool check_contract_before_send(chain_id, address); returns a condensed signed verdict, or the full answer when a check-pack
  name: SafeToCall MCP Server
  slug: safetocall-mcp
- description: A2A JSON-RPC endpoint (A2A 1.0 SendMessage or 0.3 message/send) that runs the same free, rate-limited contract check from a data part {chain_id, address} or a text naming a chain and one address.
  name: SafeToCall A2A Agent
  slug: safetocall-a2a
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Admin Sign Check API from SafeToCall, for admin sign check.
  name: SafeToCall Admin Sign Check API
  slug: safetocall-xyz-admin-sign-check-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Callsince API from SafeToCall, for callsince.
  name: SafeToCall Callsince API
  slug: safetocall-xyz-callsince-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Changed Since API from SafeToCall, for changed since.
  name: SafeToCall Changed Since API
  slug: safetocall-xyz-changed-since-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The contract check API from SafeToCall, for contract check.
  name: SafeToCall contract check API
  slug: safetocall-xyz-contract-check-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The contract risk API from SafeToCall, for contract risk.
  name: SafeToCall contract risk API
  slug: safetocall-xyz-contract-risk-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Free Tier API from SafeToCall, for free tier.
  name: SafeToCall Free Tier API
  slug: safetocall-xyz-free-tier-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Health API from SafeToCall, for health.
  name: SafeToCall Health API
  slug: safetocall-xyz-health-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The honeypot API from SafeToCall, for honeypot.
  name: SafeToCall Honeypot API
  slug: safetocall-xyz-honeypot-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Keys API from SafeToCall, for keys.
  name: SafeToCall Keys API
  slug: safetocall-xyz-keys-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Llms.txt API from SafeToCall, for llms.txt.
  name: SafeToCall Llms.txt API
  slug: safetocall-xyz-llms-txt-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Packs API from SafeToCall, for packs.
  name: SafeToCall Packs API
  slug: safetocall-xyz-packs-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The rug check API from SafeToCall, for rug check.
  name: SafeToCall rug check API
  slug: safetocall-xyz-rug-check-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Sample API from SafeToCall, for sample.
  name: SafeToCall Sample API
  slug: safetocall-xyz-sample-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Signer API from SafeToCall, for signer.
  name: SafeToCall Signer API
  slug: safetocall-xyz-signer-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Solana API from SafeToCall, for solana.
  name: SafeToCall Solana API
  slug: safetocall-xyz-solana-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The token risk API from SafeToCall, for token risk.
  name: SafeToCall token risk API
  slug: safetocall-xyz-token-risk-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The token security API from SafeToCall, for token security.
  name: SafeToCall token security API
  slug: safetocall-xyz-token-security-api
- baseURL: https://safetocall.xyz
  baseurl_source: declared
  description: The Verify API from SafeToCall, for verify.
  name: SafeToCall Verify API
  slug: safetocall-xyz-verify-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/safetocall-xyz/agentic-access/safetocall-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safetocall-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/safetocall-xyz/rate-limits/safetocall-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/safetocall-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/safetocall-xyz/plans/safetocall-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safetocall-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/rules/safetocall-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/safetocall-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/json-ld/safetocall-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/safetocall-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/vocabulary/safetocall-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/safetocall-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/safetocall-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/data-model/safetocall-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safetocall-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/safetocall-xyz/changelog/safetocall-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/safetocall-xyz-changelog.yml
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/conventions/safetocall-xyz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/safetocall-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/conventions/safetocall-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/safetocall-xyz-conventions.yml
- group: start
  href: https://artifacts.apis.io/safetocall-xyz/sandbox/safetocall-xyz-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/safetocall-xyz-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://safetocall.xyz/security-policy
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/lifecycle/safetocall-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/safetocall-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/errors/safetocall-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safetocall-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/safetocall-xyz/conformance/safetocall-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safetocall-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safetocall-xyz/llms/safetocall-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safetocall-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/safetocall-xyz/a2a/safetocall-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/safetocall-xyz-a2a.yml
- group: build
  href: https://artifacts.apis.io/safetocall-xyz/mcp/safetocall-xyz-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/safetocall-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/safetocall-xyz/mcp/safetocall-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/safetocall-xyz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/safetocall-xyz/well-known/safetocall-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/safetocall-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/safetocall-xyz/well-known/safetocall-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safetocall-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/safetocall-xyz/hosts/safetocall-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/safetocall-xyz-hosts.yml
- group: build
  href: https://artifacts.apis.io/safetocall-xyz/integrations/safetocall-xyz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/safetocall-xyz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/safetocall-xyz/vendors/safetocall-xyz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/safetocall-xyz-vendors.yml
- group: build
  href: https://artifacts.apis.io/safetocall-xyz/packages/safetocall-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/safetocall-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/safetocall-xyz/packages/safetocall-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/safetocall-xyz-packages.yml
- group: auth
  href: https://artifacts.apis.io/safetocall-xyz/authentication/safetocall-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safetocall-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/safetocall-xyz/security/safetocall-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safetocall-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/safetocall-xyz/security/safetocall-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safetocall-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safetocall.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://safetocall.xyz/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://safetocall.xyz/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://safetocall.xyz/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://safetocall.xyz/changelog
- group: operate
  title: ''
  type: Support
  url: https://safetocall.xyz/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safetocall.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safetocall.xyz/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://safetocall.xyz/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AvrahamAdvisory
- group: start
  title: ''
  type: SignUp
  url: https://safetocall.xyz/buy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://safetocall.xyz/privacy
created: '2026-12-23'
description: 'SafeToCall is a read-only, pre-transaction token and contract risk check for AI agents on EVM chains, operated by The Seam Sage (Shahar Avraham, Israel). Before a swap, approval or deposit an agent sends a chain id and one address and gets back a verdict word (no_flags_found, caution or stop), the reason, evidence links and a list of what was not checked: honeypot and rug pull signals for tokens (simulated buy/sell, taxes, owner powers, liquidity) and, for any contract, recent proxy upgrades, queued timelock changes and who can change it. It is served as a free remote MCP server, an A2A agent and a paid HTTP API settled per call in USDC over x402 or from card-bought check packs, with every answer signed (EIP-191) and verifiable. Not an audit.'
image: https://safetocall.xyz/logo.png
jsonld:
- class_count: 2
  name: Safetocall Xyz Context
  property_count: 6
  slug: safetocall-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at safetocall.xyz over streamable HTTP; 1 tool listed.
  name: SafeToCall MCP Server
  slug: safetocall
modified: '2026-12-23'
name: SafeToCall
nav: Providers
network: true
overview: 'SafeToCall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Admin Sign Check API, Callsince API, Changed Since API, and 17 more. Tagged areas include Company, Blockchain, Smart Contracts, Security, and Risk Management.


  The SafeToCall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SafeToCall''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, support, and 35 more developer resources.'
plans:
- name: SafeToCall Plans Pricing
  plan_count: 9
  slug: safetocall-xyz-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: SafeToCall Rate Limits
  slug: safetocall-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: SafeToCall API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 5
  slug: safetocall-xyz-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SafeToCall Authentication
  slug: safetocall-xyz-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: SafeToCall Domain Security
  slug: safetocall-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SafeToCall Vulnerability Disclosure
  slug: safetocall-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: safetocall-changed-since-approval
  slug: safetocall-xyz-changed-since-approval
  url: https://artifacts.apis.io/safetocall-xyz/skills/safetocall-xyz-changed-since-approval.md
- name: safetocall-check-before-send
  slug: safetocall-xyz-check-before-send
  url: https://artifacts.apis.io/safetocall-xyz/skills/safetocall-xyz-check-before-send.md
slug: safetocall-xyz
tags:
- Company
- Blockchain
- Smart Contracts
- Security
- Risk Management
- AI Agents
- MCP
- x402
- Web3
- Cryptocurrency
website: https://safetocall.xyz/
---
