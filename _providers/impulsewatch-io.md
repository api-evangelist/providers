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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
  score: 40.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.impulsewatch.io
  baseurl_source: declared
  description: Bearer-authenticated JSON REST API for managing ImpulseWatch monitors, incidents and live diagnosis, database monitoring, Vendor Radar subscriptions, browser synthetics, server agents, RUM sites, aler
  name: ImpulseWatch REST API
  slug: impulsewatch-rest-api
- description: RFC 7643/7644 SCIM 2.0 provisioning API for ImpulseWatch workspaces, exposing ServiceProviderConfig, ResourceTypes, Schemas, and Users and Groups CRUD with filter and PatchOp support for identity prov
  name: ImpulseWatch SCIM 2.0 API
  slug: impulsewatch-scim-api
- description: Official Model Context Protocol server for ImpulseWatch, offered as a hosted Streamable HTTP endpoint secured with OAuth 2.1 and PKCE or an API key, and as a local stdio package (@impulsewatch/mcp), e
  name: ImpulseWatch MCP Server
  slug: impulsewatch-mcp-server
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/impulsewatch-io/rate-limits/impulsewatch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/impulsewatch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/impulsewatch-io/plans/impulsewatch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/impulsewatch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/rules/impulsewatch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/impulsewatch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/json-ld/impulsewatch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/impulsewatch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/vocabulary/impulsewatch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/impulsewatch-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/impulsewatch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/data-model/impulsewatch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/impulsewatch-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/components/impulsewatch-io-components.yml
  title: ''
  type: Components
  url: components/impulsewatch-io-components.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/conventions/impulsewatch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/impulsewatch-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/impulsewatch-io/authentication/impulsewatch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/impulsewatch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/impulsewatch-io/scopes/impulsewatch-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/impulsewatch-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/lifecycle/impulsewatch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/impulsewatch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/errors/impulsewatch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/impulsewatch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/impulsewatch-io/conformance/impulsewatch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/impulsewatch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/impulsewatch-io/llms/impulsewatch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impulsewatch-io-llms.txt
- group: build
  href: https://artifacts.apis.io/impulsewatch-io/mcp/impulsewatch-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/impulsewatch-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/impulsewatch-io/mcp/impulsewatch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/impulsewatch-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/impulsewatch-io/well-known/impulsewatch-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/impulsewatch-io-security.txt
- group: agent
  href: https://artifacts.apis.io/impulsewatch-io/well-known/impulsewatch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/impulsewatch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/impulsewatch-io/hosts/impulsewatch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/impulsewatch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/impulsewatch-io/integrations/impulsewatch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/impulsewatch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/impulsewatch-io/vendors/impulsewatch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/impulsewatch-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/impulsewatch-io/packages/impulsewatch-io-packages.yml
  title: ''
  type: Packages
  url: packages/impulsewatch-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@impulsewatch/sdk
- group: auth
  href: https://artifacts.apis.io/impulsewatch-io/security/impulsewatch-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/impulsewatch-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/impulsewatch-io/security/impulsewatch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impulsewatch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://impulsewatch.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.impulsewatch.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.impulsewatch.io
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.impulsewatch.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.impulsewatch.io/tutorials/quickstart
- group: build
  title: ''
  type: Postman
  url: https://api-docs.impulsewatch.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ImpulseHosting
- group: company
  title: ''
  type: Blog
  url: https://impulsewatch.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://impulsewatch.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://impulsewatch.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.impulsewatch.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://impulsewatch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://impulsewatch.io/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://impulsewatch.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://impulse-core.status.impulsewatch.io
- group: other
  title: ''
  type: Subprocessors
  url: https://impulsewatch.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://impulsewatch.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://impulsewatch.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/impulsewatch/
- group: other
  title: ''
  type: X
  url: https://x.com/impulsewatch_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@impulse_watch
created: '2026-12-25'
description: ImpulseWatch is an all-in-one uptime and observability platform from Practical Objects, LLC dba Impulse Hosting, combining multi-region quorum uptime checks, database monitoring for PostgreSQL, MySQL and Valkey, AI-assisted incident diagnosis (Pulse Studio), Vendor Radar status tracking of third-party SaaS and cloud providers, Playwright browser synthetics, Linux server agents, cookie-free RUM, alert channels with escalation ladders, and layered status pages. Developers reach it through a bearer-authenticated REST API, a SCIM 2.0 provisioning API, official SDKs, a Terraform provider, a GitHub Action, and a hosted plus local MCP server.
image: https://impulsewatch.io/og-image.png
json_schemas:
- name: PatchV1StatusPagesIdRequest
  property_count: 1
  slug: impulsewatch-io-patch-v1-status-pages-id-request
- name: PostV1AuthSsoDiscoverResponse
  property_count: 3
  slug: impulsewatch-io-post-v1-auth-sso-discover-response
- name: PostV1AuthTokenRequest
  property_count: 2
  slug: impulsewatch-io-post-v1-auth-token-request
- name: PostV1MonitorsRequest
  property_count: 7
  slug: impulsewatch-io-post-v1-monitors-request
- name: PostV1ReportsRunRequest
  property_count: 7
  slug: impulsewatch-io-post-v1-reports-run-request
- name: PostV1SyntheticsRequest
  property_count: 5
  slug: impulsewatch-io-post-v1-synthetics-request
jsonld:
- class_count: 30
  name: Impulsewatch Io Context
  property_count: 59
  slug: impulsewatch-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.impulsewatch.io requiring OAuth; 42 tools listed.
  name: io.github.ImpulseHosting/impulsewatch-mcp
  slug: io-github-impulsehosting-impulsewatch-mcp
modified: '2026-12-25'
name: ImpulseWatch
nav: Providers
network: true
overview: 'ImpulseWatch is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 2 more. Tagged areas include Company, Uptime Monitoring, Observability, Incident Management, and Status Pages.


  The ImpulseWatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ImpulseWatch''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: ImpulseWatch Plans Pricing
  plan_count: 5
  slug: impulsewatch-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 7
  name: ImpulseWatch Rate Limits
  slug: impulsewatch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ImpulseWatch API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 4
  slug: impulsewatch-io-rules
scopes:
- name: ImpulseWatch Scopes
  scope_count: 2
  slug: impulsewatch-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.93
      facet: regulatory
      mean: 15.1
      score: 54.6
      weight: 0.15
    base: 51.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 57.1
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
    score: 54.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ImpulseWatch Authentication
  slug: impulsewatch-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: ImpulseWatch Domain Security
  slug: impulsewatch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ImpulseWatch Vulnerability Disclosure
  slug: impulsewatch-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: impulsewatch-create-monitor
  slug: impulsewatch-io-create-monitor
  url: https://artifacts.apis.io/impulsewatch-io/skills/impulsewatch-io-create-monitor.md
- name: impulsewatch-diagnose-incident
  slug: impulsewatch-io-diagnose-incident
  url: https://artifacts.apis.io/impulsewatch-io/skills/impulsewatch-io-diagnose-incident.md
- name: impulsewatch
  slug: impulsewatch-io-impulsewatch
  url: https://artifacts.apis.io/impulsewatch-io/skills/impulsewatch-io-impulsewatch.md
- name: impulsewatch-maintenance-window
  slug: impulsewatch-io-maintenance-window
  url: https://artifacts.apis.io/impulsewatch-io/skills/impulsewatch-io-maintenance-window.md
slug: impulsewatch-io
tags:
- Company
- Uptime Monitoring
- Observability
- Incident Management
- Status Pages
- Synthetic Monitoring
- Database Monitoring
- MCP
website: https://impulsewatch.io/
---
