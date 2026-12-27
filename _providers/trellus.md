---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trellus Agentic Access
  operation_count: 6
  slug: trellus-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: 'Server-side Call Center API for contact imports: resolve the team connection on vcc.trellus.ai, read and replace the flat contact schema, manage upload templates, request a presigned CSV upload and qu'
  name: Trellus Calling Lists API
  slug: trellus-calling-lists-api
- description: Hosted remote MCP server (Streamable HTTP, OAuth with PKCE and dynamic client registration) exposing read-only reporting tools over Trellus call data for Claude, ChatGPT, Cursor and Codex.
  name: Trellus MCP
  slug: trellus-mcp
- description: 'Embeddable browser dialer: the headless @trellusrelease/dialer-sdk, optional dialer-ui controls and a hosted dialer iframe, with short-lived rep sessions minted server-side via POST /v1/dialer-sdk/aut'
  name: Trellus Dialer SDK
  slug: trellus-dialer-sdk
- baseURL: https://rpt-2.trellus.ai
  baseurl_source: declared
  description: The Bootstrap API from Trellus, for bootstrap.
  name: Trellus Bootstrap API
  slug: trellus-bootstrap-api
- baseURL: https://rpt-2.trellus.ai
  baseurl_source: declared
  description: The Get Audio Links API from Trellus, for get audio links.
  name: Trellus Get Audio Links API
  slug: trellus-get-audio-links-api
- baseURL: https://rpt-2.trellus.ai
  baseurl_source: declared
  description: The Metric Details V7 API from Trellus, for metric details v7.
  name: Trellus Metric Details V7 API
  slug: trellus-metric-details-v7-api
- baseURL: https://rpt-2.trellus.ai
  baseurl_source: declared
  description: The Session API from Trellus, for session.
  name: Trellus Session API
  slug: trellus-session-api
- baseURL: https://rpt-2.trellus.ai
  baseurl_source: declared
  description: The Session List V6 API from Trellus, for session list v6.
  name: Trellus Session List V6 API
  slug: trellus-session-list-v6-api
- baseURL: https://rpt-2.trellus.ai
  baseurl_source: declared
  description: The Visible API from Trellus, for visible.
  name: Trellus Visible API
  slug: trellus-visible-api
artifact_total: 29
asyncapis:
- description: ''
  name: Trellus Webhooks
  slug: trellus-webhooks
common:
- group: start
  title: ''
  type: SignUp
  url: https://www.trellus.ai/post/register-numbers-free-caller
- group: agent
  href: https://artifacts.apis.io/trellus/agentic-access/trellus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trellus-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trellus/rate-limits/trellus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trellus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trellus/plans/trellus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trellus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trellus/rules/trellus-rules.yml
  title: ''
  type: Spectral
  url: rules/trellus-rules.yml
- group: design
  href: https://artifacts.apis.io/trellus/json-ld/trellus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trellus-context.jsonld
- group: design
  href: https://artifacts.apis.io/trellus/vocabulary/trellus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trellus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trellus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trellus/asyncapi/trellus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trellus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trellus/data-model/trellus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trellus-data-model.yml
- group: design
  href: https://artifacts.apis.io/trellus/components/trellus-components.yml
  title: ''
  type: Components
  url: components/trellus-components.yml
- group: design
  href: https://artifacts.apis.io/trellus/conventions/trellus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trellus-conventions.yml
- group: start
  href: https://artifacts.apis.io/trellus/sandbox/trellus-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trellus-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.trellus.ai/security
- group: auth
  href: https://artifacts.apis.io/trellus/authentication/trellus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trellus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trellus/scopes/trellus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trellus-scopes.yml
- group: operate
  href: https://artifacts.apis.io/trellus/lifecycle/trellus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trellus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trellus/lifecycle/trellus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trellus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trellus/errors/trellus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trellus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trellus/conformance/trellus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trellus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trellus/llms/trellus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trellus-llms.txt
- group: build
  href: https://artifacts.apis.io/trellus/mcp/trellus-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trellus-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trellus/mcp/trellus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trellus-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trellus/well-known/trellus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trellus-security.txt
- group: auth
  href: https://artifacts.apis.io/trellus/well-known/trellus-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trellus-app-security.txt
- group: agent
  href: https://artifacts.apis.io/trellus/well-known/trellus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trellus-well-known.yml
- group: other
  href: https://artifacts.apis.io/trellus/hosts/trellus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trellus-hosts.yml
- group: build
  href: https://artifacts.apis.io/trellus/integrations/trellus-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trellus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trellus/vendors/trellus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trellus-vendors.yml
- group: build
  href: https://artifacts.apis.io/trellus/packages/trellus-packages.yml
  title: ''
  type: SDKs
  url: packages/trellus-packages.yml
- group: build
  href: https://artifacts.apis.io/trellus/packages/trellus-packages.yml
  title: ''
  type: Packages
  url: packages/trellus-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.trellus.ai/security
- group: auth
  href: https://artifacts.apis.io/trellus/security/trellus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trellus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trellus/security/trellus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trellus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trellus/security/trellus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trellus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trellus.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.trellus.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.trellus.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.trellus.ai/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trellus.ai/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.trellus.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.trellus.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trellus.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trellus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trellus.ai/privacy-statement
- group: build
  title: ''
  type: Integrations
  url: https://www.trellus.ai/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://www.trellus.ai/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.trellus.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.trellus.ai/privacy-statement
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trellus.ai/privacy-statement
created: '2026-12-24'
description: 'Trellus (Y Combinator-backed) is an AI sales dialer for outbound teams: power and parallel dialing from CRMs, sales engagement platforms, Google Sheets and Clay, spam remediation and local presence, live AI call coaching, AI roleplay practice, a virtual Salesfloor and a Call Center product. For developers it publishes a Call Data API for reading call activity, transcripts, recordings and reporting totals, a Calling Lists API for CSV contact imports, client webhooks for call lifecycle events, an embeddable Dialer SDK and hosted dialer iframe, and a hosted remote MCP server with OAuth for AI assistants.'
image: https://www.trellus.ai/social/trellus-home-v3.png
json_schemas:
- name: CallAudioLinks
  property_count: 3
  slug: trellus-call-audio-links
- name: CallDetail
  property_count: 8
  slug: trellus-call-detail
- name: MetricRequest
  property_count: 6
  slug: trellus-metric-request
- name: Rows
  property_count: 0
  slug: trellus-rows
- name: SessionListRequest
  property_count: 6
  slug: trellus-session-list-request
jsonld:
- class_count: 6
  name: Trellus Context
  property_count: 27
  slug: trellus-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trellus.ai over streamable HTTP requiring OAuth; 4 tools listed.
  name: Trellus MCP
  slug: trellus-mcp
modified: '2026-12-24'
name: Trellus
nav: Providers
network: true
overview: 'Trellus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Bootstrap API, Get Audio Links API, Metric Details V7 API, and 6 more. Tagged areas include Company, Sales, Sales Dialer, Telephony, and Call Analytics.


  The Trellus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trellus'' developer surface includes signup flow, sandbox, authentication, documentation, API reference, getting-started guide, support, and 43 more developer resources.'
plans:
- name: Trellus Plans Pricing
  plan_count: 3
  slug: trellus-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 6
  name: Trellus Rate Limits
  slug: trellus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Trellus API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: trellus-rules
scopes:
- name: Trellus Scopes
  scope_count: 3
  slug: trellus-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 73.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.68
      facet: regulatory
      mean: 15.1
      score: 59.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.1
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 73.4
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trellus Authentication
  slug: trellus-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Trellus Domain Security
  slug: trellus-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Trellus Vulnerability Disclosure
  slug: trellus-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trellus Trust Center
  slug: trellus-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: trellus-check-key-scope
  slug: trellus-check-key-scope
  url: https://artifacts.apis.io/trellus/skills/trellus-check-key-scope.md
- name: trellus-export-call-records
  slug: trellus-export-call-records
  url: https://artifacts.apis.io/trellus/skills/trellus-export-call-records.md
- name: trellus-report-call-metrics
  slug: trellus-report-call-metrics
  url: https://artifacts.apis.io/trellus/skills/trellus-report-call-metrics.md
slug: trellus
tags:
- Company
- Sales
- Sales Dialer
- Telephony
- Call Analytics
- Conversation Intelligence
- AI Coaching
- MCP
- Webhook
- SDK
website: https://www.trellus.ai
---
