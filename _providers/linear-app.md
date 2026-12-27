---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Linear Agentic Access
  operation_count: 2
  slug: linear-app-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 5
apis:
- description: 'Single GraphQL endpoint exposing Linear''s full data model - issues, projects, initiatives, cycles, teams, users, comments, documents, customers, customer requests, and more. Auth via OAuth 2.0 Bearer '
  name: Linear GraphQL API
  slug: linear-graphql-api
- description: Outbound webhooks for data-change events across Issues, Issue attachments, Issue comments, Issue labels, Comment reactions, Projects, Project updates, Documents, Initiatives, Initiative updates, Cycle
  name: Linear Webhooks
  slug: linear-webhooks
- description: OAuth 2.0 authorization-code and PKCE flows for third-party apps. Authorize at https://linear.app/oauth/authorize, exchange tokens at https://api.linear.app/oauth/token. Scopes include read, write, is
  name: Linear OAuth 2.0
  slug: linear-oauth
- description: Capabilities for AI agents to operate as first-class actors inside Linear - Agent Interaction Guidelines (AIG), signals, and best-practice patterns for interacting with users and issues.
  name: Linear Agents API
  slug: linear-agents-api
- baseURL: https://api.linear.app
  baseurl_source: declared
  description: Linear API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Linear API
  slug: linear-app-api
artifact_total: 38
asyncapis:
- description: ''
  name: Linear App Webhooks
  slug: linear-app-webhooks
common:
- group: design
  href: https://artifacts.apis.io/linear-app/rules/linear-app-rules.yml
  title: ''
  type: Spectral
  url: rules/linear-app-rules.yml
- group: design
  href: https://artifacts.apis.io/linear-app/json-ld/linear-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linear-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/linear-app/vocabulary/linear-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linear-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/linear-app/data-model/linear-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linear-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/linear-app/rate-limits/linear-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linear-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/linear-app/asyncapi/linear-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linear-app-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/linear-app/changelog/linear-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linear-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/linear-app/conventions/linear-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linear-app-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://linear.app/security
- group: auth
  href: https://artifacts.apis.io/linear-app/authentication/linear-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linear-app-authentication.yml
- group: operate
  href: https://artifacts.apis.io/linear-app/lifecycle/linear-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/linear-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linear-app/lifecycle/linear-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linear-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linear-app/conformance/linear-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linear-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linear-app/llms/linear-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linear-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/linear-app/mcp/linear-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linear-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/linear-app/well-known/linear-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linear-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/linear-app/hosts/linear-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linear-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/linear-app/integrations/linear-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/linear-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linear-app/vendors/linear-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linear-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/linear-app/packages/linear-app-packages.yml
  title: ''
  type: Packages
  url: packages/linear-app-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://linear.app/contact/support
- group: start
  title: ''
  type: DeveloperPortal
  url: https://linear.app/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://linear.app/developers/graphql
- group: commercial
  href: https://artifacts.apis.io/linear-app/plans/linear-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linear-app-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/linear-app/finops/linear-app-finops.yml
  title: ''
  type: FinOps
  url: finops/linear-app-finops.yml
- group: agent
  href: https://artifacts.apis.io/linear-app/agentic-access/linear-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linear-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/scopes/linear-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linear-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/security/linear-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linear-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/security/linear-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linear-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/security/linear-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linear-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linear.app
- group: start
  title: ''
  type: Signup
  url: https://linear.app/signup
- group: start
  title: ''
  type: Login
  url: https://linear.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://linear.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://linear.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://linear.app/developers/graphql
- group: auth
  title: ''
  type: Authentication
  url: https://linear.app/developers/oauth-2-0-authentication
- group: build
  title: ''
  type: SDKs
  url: https://linear.app/developers/sdk
- group: design
  title: ''
  type: Webhooks
  url: https://linear.app/developers/webhooks
- group: other
  title: ''
  type: Agents
  url: https://linear.app/developers/agents
- group: operate
  title: ''
  type: RateLimits
  url: https://linear.app/developers/rate-limiting
- group: operate
  title: ''
  type: StatusPage
  url: https://linearstatus.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://linear.app/pricing
- group: other
  title: ''
  type: Enterprise
  url: https://linear.app/enterprise
- group: other
  title: ''
  type: Startups
  url: https://linear.app/startups
- group: other
  title: ''
  type: Sales
  url: https://linear.app/contact/sales
- group: auth
  title: ''
  type: Security
  url: https://linear.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linear.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linear.app/terms
- group: other
  title: ''
  type: DPA
  url: https://linear.app/dpa
- group: build
  title: ''
  type: Integrations
  url: https://linear.app/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://linear.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://linear.app/blog
- group: operate
  title: ''
  type: Slack
  url: https://linear.app/join-slack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linear
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/linear/linear
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/linear
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@linear
- group: auth
  title: ''
  type: APIKeys
  url: https://linear.app/settings/api
- group: agent
  title: ''
  type: LlmsText
  url: https://linear.app/llms.txt
- group: commercial
  href: https://artifacts.apis.io/linear-app/terms/linear-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linear-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linear-app/privacy/linear-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linear-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linear-app/compliance/linear-app-compliance.yml
  title: ''
  type: Attestations
  url: compliance/linear-app-compliance.yml
- group: other
  href: https://artifacts.apis.io/linear-app/eligibility/linear-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linear-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linear-app/ai-preferences/linear-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linear-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linear-app/data-license/linear-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linear-app-data-license.yml
created: '2026-05-23'
description: Linear is an issue tracking and product development platform for software teams covering Intake, Plan, Build, Diffs (code review), and Monitor. The public developer surface is a GraphQL API at https://api.linear.app/graphql with OAuth 2.0 and personal API key auth, signed webhooks, a TypeScript SDK, an Agent SDK / Agent Interaction Guidelines for AI agents, and integrations with GitHub, Slack, Figma, Cursor, Codex, GitHub Copilot, and others. Serves 25,000+ product teams.
features:
- GraphQL API at https://api.linear.app/graphql with full introspection
- OAuth 2.0 with PKCE plus personal API key auth
- Strongly-typed TypeScript SDK (v2.x) with webhook helpers
- HMAC-SHA256 signed webhooks via Linear-Signature header
- 15+ webhook resource types (Issues, Projects, Initiatives, Cycles, Customers, etc.)
- Apollo Studio playground for live schema exploration
- Agents framework with Agent Interaction Guidelines
- Native integrations with GitHub, Slack, Figma, Sentry, Zendesk
- AI agent integrations including Codex, GitHub Copilot, Cursor
- Triage inbox for routing intake into actionable issues
- Diffs for structural code review visualization
- Mobile apps for iOS and Android
- 25,000+ product teams using Linear
finops:
- has_sources: false
  method: generated
  name: Linear Finops
  primary_unit: ''
  service_category: API
  slug: linear-app-finops
  template: true
graphqls:
- description: The GraphQL introspection result is saved in `linear-app-graphql.json`.
  name: Linear GraphQL Schema
  slug: linear-app-graphql
image: https://linear.app/static/og/homepage.jpg
json_schemas:
- name: GetOauthAuthorizeResponse
  property_count: 2
  slug: linear-app-get-oauth-authorize-response
- name: PostGraphqlRequest
  property_count: 1
  slug: linear-app-post-graphql-request
- name: PostOauthRevokeRequest
  property_count: 2
  slug: linear-app-post-oauth-revoke-request
- name: PostOauthRevokeResponse
  property_count: 1
  slug: linear-app-post-oauth-revoke-response
- name: PostOauthTokenRequest
  property_count: 8
  slug: linear-app-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 5
  slug: linear-app-post-oauth-token-response
jsonld:
- class_count: 6
  name: Linear App Context
  property_count: 16
  slug: linear-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.linear.app over HTTP.
  name: Linear MCP Server
  slug: linear-app
modified: '2026-05-23'
name: Linear
nav: Providers
network: true
overview: 'Linear is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Issue Tracking, Productivity, Software-as-a-Service, and GraphQL.


  The Linear catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Linear''s developer surface includes changelog, authentication, support, getting-started guide, signup flow, documentation, API reference, and 59 more developer resources.'
plans:
- name: Linear Plans Pricing
  plan_count: 1
  slug: linear-app-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Linear Rate Limits
  slug: linear-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Linear API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: linear-app-rules
scopes:
- name: Linear Scopes
  scope_count: 4
  slug: linear-app-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 54.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.3
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 62.8
    discoverability: 63.3
    operational_transparency: 66.7
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linear-app/linear-app-2026-06-20T184548.png
security:
- kind: authentication
  name: Linear Authentication
  slug: linear-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Linear Domain Security
  slug: linear-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Linear Vulnerability Disclosure
  slug: linear-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Linear Trust Center
  slug: linear-app-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: linear-app
tags:
- Project Management
- Issue Tracking
- Productivity
- Software-as-a-Service
- GraphQL
- Developer Tools
- Agents
website: https://linear.app
---
