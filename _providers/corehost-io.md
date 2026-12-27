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
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: CoreHost Agentic Access
  operation_count: 25
  slug: corehost-io-agentic-access
  summary_line: 25 operations · 9 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI agents such as Claude, ChatGPT, Claude Code and Cursor look after CoreHost apps. The /mcp endpoint signs in with OAuth 2.1 or an API token and runs acc
  name: CoreHost MCP Server
  slug: corehost-mcp-server
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: The token you are calling with.
  name: CoreHost Account API
  slug: corehost-io-account-api
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: Your apps, their live state and power controls.
  name: CoreHost Apps API
  slug: corehost-io-apps-api
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: Backups of an app's data.
  name: CoreHost Backups API
  slug: corehost-io-backups-api
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: Your prepaid balance, its ledger and your invoices.
  name: CoreHost Billing API
  slug: corehost-io-billing-api
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: Catalog and regions. No token needed.
  name: CoreHost Public API
  slug: corehost-io-public-api
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: Changes a read-and-request token asked for, waiting for the account owner's approval.
  name: CoreHost Requests API
  slug: corehost-io-requests-api
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: Per-app preferences such as update behaviour.
  name: CoreHost Settings API
  slug: corehost-io-settings-api
- baseURL: https://api.corehost.io/v1
  baseurl_source: declared
  description: Dashboard-only endpoints the corehost.io Settings page uses to manage tokens. They need a signed-in dashboard session, not an API token, and live outside `/v1`. Listed here for completeness.
  name: CoreHost Token management API
  slug: corehost-io-token-management-api
artifact_total: 28
collections:
- collection_type: postman
  name: CoreHost API
  slug: postman-corehost-io-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://corehost.io/docs/storage/backblaze-b2
- group: agent
  href: https://artifacts.apis.io/corehost-io/agentic-access/corehost-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corehost-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corehost-io/rate-limits/corehost-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corehost-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corehost-io/plans/corehost-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corehost-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/rules/corehost-io-rules.yml
  title: ''
  type: Spectral
  url: rules/corehost-io-rules.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/json-ld/corehost-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corehost-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/corehost-io/vocabulary/corehost-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corehost-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corehost-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/data-model/corehost-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corehost-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/conventions/corehost-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/corehost-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/conventions/corehost-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corehost-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corehost-io/scopes/corehost-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corehost-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/lifecycle/corehost-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corehost-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/errors/corehost-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corehost-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corehost-io/conformance/corehost-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corehost-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corehost-io/llms/corehost-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corehost-io-llms.txt
- group: build
  href: https://artifacts.apis.io/corehost-io/mcp/corehost-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/corehost-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corehost-io/mcp/corehost-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corehost-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/corehost-io/well-known/corehost-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corehost-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/corehost-io/hosts/corehost-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/corehost-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/corehost-io/integrations/corehost-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/corehost-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corehost-io/vendors/corehost-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/corehost-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/corehost-io/authentication/corehost-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corehost-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://corehost.io/
- group: auth
  href: https://artifacts.apis.io/corehost-io/security/corehost-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corehost-io-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://corehost.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://corehost.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://corehost.io/developers/api
- group: start
  title: ''
  type: Login
  url: https://corehost.io/login
- group: build
  title: ''
  type: Postman
  url: https://corehost.io/corehost-api.postman_collection.json
- group: commercial
  title: ''
  type: Pricing
  url: https://corehost.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corehost.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corehost.io/terms
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://corehost.io/aup
- group: operate
  title: ''
  type: StatusPage
  url: https://corehost.io/status
- group: operate
  title: ''
  type: Support
  url: https://corehost.io/control/tickets
- group: operate
  title: ''
  type: FAQ
  url: https://corehost.io/faq
- group: operate
  title: ''
  type: ChangeLog
  url: https://corehost.io/updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corehost
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/HP5peQfDaF
- group: agent
  title: ''
  type: LLMsTxt
  url: https://corehost.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://corehost.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://corehost.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://corehost.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://corehost.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://corehost.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://corehost.io/privacy
created: '2026-12-24'
description: CoreHost (corehost.io) is an independent managed hosting service for open-source apps such as Vaultwarden, Immich, Activepieces, NocoDB and Uptime Kuma, running each app in its own container in Australia, the United States or Poland with nightly encrypted backups, tested automatic updates and flat prepaid per-app pricing. It publishes a public REST API (OpenAPI 3.1) for listing, starting, stopping, backing up and configuring hosted apps and reading billing, scoped bearer tokens with an approval-based request access level for AI agents, and a remote MCP server for Claude, ChatGPT and Cursor.
image: https://corehost.io/images/brand/og-image.png
json_schemas:
- name: App
  property_count: 11
  slug: corehost-io-app
- name: Billing
  property_count: 8
  slug: corehost-io-billing
- name: ChangeRequest
  property_count: 12
  slug: corehost-io-change-request
- name: LedgerEntry
  property_count: 8
  slug: corehost-io-ledger-entry
- name: Me
  property_count: 2
  slug: corehost-io-me
- name: Token
  property_count: 13
  slug: corehost-io-token
jsonld:
- class_count: 18
  name: Corehost Io Context
  property_count: 76
  slug: corehost-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.corehost.io over streamable HTTP requiring OAuth; 24 tools listed.
  name: CoreHost MCP server
  slug: corehost
modified: '2026-12-24'
name: CoreHost
nav: Providers
network: true
overview: 'CoreHost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Apps API, Backups API, and 6 more. Tagged areas include Company, Hosting, Managed Hosting, Open Source, and Self-Hosting.


  The CoreHost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoreHost''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, support, FAQ, and 40 more developer resources.'
plans:
- name: CoreHost Plans Pricing
  plan_count: 6
  slug: corehost-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: CoreHost Rate Limits
  slug: corehost-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: CoreHost API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 5
  slug: corehost-io-rules
scopes:
- name: CoreHost Scopes
  scope_count: 4
  slug: corehost-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CoreHost Authentication
  slug: corehost-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: CoreHost Domain Security
  slug: corehost-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: back-up-and-restore-an-app
  slug: corehost-io-back-up-and-restore-an-app
  url: https://artifacts.apis.io/corehost-io/skills/corehost-io-back-up-and-restore-an-app.md
- name: diagnose-and-restart-an-app
  slug: corehost-io-diagnose-and-restart-an-app
  url: https://artifacts.apis.io/corehost-io/skills/corehost-io-diagnose-and-restart-an-app.md
- name: review-billing-and-invoices
  slug: corehost-io-review-billing-and-invoices
  url: https://artifacts.apis.io/corehost-io/skills/corehost-io-review-billing-and-invoices.md
slug: corehost-io
tags:
- Company
- Hosting
- Managed Hosting
- Open Source
- Self-Hosting
- Cloud
- MCP
- Backups
website: https://corehost.io/
---
