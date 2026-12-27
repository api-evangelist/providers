---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 44.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted Streamable HTTP MCP server that lets coding agents list and create projects, query revenue and traffic analytics, read Daily Watch UX findings, session replay timelines and reconstructed screen
  name: LogFrog MCP Server
  slug: logfrog-mcp-server
- baseURL: https://api.logfrog.io
  baseurl_source: declared
  description: Public HTTP endpoints called by the LogFrog browser widget and server SDKs, covering widget configuration, pageview and custom event collection, browser error reports, gzipped session replay chunks, v
  name: LogFrog Ingest and Widget HTTP API
  slug: logfrog-ingest-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/logfrog-io/rate-limits/logfrog-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logfrog-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/logfrog-io/plans/logfrog-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logfrog-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/logfrog-io/rules/logfrog-io-rules.yml
  title: ''
  type: Spectral
  url: rules/logfrog-io-rules.yml
- group: design
  href: https://artifacts.apis.io/logfrog-io/json-ld/logfrog-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/logfrog-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/logfrog-io/vocabulary/logfrog-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logfrog-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/logfrog-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/logfrog-io/data-model/logfrog-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logfrog-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/logfrog-io/components/logfrog-io-components.yml
  title: ''
  type: Components
  url: components/logfrog-io-components.yml
- group: build
  href: https://artifacts.apis.io/logfrog-io/cli/logfrog-io-cli.yml
  title: ''
  type: CLI
  url: cli/logfrog-io-cli.yml
- group: design
  href: https://artifacts.apis.io/logfrog-io/conventions/logfrog-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logfrog-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/logfrog-io/authentication/logfrog-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logfrog-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/logfrog-io/scopes/logfrog-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logfrog-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/logfrog-io/conformance/logfrog-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logfrog-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logfrog-io/llms/logfrog-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logfrog-io-llms.txt
- group: build
  href: https://artifacts.apis.io/logfrog-io/mcp/logfrog-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/logfrog-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/logfrog-io/mcp/logfrog-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/logfrog-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/logfrog-io/well-known/logfrog-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logfrog-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/logfrog-io/hosts/logfrog-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/logfrog-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/logfrog-io/integrations/logfrog-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/logfrog-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/logfrog-io/vendors/logfrog-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/logfrog-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/logfrog-io/packages/logfrog-io-packages.yml
  title: ''
  type: SDKs
  url: packages/logfrog-io-packages.yml
- group: build
  href: https://artifacts.apis.io/logfrog-io/packages/logfrog-io-packages.yml
  title: ''
  type: Packages
  url: packages/logfrog-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://logfrog.io/security
- group: auth
  href: https://artifacts.apis.io/logfrog-io/security/logfrog-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/logfrog-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/logfrog-io/security/logfrog-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logfrog-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logfrog.io/
- group: docs
  title: ''
  type: Documentation
  url: https://logfrog.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://logfrog.io/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://logfrog.io/docs/http-api
- group: commercial
  title: ''
  type: Pricing
  url: https://logfrog.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logfrog.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logfrog.io/privacy
- group: start
  title: ''
  type: Login
  url: https://logfrog.io/login
- group: operate
  title: ''
  type: Support
  url: mailto:hello@logfrog.io
- group: other
  title: ''
  type: Subprocessors
  url: https://logfrog.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://logfrog.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://logfrog.io/api/mcp
  - status: 401
    url: https://api.logfrog.io/api/mcp
  - status: 200
    url: https://logfrog.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: LogFrog is an agent-first analytics platform for AI-native product teams. It combines Stripe, RevenueCat and Google Search Console revenue attribution, frustration-scored session replays with reconstructed screenshots, symbolicated error tracking with Sentry-compatible ingest, backend log and API trace ingest, uptime monitors, a support inbox and shareable presentation-style visual reports, all exposed to Claude Code, Cursor and Codex through a hosted OAuth 2.1 MCP server.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: PostApiErrorsReleasesRequest
  property_count: 1
  slug: logfrog-io-post-api-errors-releases-request
- name: PostApiLogsIngestIngesttokenRequest
  property_count: 2
  slug: logfrog-io-post-api-logs-ingest-ingesttoken-request
- name: PostApiTracesIngestIngesttokenRequest
  property_count: 2
  slug: logfrog-io-post-api-traces-ingest-ingesttoken-request
jsonld:
- class_count: 3
  name: Logfrog Io Context
  property_count: 5
  slug: logfrog-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.logfrog.io requiring OAuth; 38 tools listed.
  name: LogFrog MCP Server
  slug: logfrog-mcp-server
modified: '2026-12-25'
name: LogFrog
nav: Providers
network: true
overview: 'LogFrog is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Ingest and Widget HTTP API, and 1 more. Tagged areas include Company, Analytics, Session Replay, Error Tracking, and Observability.


  The LogFrog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LogFrog''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, pricing, support, and 29 more developer resources.'
plans:
- name: LogFrog Plans Pricing
  plan_count: 2
  slug: logfrog-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: LogFrog Rate Limits
  slug: logfrog-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: LogFrog API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: logfrog-io-rules
scopes:
- name: LogFrog Scopes
  scope_count: 2
  slug: logfrog-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.71
      facet: regulatory
      mean: 15.1
      score: 46.5
      weight: 0.15
    base: 44.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.26
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 16.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LogFrog Authentication
  slug: logfrog-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LogFrog Domain Security
  slug: logfrog-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LogFrog Vulnerability Disclosure
  slug: logfrog-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: ship-backend-telemetry
  slug: logfrog-io-ship-backend-telemetry
  url: https://artifacts.apis.io/logfrog-io/skills/logfrog-io-ship-backend-telemetry.md
slug: logfrog-io
tags:
- Company
- Analytics
- Session Replay
- Error Tracking
- Observability
- Logging
- MCP
- AI Agents
website: https://logfrog.io/
---
