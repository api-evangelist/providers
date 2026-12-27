---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 4
  name: ewchain.io Agentic Access
  operation_count: 89
  slug: ewchain-io-agentic-access
  summary_line: 89 operations · 14 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server giving AI assistants live, read-only access to Energy Web data through thin wrappers over the public API plus interactive views, with OAuth 2.1 sign-in (PKCE, client '
  name: ewchain.io MCP Server
  slug: ewchain-io-mcp-server
- baseURL: https://ewchain.io
  baseurl_source: declared
  description: API key and usage management (session cookie required).
  name: ewchain.io Account API
  slug: ewchain-io-account-api
- baseURL: https://ewchain.io
  baseurl_source: declared
  description: Email OTP login and session management.
  name: ewchain.io Auth API
  slug: ewchain-io-auth-api
- baseURL: https://ewchain.io
  baseurl_source: declared
  description: Public read-only data endpoints.
  name: ewchain.io Data API
  slug: ewchain-io-data-api
- baseURL: https://ewchain.io
  baseurl_source: declared
  description: Health probes and API discovery (unauthenticated).
  name: ewchain.io Health API
  slug: ewchain-io-health-api
- baseURL: https://ewchain.io
  baseurl_source: declared
  description: Model Context Protocol Streamable HTTP server.
  name: ewchain.io MCP API
  slug: ewchain-io-mcp-api
- baseURL: https://ewchain.io
  baseurl_source: declared
  description: OAuth 2.1 endpoints (DCR, authorize, token, introspect, revoke).
  name: ewchain.io OAuth API
  slug: ewchain-io-oauth-api
- baseURL: https://ewchain.io
  baseurl_source: declared
  description: 'Stable SAFc data service for auditors and platforms. Field names do not change within v1; schemaVersion 1.x only adds fields. A breaking change goes to v2 next to v1, and v1 stays at least 12 months. '
  name: ewchain.io SAFc v1 API
  slug: ewchain-io-safc-v1-api
artifact_total: 24
common:
- group: auth
  title: ''
  type: Security
  url: https://ewchain.io/vcc/safc-ocr-alpha/security
- group: agent
  href: https://artifacts.apis.io/ewchain-io/agentic-access/ewchain-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ewchain-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ewchain-io/rate-limits/ewchain-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ewchain-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ewchain-io/plans/ewchain-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ewchain-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ewchain-io/rules/ewchain-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ewchain-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ewchain-io/json-ld/ewchain-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ewchain-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ewchain-io/vocabulary/ewchain-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ewchain-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ewchain-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ewchain-io/data-model/ewchain-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ewchain-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ewchain-io/changelog/ewchain-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ewchain-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ewchain-io/conventions/ewchain-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ewchain-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ewchain-io/lifecycle/ewchain-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ewchain-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ewchain-io/lifecycle/ewchain-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ewchain-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ewchain-io/errors/ewchain-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ewchain-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ewchain-io/conformance/ewchain-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ewchain-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ewchain-io/overlays/ewchain-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ewchain-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ewchain-io/llms/ewchain-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ewchain-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ewchain-io/a2a/ewchain-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ewchain-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/ewchain-io/mcp/ewchain-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ewchain-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ewchain-io/mcp/ewchain-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ewchain-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ewchain-io/well-known/ewchain-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ewchain-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ewchain-io/hosts/ewchain-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ewchain-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ewchain-io/integrations/ewchain-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ewchain-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ewchain-io/vendors/ewchain-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ewchain-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ewchain-io/scopes/ewchain-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ewchain-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ewchain-io/authentication/ewchain-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ewchain-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ewchain-io/security/ewchain-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ewchain-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ewchain.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ewchain.io/
- group: docs
  title: ''
  type: APIReference
  url: https://ewchain.io/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ewchain.io/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.ewchain.io/about/roadmap
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ewchain.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://ewchain.io/privacy
created: '2026-12-25'
description: ewchain.io is an independent, community-run third-party dashboard for the Energy Web ecosystem. It connects on-chain data from Energy Web Chain (EWC), Energy Web X (EWX) and Ethereum into one view of EWT tokenomics, delegated and liquid staking (stEWT), Verified Compute Cloud (VCC) worker pools and rewards, SAFc, Katalist and Avelia registry data, liquidity and labeled wallets. It publishes a read-only JSON API with an OpenAPI 3.1 contract, a stable SAFc v1 data service for auditors, and a remote MCP server listed in the official MCP Registry, all behind a free account (API key or OAuth 2.1).
image: https://ewchain.io/og/home
json_schemas:
- name: SafcV1Claim
  property_count: 6
  slug: ewchain-io-safc-v1-claim
- name: SafcV1Meta
  property_count: 6
  slug: ewchain-io-safc-v1-meta
jsonld:
- class_count: 5
  name: Ewchain Io Context
  property_count: 37
  slug: ewchain-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ewchain.io requiring OAuth; 55 tools listed.
  name: ewchain.io MCP server
  slug: ewchain-io-mcp-server
- description: ''
  name: ewchain.io MCP Server
  slug: server-card-json
modified: '2026-12-25'
name: ewchain.io
nav: Providers
network: true
overview: 'ewchain.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Auth API, Data API, and 5 more. Tagged areas include Company, Energy, Blockchain, Web3, and Staking.


  The ewchain.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ewchain.io''s developer surface includes changelog, authentication, documentation, API reference, and 30 more developer resources.'
plans:
- name: ewchain.io Plans Pricing
  plan_count: 1
  slug: ewchain-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: ewchain.io Rate Limits
  slug: ewchain-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ewchain.io API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 4
  slug: ewchain-io-rules
scopes:
- name: ewchain.io Scopes
  scope_count: 1
  slug: ewchain-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.87
      facet: regulatory
      mean: 13.2
      score: 32.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.95
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 32.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ewchain.io Authentication
  slug: ewchain-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ewchain.io Domain Security
  slug: ewchain-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: delegated-staking
  slug: ewchain-io-delegated-staking
  url: https://artifacts.apis.io/ewchain-io/skills/ewchain-io-delegated-staking.md
- name: ewt-supply
  slug: ewchain-io-ewt-supply
  url: https://artifacts.apis.io/ewchain-io/skills/ewchain-io-ewt-supply.md
- name: liquid-staking
  slug: ewchain-io-liquid-staking
  url: https://artifacts.apis.io/ewchain-io/skills/ewchain-io-liquid-staking.md
- name: vcc-rewards
  slug: ewchain-io-vcc-rewards
  url: https://artifacts.apis.io/ewchain-io/skills/ewchain-io-vcc-rewards.md
slug: ewchain-io
tags:
- Company
- Energy
- Blockchain
- Web3
- Staking
- Tokenomics
- Sustainability
- MCP
- Open Data
website: https://ewchain.io/
---
