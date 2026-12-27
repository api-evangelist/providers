---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: FLINT Network Agentic Access
  operation_count: 27
  slug: flint-network-agentic-access
  summary_line: 27 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://flint.network
  baseurl_source: declared
  description: 'Issue, resolve, and update Agent Passports: hybrid-signed agent identity credentials with a separate mutable mandate.'
  name: FLINT Network Agent Passport API
  slug: flint-network-agent-passport-api
- baseURL: https://flint.network
  baseurl_source: declared
  description: 'Email OTP sign-in for agents: request and verify a one-time code, then use the returned bearer session token wherever a browser session cookie is accepted.'
  name: FLINT Network Agent Sessions API
  slug: flint-network-agent-sessions-api
- baseURL: https://flint.network
  baseurl_source: declared
  description: Submit transaction outcomes that seed Trust Graph reputation.
  name: FLINT Network Outcome Feedback API
  slug: flint-network-outcome-feedback-api
- baseURL: https://flint.network
  baseurl_source: declared
  description: 'Prepaid FLINT Scout scan credits: one x402 payment buys a block of scans that run without a per-call wallet signature.'
  name: FLINT Network Scout Credits API
  slug: flint-network-scout-credits-api
- baseURL: https://flint.network
  baseurl_source: declared
  description: Read partner-safe aggregate agent reputation and graph health.
  name: FLINT Network Trust Graph API
  slug: flint-network-trust-graph-api
- baseURL: https://flint.network
  baseurl_source: declared
  description: Issue and verify signed verification records.
  name: FLINT Network Verification Records API
  slug: flint-network-verification-records-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/flint-network/capabilities/flint-network-capability-edges.yml
  title: FLINT Network Business Capability Map
  type: CapabilityMap
  url: capabilities/flint-network-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flint-network/agentic-access/flint-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flint-network-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flint-network/rules/flint-network-rules.yml
  title: ''
  type: Spectral
  url: rules/flint-network-rules.yml
- group: design
  href: https://artifacts.apis.io/flint-network/json-ld/flint-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flint-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/flint-network/vocabulary/flint-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flint-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flint-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flint-network/data-model/flint-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flint-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/flint-network/errors/flint-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flint-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flint-network/conformance/flint-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flint-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flint-network/llms/flint-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flint-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/flint-network/mcp/flint-network-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flint-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flint-network/well-known/flint-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flint-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/flint-network/hosts/flint-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flint-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/flint-network/vendors/flint-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flint-network-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flint.network/terms
- group: start
  title: ''
  type: Sandbox
  url: https://flint.network/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flint.network/privacy
- group: auth
  href: https://artifacts.apis.io/flint-network/authentication/flint-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flint-network-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flint-network/security/flint-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flint-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flint.network/
- group: docs
  title: ''
  type: Documentation
  url: https://flint.network/spec
- group: start
  title: ''
  type: GettingStarted
  url: https://flint.network/academy
- group: start
  title: ''
  type: DemoRequest
  url: https://flint.network/
- group: other
  title: ''
  type: Social
  url: https://x.com/FLINTKYA
- group: other
  title: ''
  type: Social
  url: https://www.linkedin.com/company/flint-network/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://flint.network/openapi.json
  - status: null
    url: https://flint.network/mcp
  - status: null
    url: https://api.flint.network/openapi.json
  - status: null
    url: https://api.flint.network/mcp
  - status: 401
    url: https://book.flint.network/mcp
  - status: 200
    url: https://flint.network/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FLINT Network provides real‑time fraud protection and compliance infrastructure for AI agents. It distinguishes legitimate agents from fraudulent ones, signs evidence of transactions, and offers an Agent Transaction Authority platform. The service enables developers to integrate trustworthy AI interactions, monitor activity, and enforce compliance across autonomous systems, delivering secure, auditable, and scalable solutions for agentic commerce.
image: https://flint.network/og/flint-og-v2.jpg
json_schemas:
- name: AgentReputationResponse
  property_count: 2
  slug: flint-network-agent-reputation-response
- name: GraphHealthResponse
  property_count: 4
  slug: flint-network-graph-health-response
- name: OtpRequestRequest
  property_count: 1
  slug: flint-network-otp-request-request
- name: OtpRequestResponse
  property_count: 4
  slug: flint-network-otp-request-response
- name: OtpVerifyRequest
  property_count: 3
  slug: flint-network-otp-verify-request
- name: OtpVerifyResponse
  property_count: 4
  slug: flint-network-otp-verify-response
- name: OutcomeReportRequest
  property_count: 5
  slug: flint-network-outcome-report-request
- name: OutcomeReportResponse
  property_count: 3
  slug: flint-network-outcome-report-response
- name: OutcomeRequest
  property_count: 5
  slug: flint-network-outcome-request
- name: OutcomeResponse
  property_count: 6
  slug: flint-network-outcome-response
- name: PassportIssueRequest
  property_count: 3
  slug: flint-network-passport-issue-request
- name: PassportResponse
  property_count: 16
  slug: flint-network-passport-response
- name: ScoutCreditsBalanceResponse
  property_count: 5
  slug: flint-network-scout-credits-balance-response
- name: ScoutCreditsTopupIntentResponse
  property_count: 6
  slug: flint-network-scout-credits-topup-intent-response
- name: ScoutCreditsTopupIntentSettledResponse
  property_count: 6
  slug: flint-network-scout-credits-topup-intent-settled-response
- name: ScoutCreditsTopupResponse
  property_count: 5
  slug: flint-network-scout-credits-topup-response
- name: SessionRevokeResponse
  property_count: 1
  slug: flint-network-session-revoke-response
- name: TrustManifest
  property_count: 13
  slug: flint-network-trust-manifest
- name: X401VerifyResponse
  property_count: 11
  slug: flint-network-x401-verify-response
- name: X402ScanRequest
  property_count: 6
  slug: flint-network-x402-scan-request
- name: X402ScanResponse
  property_count: 18
  slug: flint-network-x402-scan-response
- name: X402VerifyResponse
  property_count: 15
  slug: flint-network-x402-verify-response
jsonld:
- class_count: 66
  name: Flint Network Context
  property_count: 205
  slug: flint-network-context
layout: provider
mcp_servers:
- description: Remote MCP server at flint.network.
  name: FLINT Network MCP Server
  slug: flint-network-mcp-yml
modified: '2026-11-08'
name: FLINT Network
nav: Providers
network: true
overview: 'FLINT Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agent Passport API, Agent Sessions API, Outcome Feedback API, and 3 more. Tagged areas include Artificial Intelligence, Fraud Prevention, Compliance, Agentic Commerce, and Real-Time.


  The FLINT Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FLINT Network''s developer surface includes sandbox, authentication, documentation, getting-started guide, and 21 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: FLINT Network API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: flint-network-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flint-network/flint-network-2026-12-08T205926.png
security:
- kind: authentication
  name: FLINT Network Authentication
  slug: flint-network-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: FLINT Network Domain Security
  slug: flint-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flint-network
tags:
- Artificial Intelligence
- Fraud Prevention
- Compliance
- Agentic Commerce
- Real-Time
website: https://flint.network/
---
