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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Onset Agentic Access
  operation_count: 34
  slug: onset-io-agentic-access
  summary_line: 34 operations · 18 acting
api_count: 1
apis:
- description: 'Hosted remote Model Context Protocol server over Streamable HTTP that lets AI assistants and coding agents list, draft, update and publish releases, read projects, labels and contributors, and manage '
  name: Onset MCP Server
  slug: onset-mcp-server
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Contributor read operations
  name: Onset Contributors API
  slug: onset-io-contributors-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Incoming webhook management operations
  name: Onset Incoming Webhooks API
  slug: onset-io-incoming-webhooks-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Label read operations
  name: Onset Labels API
  slug: onset-io-labels-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Milestone management operations
  name: Onset Milestones API
  slug: onset-io-milestones-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Project read operations
  name: Onset Projects API
  slug: onset-io-projects-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Release management operations
  name: Onset Releases API
  slug: onset-io-releases-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Subscriber list management operations
  name: Onset Subscriber Lists API
  slug: onset-io-subscriber-lists-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Subscriber management operations
  name: Onset Subscribers API
  slug: onset-io-subscribers-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Webhook management operations
  name: Onset Webhooks API
  slug: onset-io-webhooks-api
- baseURL: https://api.onset.io/v1
  baseurl_source: declared
  description: Workspace management operations
  name: Onset Workspace API
  slug: onset-io-workspace-api
artifact_total: 27
asyncapis:
- description: ''
  name: Onset Io Webhooks
  slug: onset-io-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.example.com/webhooks/onset
- group: design
  href: https://artifacts.apis.io/onset-io/asyncapi/onset-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onset-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/onset-io/agentic-access/onset-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onset-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/onset-io/plans/onset-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onset-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onset-io/rules/onset-io-rules.yml
  title: ''
  type: Spectral
  url: rules/onset-io-rules.yml
- group: design
  href: https://artifacts.apis.io/onset-io/json-ld/onset-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onset-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/onset-io/vocabulary/onset-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onset-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onset-io/data-model/onset-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onset-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/onset-io/components/onset-io-components.yml
  title: ''
  type: Components
  url: components/onset-io-components.yml
- group: operate
  href: https://artifacts.apis.io/onset-io/changelog/onset-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onset-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/onset-io/conventions/onset-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onset-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/onset-io/scopes/onset-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onset-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/onset-io/lifecycle/onset-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/onset-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onset-io/lifecycle/onset-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onset-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onset-io/errors/onset-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onset-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onset-io/conformance/onset-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onset-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onset-io/llms/onset-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onset-io-llms.txt
- group: other
  href: https://artifacts.apis.io/onset-io/a2a/onset-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/onset-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/onset-io/mcp/onset-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/onset-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/onset-io/mcp/onset-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onset-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onset-io/well-known/onset-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onset-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/onset-io/hosts/onset-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onset-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/onset-io/integrations/onset-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onset-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onset-io/vendors/onset-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onset-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/onset-io/packages/onset-io-packages.yml
  title: ''
  type: SDKs
  url: packages/onset-io-packages.yml
- group: build
  href: https://artifacts.apis.io/onset-io/packages/onset-io-packages.yml
  title: ''
  type: Packages
  url: packages/onset-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/onset-io/authentication/onset-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onset-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.onset.io/
- group: auth
  href: https://artifacts.apis.io/onset-io/security/onset-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onset-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.onset.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.onset.io/docs/developers/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.onset.io/docs/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.onset.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://releases.onset.io/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onsetio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onset.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.onset.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onset.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onset.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.onset.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.onset.io/login
- group: build
  title: ''
  type: Integrations
  url: https://www.onset.io/integrations
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/onsetio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.onset.io/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.onset.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.onset.io/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://www.onset.io/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://www.onset.io/pricing
created: '2026-12-25'
description: Onset is a changelog and release-notes platform from OneClick Lab, LLC (New York). Teams write and publish releases to a hosted public changelog page with custom domains, notify subscribers by email, Slack and Discord, and surface new releases inside their own product through an embeddable widget. Developers can manage releases, milestones, subscribers, subscriber lists and outgoing webhooks through the Onset REST API (API-key auth over HTTP Basic or Bearer), create releases from CI through incoming webhooks, and let AI assistants read and write a workspace through a hosted OAuth 2.1 MCP server.
image: https://www.onset.io/favicon.ico
json_schemas:
- name: CreateReleaseRequest
  property_count: 13
  slug: onset-io-create-release-request
- name: Milestone
  property_count: 16
  slug: onset-io-milestone
- name: Release
  property_count: 20
  slug: onset-io-release
- name: UpdateReleaseRequest
  property_count: 14
  slug: onset-io-update-release-request
- name: Webhook
  property_count: 7
  slug: onset-io-webhook
- name: Workspace
  property_count: 6
  slug: onset-io-workspace
jsonld:
- class_count: 28
  name: Onset Io Context
  property_count: 48
  slug: onset-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.onset.io over streamable HTTP requiring OAuth; 11 tools listed.
  name: Onset MCP Server
  slug: onset-mcp-server
modified: '2026-12-25'
name: Onset
nav: Providers
network: true
overview: 'Onset publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Contributors API, Incoming Webhooks API, Labels API, and 8 more. Tagged areas include Company, Changelog, Release Notes, Product Updates, and Developer Tools.


  The Onset catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Onset''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: Onset Plans Pricing
  plan_count: 3
  slug: onset-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Onset Rate Limits
  slug: onset-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Onset API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 3
  slug: onset-io-rules
scopes:
- name: Onset Scopes
  scope_count: 2
  slug: onset-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.88
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 85.7
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Onset Authentication
  slug: onset-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Onset Domain Security
  slug: onset-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onset-io
tags:
- Company
- Changelog
- Release Notes
- Product Updates
- Developer Tools
- Software-as-a-Service
- MCP
- Webhook
website: https://www.onset.io/
---
