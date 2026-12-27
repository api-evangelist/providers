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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 9
  name: Poacher Agentic Access
  operation_count: 63
  slug: poacher-io-agentic-access
  summary_line: 63 operations · 37 acting · 9 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) for Claude, ChatGPT, Cursor, VS Code and other MCP clients. Public discovery tools work without sign-in; account tools sign in with OAuth 2.1 the first time they ar
  name: Poacher MCP Server
  slug: poacher-mcp
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Add, pause and remove channels; choose defaults, where results go and how often.
  name: Poacher Channels API
  slug: poacher-io-channels-api
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Public catalog and capabilities. No key.
  name: Poacher Discover API
  slug: poacher-io-discover-api
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Rename, pause or resume an alert; rate results and mark them seen.
  name: Poacher Edit alerts API
  slug: poacher-io-edit-alerts-api
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Create alerts from previews and approve fixed-term monitoring.
  name: Poacher Monitoring API
  slug: poacher-io-monitoring-api
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Quote and approve a one-off check of an existing alert.
  name: Poacher One-off checks API
  slug: poacher-io-one-off-checks-api
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Quote and run a preview of a search. Poacher covers it for now.
  name: Poacher Previews API
  slug: poacher-io-previews-api
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Read your account, alerts and results.
  name: Poacher Read your account API
  slug: poacher-io-read-your-account-api
- baseURL: https://app.poacher.io/api/v1
  baseurl_source: declared
  description: Share alerts by invitation link, and receive alerts shared with you.
  name: Poacher Sharing API
  slug: poacher-io-sharing-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/poacher-io/agentic-access/poacher-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poacher-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/poacher-io/rate-limits/poacher-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poacher-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/poacher-io/plans/poacher-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poacher-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/rules/poacher-io-rules.yml
  title: ''
  type: Spectral
  url: rules/poacher-io-rules.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/json-ld/poacher-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poacher-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/poacher-io/vocabulary/poacher-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poacher-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/poacher-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/data-model/poacher-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poacher-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poacher-io/changelog/poacher-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poacher-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/conventions/poacher-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/poacher-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/conventions/poacher-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poacher-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/poacher-io/lifecycle/poacher-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/poacher-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/lifecycle/poacher-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poacher-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/errors/poacher-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poacher-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poacher-io/conformance/poacher-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poacher-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/poacher-io/llms/poacher-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poacher-io-llms.txt
- group: build
  href: https://artifacts.apis.io/poacher-io/mcp/poacher-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/poacher-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/poacher-io/mcp/poacher-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poacher-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poacher-io/well-known/poacher-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poacher-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/poacher-io/hosts/poacher-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poacher-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/poacher-io/integrations/poacher-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/poacher-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/poacher-io/vendors/poacher-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poacher-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/poacher-io/scopes/poacher-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/poacher-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/poacher-io/authentication/poacher-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poacher-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.poacher.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.poacher.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://app.poacher.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://app.poacher.io/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://app.poacher.io/developers/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.poacher.io/developers/changelog
- group: operate
  title: ''
  type: Support
  url: https://app.poacher.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.poacher.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.poacher.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.poacher.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poacher.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poacher.io/privacy/
- group: other
  title: ''
  type: APICatalog
  url: https://app.poacher.io/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/poacher-io/security/poacher-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poacher-io-domain-security.yml
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.poacher.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.poacher.io/privacy/
created: '2026-12-25'
description: Poacher watches websites for new listings that match a saved search - marketplaces, shops, booking and reservation sites, RSS feeds - and sends the matches to email, Slack, Discord, ntfy, text messages or browser notifications. Developers and AI assistants reach it through a REST API at app.poacher.io/api/v1 with scoped bearer keys or OAuth 2.1 with PKCE, and a remote MCP server at app.poacher.io/mcp whose tools each map to a REST twin; paid previews, checks and monitoring use quote-then-approve flows with idempotency keys and spending ceilings. Signup is currently limited to invited testers. Poacher is operated by Exitus Holding, LLC.
image: https://www.poacher.io/favicon.ico
json_schemas:
- name: BillingResponse
  property_count: 1
  slug: poacher-io-billing-response
- name: CopyPreviewRequest
  property_count: 4
  slug: poacher-io-copy-preview-request
- name: EditPreviewRequest
  property_count: 4
  slug: poacher-io-edit-preview-request
- name: RepairsResponse
  property_count: 1
  slug: poacher-io-repairs-response
- name: SharedAlertResponse
  property_count: 1
  slug: poacher-io-shared-alert-response
- name: StatementResponse
  property_count: 1
  slug: poacher-io-statement-response
jsonld:
- class_count: 54
  name: Poacher Io Context
  property_count: 103
  slug: poacher-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.poacher.io requiring OAuth; 66 tools listed.
  name: Poacher MCP Server
  slug: poacher-mcp-server
modified: '2026-12-25'
name: Poacher
nav: Providers
network: true
overview: 'Poacher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Channels API, Discover API, Edit alerts API, and 6 more. Tagged areas include Company, Alerts, Monitoring, Notification, and Listings.


  The Poacher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Poacher''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: Poacher Plans Pricing
  plan_count: 1
  slug: poacher-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 7
  name: Poacher Rate Limits
  slug: poacher-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Poacher API Rules
  rule_count: 76
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 7
  slug: poacher-io-rules
scopes:
- name: Poacher Scopes
  scope_count: 7
  slug: poacher-io-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 82.1
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Poacher Authentication
  slug: poacher-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Poacher Domain Security
  slug: poacher-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: poacher-io-create-alert
  slug: poacher-io-create-alert
  url: https://artifacts.apis.io/poacher-io/skills/poacher-io-create-alert.md
- name: poacher-io-manage-channels
  slug: poacher-io-manage-channels
  url: https://artifacts.apis.io/poacher-io/skills/poacher-io-manage-channels.md
- name: poacher-io-read-results
  slug: poacher-io-read-results
  url: https://artifacts.apis.io/poacher-io/skills/poacher-io-read-results.md
- name: poacher-io-run-paid-check
  slug: poacher-io-run-paid-check
  url: https://artifacts.apis.io/poacher-io/skills/poacher-io-run-paid-check.md
slug: poacher-io
tags:
- Company
- Alerts
- Monitoring
- Notification
- Listings
- Marketplace
- MCP
- Web Scraping
website: https://www.poacher.io/
---
