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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 2
  name: Fingerly Agentic Access
  operation_count: 54
  slug: fingerly-io-agentic-access
  summary_line: 54 operations · 37 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: A remote, read-only MCP server at mcp.fingerly.io that lets an AI tool such as Claude, ChatGPT, Codex or Cursor read a Fingerly organization's events, traffic, risk signals and AI agent visits after t
  name: Fingerly MCP Server
  slug: fingerly-mcp-server
- baseURL: https://api.fingerly.io
  baseurl_source: declared
  description: Called by the client SDKs with a public key. Most integrations never call these directly.
  name: Fingerly Client API
  slug: fingerly-io-client-api-api
- baseURL: https://api.fingerly.io
  baseurl_source: declared
  description: Manage SDK keys, proxy keys, webhook endpoints and risk weights with a management key.
  name: Fingerly Management API
  slug: fingerly-io-management-api-api
- baseURL: https://api.fingerly.io
  baseurl_source: declared
  description: Read identification events from your backend with a secret key.
  name: Fingerly Server API
  slug: fingerly-io-server-api-api
artifact_total: 24
asyncapis:
- description: ''
  name: Fingerly Io Webhooks
  slug: fingerly-io-webhooks
common:
- group: other
  title: ''
  type: DataResidency
  url: https://fingerly.io/platform/data-residency
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fingerly.io/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://docs.fingerly.io/docs/versioning
- group: agent
  href: https://artifacts.apis.io/fingerly-io/agentic-access/fingerly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fingerly-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fingerly-io/rate-limits/fingerly-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fingerly-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fingerly-io/plans/fingerly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fingerly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/rules/fingerly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fingerly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/json-ld/fingerly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fingerly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fingerly-io/vocabulary/fingerly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fingerly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fingerly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/asyncapi/fingerly-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fingerly-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/data-model/fingerly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fingerly-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fingerly-io/cli/fingerly-io-cli.yml
  title: ''
  type: CLI
  url: cli/fingerly-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/fingerly-io/changelog/fingerly-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fingerly-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/conventions/fingerly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fingerly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/conventions/fingerly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fingerly-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fingerly-io/sandbox/fingerly-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fingerly-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.fingerly.io/docs/security
- group: auth
  href: https://artifacts.apis.io/fingerly-io/scopes/fingerly-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fingerly-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.fingerly.io/docs/versioning
- group: design
  href: https://artifacts.apis.io/fingerly-io/lifecycle/fingerly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fingerly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/errors/fingerly-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fingerly-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/errors/fingerly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fingerly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fingerly-io/conformance/fingerly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fingerly-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/fingerly-io/overlays/fingerly-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fingerly-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fingerly-io/llms/fingerly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fingerly-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fingerly-io/mcp/fingerly-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fingerly-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fingerly-io/mcp/fingerly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fingerly-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fingerly-io/well-known/fingerly-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fingerly-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fingerly-io/well-known/fingerly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fingerly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fingerly-io/hosts/fingerly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fingerly-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fingerly-io/integrations/fingerly-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fingerly-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fingerly-io/vendors/fingerly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fingerly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fingerly-io/packages/fingerly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fingerly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fingerly-io/packages/fingerly-io-packages.yml
  title: ''
  type: Packages
  url: packages/fingerly-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fingerly-io/authentication/fingerly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fingerly-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fingerly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fingerly.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fingerly.io/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fingerly.io/docs/quick-start
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fingerly.io/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://fingerly.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fingerly.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://fingerly.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fingerly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fingerly.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fingerly-io
- group: build
  title: ''
  type: Postman
  url: https://docs.fingerly.io/reference/openapi
- group: operate
  title: ''
  type: Contact
  url: https://fingerly.io/contact
- group: company
  title: ''
  type: About
  url: https://fingerly.io/about
- group: auth
  href: https://artifacts.apis.io/fingerly-io/security/fingerly-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fingerly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fingerly-io/security/fingerly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fingerly-io-domain-security.yml
created: '2026-12-25'
description: Fingerly is a device fingerprinting and device intelligence API, a product of Badele LLC. It identifies the device behind every web and mobile app session and scores how suspicious it is, returning a stable visitor ID, a confidence value and an explainable suspect score built from signals for bots, AI agents, VPNs, proxies, Tor, device farms, emulators, rooted or jailbroken devices and browser tampering. Developers integrate with web, iOS, Android, React Native, Flutter and Lynx client SDKs, verify results server side with SDKs in eight languages, receive signed webhooks, manage keys and webhook endpoints through a management API, and can read their traffic from an AI tool through a remote read-only MCP server.
image: https://fingerly.io/og.jpg
json_schemas:
- name: IdentifyBackendOut
  property_count: 9
  slug: fingerly-io-identify-backend-out
- name: IdentifyIn
  property_count: 16
  slug: fingerly-io-identify-in
- name: IdentifyOut
  property_count: 11
  slug: fingerly-io-identify-out
- name: IngestIn
  property_count: 16
  slug: fingerly-io-ingest-in
- name: RiskWeightsPlatformOut
  property_count: 12
  slug: fingerly-io-risk-weights-platform-out
- name: SDKKeyOut
  property_count: 24
  slug: fingerly-io-sdkkey-out
jsonld:
- class_count: 79
  name: Fingerly Io Context
  property_count: 275
  slug: fingerly-io-context
layout: provider
mcp_servers:
- description: Remote, read-only MCP server that lets an AI tool read one Fingerly organization (events, traffic, signals, AI agent visits) after the user signs in with OAuth. Listed in the Claude connector director
  name: Fingerly MCP Server
  slug: fingerly-mcp-server
modified: '2026-12-25'
name: Fingerly
nav: Providers
network: true
overview: 'Fingerly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Client API, Management API, Server API, and 1 more. Tagged areas include Company, Device Fingerprinting, Fraud Prevention, Bot Detection, and Device Intelligence.


  The Fingerly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fingerly''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Fingerly Plans Pricing
  plan_count: 4
  slug: fingerly-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Fingerly Rate Limits
  slug: fingerly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Fingerly API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: fingerly-io-rules
scopes:
- name: Fingerly Scopes
  scope_count: 1
  slug: fingerly-io-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 75.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.6
      facet: regulatory
      mean: 15.1
      score: 52.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 66.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.74
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 84.3
    developer_ergonomics: 76.2
    discoverability: 85.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Fingerly Authentication
  slug: fingerly-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fingerly Domain Security
  slug: fingerly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fingerly Vulnerability Disclosure
  slug: fingerly-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: erase-visitor
  slug: fingerly-io-erase-visitor
  url: https://artifacts.apis.io/fingerly-io/skills/fingerly-io-erase-visitor.md
- name: manage-webhook-endpoints
  slug: fingerly-io-manage-webhook-endpoints
  url: https://artifacts.apis.io/fingerly-io/skills/fingerly-io-manage-webhook-endpoints.md
- name: verify-visitor-server-side
  slug: fingerly-io-verify-visitor-server-side
  url: https://artifacts.apis.io/fingerly-io/skills/fingerly-io-verify-visitor-server-side.md
slug: fingerly-io
tags:
- Company
- Device Fingerprinting
- Fraud Prevention
- Bot Detection
- Device Intelligence
- AI Agent Detection
- Risk Scoring
- MCP
website: https://fingerly.io/
---
