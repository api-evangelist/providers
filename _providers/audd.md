---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: AudD Agentic Access
  operation_count: 11
  slug: audd-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://dashboard-api.audd.io/v1
  baseurl_source: declared
  description: OAuth 2.1 account API (authorization code + PKCE, dynamic client registration) for reading account status, usage, billing, amount owed, plans, profile and API token, rotating the token, and creating s
  name: AudD Account API (OAuth)
  slug: audd-account-api-oauth-api
- baseURL: https://api.audd.io
  baseurl_source: declared
  description: Identify songs from short clips, files or URLs on the standard endpoint (api.audd.io, auth by api_token form field or query) and scan long audio and video files on the enterprise endpoint (enterprise.
  name: AudD Recognition API
  slug: audd-recognition-api
- baseURL: https://dashboard-api.audd.io
  baseurl_source: declared
  description: 'Anonymous agent registration and prepaid request packs on dashboard-api.audd.io: buy credits by MPP (POST /agent/credits), x402 v2 with USDC on Base eip155:8453 (POST and GET /agent/x402) or a Stripe '
  name: AudD Agent payments API
  slug: audd-agent-payments-api
- baseURL: https://api.audd.io
  baseurl_source: declared
  description: Add an account's own tracks to a custom fingerprint catalog (special access, by request to api@audd.io) so recognition and stream monitoring match against it.
  name: AudD Custom catalog API
  slug: audd-custom-catalog-api
- baseURL: https://api.audd.io
  baseurl_source: declared
  description: 'Monitor live audio streams 24/7: set a callback URL, add, update, list and delete streams, and receive matches by callback or longpoll.'
  name: AudD Streams API
  slug: audd-streams-api
- description: Remote MCP server (OAuth 2.1 in the browser, no API-key header) with tools for recognition, streams, usage, billing, plans and API token management, plus a public read-only site-search server at https
  name: AudD MCP Server
  slug: audd-mcp-server
artifact_total: 30
asyncapis:
- description: ''
  name: Audd Webhooks
  slug: audd-webhooks
collections:
- collection_type: open
  name: AudD Music Recognition Custom catalog API
  slug: open-audd-custom-catalog-api
- collection_type: open
  name: AudD Music Recognition API
  slug: open-audd-recognition-api
- collection_type: open
  name: AudD Music Recognition Streams API
  slug: open-audd-streams-api
common:
- group: build
  href: https://artifacts.apis.io/audd/mcp/audd-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/audd-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/audd/rules/audd-rules.yml
  title: ''
  type: Spectral
  url: rules/audd-rules.yml
- group: design
  href: https://artifacts.apis.io/audd/json-ld/audd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audd-context.jsonld
- group: design
  href: https://artifacts.apis.io/audd/vocabulary/audd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audd-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/audd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/audd/asyncapi/audd-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/audd-webhooks.yml
- group: design
  href: https://artifacts.apis.io/audd/data-model/audd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audd-data-model.yml
- group: build
  href: https://artifacts.apis.io/audd/cli/audd-cli.yml
  title: ''
  type: CLI
  url: cli/audd-cli.yml
- group: design
  href: https://artifacts.apis.io/audd/conventions/audd-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/audd-conventions.yml
- group: design
  href: https://artifacts.apis.io/audd/conventions/audd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/audd-conventions.yml
- group: auth
  href: https://artifacts.apis.io/audd/security/audd-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/audd-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://audd.io/versioning.md
- group: design
  href: https://artifacts.apis.io/audd/lifecycle/audd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/audd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/audd/errors/audd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/audd/conformance/audd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audd-conformance.yml
- group: agent
  href: https://artifacts.apis.io/audd/llms/audd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audd-llms.txt
- group: other
  href: https://artifacts.apis.io/audd/a2a/audd-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/audd-a2a.yml
- group: agent
  href: https://artifacts.apis.io/audd/mcp/audd-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audd-mcp.yml
- group: other
  href: https://artifacts.apis.io/audd/hosts/audd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audd-hosts.yml
- group: build
  href: https://artifacts.apis.io/audd/integrations/audd-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/audd-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/audd/vendors/audd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audd-vendors.yml
- group: build
  href: https://artifacts.apis.io/audd/packages/audd-packages.yml
  title: ''
  type: SDKs
  url: packages/audd-packages.yml
- group: build
  href: https://artifacts.apis.io/audd/packages/audd-packages.yml
  title: ''
  type: Packages
  url: packages/audd-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audd.io/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.audd.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audd.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://audd.io/pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://audd.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/audd/scopes/audd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/audd-scopes.yml
- group: auth
  href: https://artifacts.apis.io/audd/security/audd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/audd-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/audd/capabilities/audd-capability-edges.yml
  title: AudD Business Capability Map
  type: CapabilityMap
  url: capabilities/audd-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audd/agentic-access/audd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/audd/security/audd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/audd/authentication/audd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audd-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AudDMusic
- group: company
  title: ''
  type: Website
  url: https://audd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.audd.io/
- group: agent
  href: https://artifacts.apis.io/audd/well-known/audd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audd-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://audd.io/.well-known/api-catalog
- group: commercial
  href: https://artifacts.apis.io/audd/plans/audd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/audd/rate-limits/audd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/audd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/audd/finops/audd-finops.yml
  title: ''
  type: FinOps
  url: finops/audd-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://audd.io/.well-known/agent-skills/index.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.audd.io/AGENTS.md
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.audd.io/signup
created: '2026-06-21'
description: AudD is a music recognition service. Its REST API identifies songs from short audio clips, uploaded files or URLs on api.audd.io, scans audio and video files of any length on the enterprise endpoint (enterprise.audd.io), monitors live audio streams with results delivered by callback or longpoll, and adds an account's own tracks to a custom catalog (special access). An OAuth 2.1 account API on dashboard-api.audd.io exposes usage, billing, plans and token rotation; an agent payments API lets AI agents register anonymously and buy prepaid request packs by machine payment (x402 USDC on Base, MPP) or checkout link; and a remote MCP server at mcp.audd.io plus a public read-only site-search MCP server at audd.io/mcp expose the same capabilities to agents. Errors are returned as HTTP 200 with an ErrorResponse body.
finops:
- has_sources: true
  method: generated
  name: AudD Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: audd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/audd.png
json_schemas:
- name: CustomCatalogUploadSuccessResponse
  property_count: 2
  slug: audd-custom-catalog-upload-success-response
- name: EnterpriseSuccessResponse
  property_count: 3
  slug: audd-enterprise-success-response
- name: ErrorResponse
  property_count: 10
  slug: audd-error-response
- name: GetCallbackUrlSuccessResponse
  property_count: 2
  slug: audd-get-callback-url-success-response
- name: GetStreamsSuccessResponse
  property_count: 2
  slug: audd-get-streams-success-response
- name: LongpollResponse
  property_count: 0
  slug: audd-longpoll-response
- name: RecognizeSuccessResponse
  property_count: 2
  slug: audd-recognize-success-response
- name: StreamMutationSuccessResponse
  property_count: 2
  slug: audd-stream-mutation-success-response
jsonld:
- class_count: 21
  name: Audd Context
  property_count: 98
  slug: audd-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.audd.io over HTTP requiring OAuth; 20 tools listed.
  name: AudD MCP servers
  slug: audd
modified: '2026-12-19'
name: AudD
nav: Providers
network: true
overview: 'AudD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API (OAuth), Recognition API, Agent payments API, and 3 more. Tagged areas include Music, Music Recognition, Audio, Fingerprinting, and Audio Identification.


  The AudD catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AudD''s developer surface includes CLI, pricing, API reference, authentication, documentation, getting-started guide, signup flow, and 38 more developer resources.'
plans:
- name: AudD Plans Pricing
  plan_count: 5
  slug: audd-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: AudD Rate Limits
  slug: audd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: AudD API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 4
  slug: audd-rules
scopes:
- name: AudD Scopes
  scope_count: 10
  slug: audd-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.72
  coverage:
    artifact_dirs: 36
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 66.7
  provenance:
    agentic_access: first-party
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audd/audd-2026-07-25T201708.png
security:
- kind: authentication
  name: AudD Authentication
  slug: audd-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: AudD Domain Security
  slug: audd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AudD Vulnerability Disclosure
  slug: audd-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: recognize
  slug: audd-recognize
  url: https://artifacts.apis.io/audd/skills/audd-recognize.md
slug: audd
tags:
- Music
- Music Recognition
- Audio
- Fingerprinting
- Audio Identification
- Content Analysis
- Copyright Protection
- Stream Monitoring
- AI Agents
- MCP
- Agentic Commerce
website: https://audd.io/
---
