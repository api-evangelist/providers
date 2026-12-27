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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nodetrail Agentic Access
  operation_count: 13
  slug: nodetrail-io-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 2
apis:
- description: Keyless remote MCP server over Streamable HTTP exposing the Nodetrail scans as tools for AI agents; paid tools return an x402 v2 quote and are called again with a payment signature.
  name: Nodetrail MCP Server
  slug: mcp-server
- baseURL: https://nodetrail.io
  baseurl_source: declared
  description: The Feetrail API from Nodetrail, for feetrail.
  name: Nodetrail Feetrail API
  slug: nodetrail-io-feetrail-api
- baseURL: https://nodetrail.io
  baseurl_source: declared
  description: The payee API from Nodetrail, for payee.
  name: Nodetrail Payee API
  slug: nodetrail-io-payee-api
- baseURL: https://nodetrail.io
  baseurl_source: declared
  description: The solana API from Nodetrail, for solana.
  name: Nodetrail Solana API
  slug: nodetrail-io-solana-api
- baseURL: https://nodetrail.io
  baseurl_source: declared
  description: The X402 API from Nodetrail, for x402.
  name: Nodetrail X402 API
  slug: nodetrail-io-x402-api
artifact_total: 19
asyncapis:
- description: ''
  name: Nodetrail Io Webhooks
  slug: nodetrail-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nodetrail-io/agentic-access/nodetrail-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nodetrail-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nodetrail-io/rate-limits/nodetrail-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nodetrail-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nodetrail-io/plans/nodetrail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodetrail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/rules/nodetrail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nodetrail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/json-ld/nodetrail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nodetrail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nodetrail-io/vocabulary/nodetrail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nodetrail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nodetrail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/asyncapi/nodetrail-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nodetrail-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/data-model/nodetrail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nodetrail-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nodetrail-io/changelog/nodetrail-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nodetrail-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/conventions/nodetrail-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nodetrail-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/conventions/nodetrail-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nodetrail-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/lifecycle/nodetrail-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nodetrail-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/errors/nodetrail-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodetrail-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/errors/nodetrail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodetrail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nodetrail-io/conformance/nodetrail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nodetrail-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/nodetrail-io/overlays/nodetrail-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nodetrail-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nodetrail-io/llms/nodetrail-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodetrail-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nodetrail-io/mcp/nodetrail-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nodetrail-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/nodetrail-io/well-known/nodetrail-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nodetrail-io-security.txt
- group: agent
  href: https://artifacts.apis.io/nodetrail-io/well-known/nodetrail-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nodetrail-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nodetrail-io/hosts/nodetrail-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nodetrail-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nodetrail-io/integrations/nodetrail-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nodetrail-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nodetrail-io/vendors/nodetrail-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nodetrail-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nodetrail-io/packages/nodetrail-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nodetrail-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nodetrail-io/packages/nodetrail-io-packages.yml
  title: ''
  type: Packages
  url: packages/nodetrail-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://nodetrail.io/developers/examples/mcp-quickstart.mjs
- group: auth
  href: https://artifacts.apis.io/nodetrail-io/authentication/nodetrail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodetrail-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nodetrail-io/security/nodetrail-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nodetrail-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nodetrail-io/security/nodetrail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodetrail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nodetrail.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nodetrail.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://nodetrail.io/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://nodetrail.io/whats-new/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nodetrailio
- group: start
  title: ''
  type: Login
  url: https://nodetrail.io/signin/
- group: start
  title: ''
  type: SignUp
  url: https://nodetrail.io/signin/?mode=create
- group: commercial
  title: ''
  type: Pricing
  url: https://nodetrail.io/pricing/
- group: commercial
  title: ''
  type: Pricing
  url: https://nodetrail.io/plans/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nodetrail.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodetrail.io/terms/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodetrail.io/api-terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://nodetrail.io/status/
- group: auth
  title: ''
  type: TrustCenter
  url: https://nodetrail.io/trust/
- group: auth
  title: ''
  type: Security
  url: https://nodetrail.io/security/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nodetrail.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://nodetrail.io/refunds/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nodetrail.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://nodetrail.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://nodetrail.io/privacy/
created: '2026-12-25'
description: Nodetrail, operated by Nodetrail Labs LLC (an Alabama limited liability company), is on-chain token intelligence for traders and AI agents. It reads public chain data for a token or wallet and returns facts plus a Low, Elevated or High risk signal and a list of what it could not check. Its scan API is paid per call over the x402 v2 protocol in USDC on Base or Solana, or with a monthly API key plan, and the same scans are exposed as tools on a keyless remote MCP server.
image: https://nodetrail.io/assets/brand/og-2026-dark-1c.png?v=1cu-20261127
json_schemas:
- name: FeeTrail
  property_count: 12
  slug: nodetrail-io-fee-trail
jsonld:
- class_count: 2
  name: Nodetrail Io Context
  property_count: 18
  slug: nodetrail-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at nodetrail.io over streamable HTTP; 9 tools listed.
  name: Nodetrail MCP server
  slug: nodetrail-mcp-server
modified: '2026-12-25'
name: Nodetrail
nav: Providers
network: true
overview: 'Nodetrail publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feetrail API, Payee API, Solana API, and 2 more. Tagged areas include Company, Blockchain, Cryptocurrency, Token Scanning, and Wallets.


  The Nodetrail catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nodetrail''s developer surface includes changelog, getting-started guide, authentication, documentation, signup flow, pricing, support, and 43 more developer resources.'
plans:
- name: Nodetrail Plans Pricing
  plan_count: 17
  slug: nodetrail-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Nodetrail Rate Limits
  slug: nodetrail-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Nodetrail API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: nodetrail-io-rules
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 19.5
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nodetrail Authentication
  slug: nodetrail-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Nodetrail Domain Security
  slug: nodetrail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nodetrail Vulnerability Disclosure
  slug: nodetrail-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: nodetrail-io-payee-check-before-paying
  slug: nodetrail-io-payee-check-before-paying
  url: https://artifacts.apis.io/nodetrail-io/skills/nodetrail-io-payee-check-before-paying.md
- name: nodetrail-io-scan-token-before-trading
  slug: nodetrail-io-scan-token-before-trading
  url: https://artifacts.apis.io/nodetrail-io/skills/nodetrail-io-scan-token-before-trading.md
- name: nodetrail-io-trace-creator-fees
  slug: nodetrail-io-trace-creator-fees
  url: https://artifacts.apis.io/nodetrail-io/skills/nodetrail-io-trace-creator-fees.md
slug: nodetrail-io
tags:
- Company
- Blockchain
- Cryptocurrency
- Token Scanning
- Wallets
- Risk Management
- x402
- MCP
- AI Agents
- Solana
website: https://nodetrail.io/
---
