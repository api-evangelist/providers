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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.flurryport.io
  baseurl_source: declared
  description: 'Manage FlurryPORT over HTTP: projects, endpoints, captures, replay targets, replay, collections, transformations, bindings and watches under /api/v1, plus the Locker routes under /api/v1/locker for ar'
  name: FlurryPORT REST API
  slug: flurryport-rest-api
- description: 'The unauthenticated capture URL a webhook provider sends to. It accepts any HTTP method, stores the raw request (headers, body, query string) exactly as sent with envelope encryption, and detects the '
  name: FlurryPORT Capture URL
  slug: flurryport-capture-api
- description: 'FlurryPORT as an MCP server for AI editors and agents: run locally with npx flurryport mcp over stdio, or connect the hosted OAuth-protected connector at mcp.flurryport.io.'
  name: FlurryPORT MCP Server
  slug: flurryport-mcp-server
artifact_total: 23
common:
- group: operate
  href: https://artifacts.apis.io/flurryport-io/rate-limits/flurryport-io-mcp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flurryport-io-mcp-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/flurryport-io/rate-limits/flurryport-io-locker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flurryport-io-locker-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/flurryport-io/rate-limits/flurryport-io-capture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flurryport-io-capture-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/flurryport-io/rate-limits/flurryport-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flurryport-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flurryport-io/plans/flurryport-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flurryport-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/rules/flurryport-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flurryport-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/json-ld/flurryport-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flurryport-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flurryport-io/vocabulary/flurryport-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flurryport-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flurryport-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/data-model/flurryport-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flurryport-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/flurryport-io/cli/flurryport-io-cli.yml
  title: ''
  type: CLI
  url: cli/flurryport-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/flurryport-io/changelog/flurryport-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flurryport-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/conventions/flurryport-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flurryport-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/conventions/flurryport-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flurryport-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/flurryport-io/sandbox/flurryport-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flurryport-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/flurryport-io/authentication/flurryport-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flurryport-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flurryport-io/scopes/flurryport-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flurryport-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/lifecycle/flurryport-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flurryport-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/errors/flurryport-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flurryport-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flurryport-io/conformance/flurryport-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flurryport-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flurryport-io/llms/flurryport-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flurryport-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/flurryport-io/mcp/flurryport-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flurryport-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flurryport-io/well-known/flurryport-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flurryport-io-security.txt
- group: agent
  href: https://artifacts.apis.io/flurryport-io/well-known/flurryport-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flurryport-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flurryport-io/hosts/flurryport-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flurryport-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flurryport-io/integrations/flurryport-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flurryport-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flurryport-io/vendors/flurryport-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flurryport-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flurryport-io/packages/flurryport-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flurryport-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flurryport-io/packages/flurryport-io-packages.yml
  title: ''
  type: Packages
  url: packages/flurryport-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/flurryport-io/security/flurryport-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flurryport-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flurryport-io/security/flurryport-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flurryport-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flurryport.io/
- group: docs
  title: ''
  type: Documentation
  url: https://flurryport.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flurryport.io/docs/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://flurryport.io/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flurryport
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/flurryport/cli
- group: commercial
  title: ''
  type: Pricing
  url: https://flurryport.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flurryport.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flurryport.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flurryport.io
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://flurryport.io/security
- group: other
  title: ''
  type: Features
  url: https://flurryport.io/features
- group: start
  title: ''
  type: SignUp
  url: https://flurryport.io/register
- group: start
  title: ''
  type: Login
  url: https://flurryport.io/login
- group: company
  title: ''
  type: Blog
  url: https://blog.spill.coffee
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flurryport.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://flurryport.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://flurryport.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://flurryport.io/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://flurryport.io/pricing
created: '2026-12-24'
description: FlurryPORT is a webhook infrastructure service with two products. Pipes captures incoming webhooks byte for byte and replays them deterministically to a development environment or replay target with signatures intact, and offers signed delivery recipes an AI agent can install while credentials stay server-side. Locker is a signed, tamper-evident archive for automation runs from Zapier, n8n, Make or an agent, with receipts anyone can verify. It exposes a REST API, a capture URL, a CLI and an MCP server (local via npx and hosted at mcp.flurryport.io). Operated by Spill Coffee, LLC; not related to Yahoo's Flurry Analytics.
image: https://flurryport.io/site/assets/Logo.png
json_schemas:
- name: GetApiV1ProjectsProjectidReplayExecutionsExecutionidResponse
  property_count: 5
  slug: flurryport-io-get-api-v1-projects-projectid-replay-executions-executionid-response
- name: GetRunsReceiptidResponse
  property_count: 8
  slug: flurryport-io-get-runs-receiptid-response
- name: PostApiV1AuthOauthTokenRequest
  property_count: 4
  slug: flurryport-io-post-api-v1-auth-oauth-token-request
- name: PostApiV1ReplaySingleResponse
  property_count: 5
  slug: flurryport-io-post-api-v1-replay-single-response
- name: PostInstallsInstallidRunsRequest
  property_count: 7
  slug: flurryport-io-post-installs-installid-runs-request
- name: PostInstallsInstallidRunsResponse
  property_count: 9
  slug: flurryport-io-post-installs-installid-runs-response
jsonld:
- class_count: 29
  name: Flurryport Io Context
  property_count: 56
  slug: flurryport-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flurryport.io requiring OAuth; 15 tools listed.
  name: FlurryPORT MCP Server
  slug: flurryport-mcp-server
modified: '2026-12-24'
name: FlurryPORT
nav: Providers
network: true
overview: 'FlurryPORT is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 2 more. Tagged areas include Company, Webhook, Webhook Replay, Developer Tools, and MCP.


  The FlurryPORT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlurryPORT''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: FlurryPORT Plans Pricing
  plan_count: 7
  slug: flurryport-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 6
  name: FlurryPORT Capture Rate Limits
  slug: flurryport-io-capture-rate-limits
- limit_count: 1
  name: FlurryPORT Locker Rate Limits
  slug: flurryport-io-locker-rate-limits
- limit_count: 1
  name: FlurryPORT Mcp Rate Limits
  slug: flurryport-io-mcp-rate-limits
- limit_count: 1
  name: FlurryPORT Rate Limits
  slug: flurryport-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: FlurryPORT API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: flurryport-io-rules
scopes:
- name: FlurryPORT Scopes
  scope_count: 3
  slug: flurryport-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.54
      facet: regulatory
      mean: 15.1
      score: 58.7
      weight: 0.15
    base: 53.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.71
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 71.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FlurryPORT Authentication
  slug: flurryport-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: FlurryPORT Domain Security
  slug: flurryport-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FlurryPORT Vulnerability Disclosure
  slug: flurryport-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: flurryport-io-create-project-and-endpoint
  slug: flurryport-io-create-project-and-endpoint
  url: https://artifacts.apis.io/flurryport-io/skills/flurryport-io-create-project-and-endpoint.md
- name: flurryport-io-installs-workflow
  slug: flurryport-io-installs-workflow
  url: https://artifacts.apis.io/flurryport-io/skills/flurryport-io-installs-workflow.md
slug: flurryport-io
tags:
- Company
- Webhook
- Webhook Replay
- Developer Tools
- MCP
- AI Agents
- Audit Trail
- Automation
website: https://flurryport.io/
---
