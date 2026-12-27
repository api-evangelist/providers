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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 3
  name: GramGPT Agentic Access
  operation_count: 158
  slug: gramgpt-io-agentic-access
  summary_line: 158 operations · 103 acting · 3 human-in-the-loop
api_count: 3
apis:
- description: Remote MCP server (Streamable HTTP) exposing the same tool surface as the REST tool route, authenticated with the same Bearer API key or OAuth 2.0 with PKCE.
  name: GramGPT MCP Server
  slug: gramgpt-mcp-server
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The accounts API from GramGPT, for accounts.
  name: GramGPT Accounts API
  slug: gramgpt-io-accounts-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The blacklists API from GramGPT, for blacklists.
  name: GramGPT Blacklists API
  slug: gramgpt-io-blacklists-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The history API from GramGPT, for history.
  name: GramGPT History API
  slug: gramgpt-io-history-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The marketplace API from GramGPT, for marketplace.
  name: GramGPT Marketplace API
  slug: gramgpt-io-marketplace-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The me API from GramGPT, for me.
  name: GramGPT Me API
  slug: gramgpt-io-me-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The media API from GramGPT, for media.
  name: GramGPT Media API
  slug: gramgpt-io-media-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The meta API from GramGPT, for meta.
  name: GramGPT Meta API
  slug: gramgpt-io-meta-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The parsing API from GramGPT, for parsing.
  name: GramGPT Parsing API
  slug: gramgpt-io-parsing-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The photos API from GramGPT, for photos.
  name: GramGPT Photos API
  slug: gramgpt-io-photos-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The prompts API from GramGPT, for prompts.
  name: GramGPT Prompts API
  slug: gramgpt-io-prompts-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The proxies API from GramGPT, for proxies.
  name: GramGPT Proxies API
  slug: gramgpt-io-proxies-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The reminder-templates API from GramGPT, for reminder-templates.
  name: GramGPT Reminder Templates API
  slug: gramgpt-io-reminder-templates-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The stats API from GramGPT, for stats.
  name: GramGPT Stats API
  slug: gramgpt-io-stats-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The tasks API from GramGPT, for tasks.
  name: GramGPT Tasks API
  slug: gramgpt-io-tasks-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The tools API from GramGPT, for tools.
  name: GramGPT Tools API
  slug: gramgpt-io-tools-api
- baseURL: https://gramgpt.io
  baseurl_source: declared
  description: The webhooks API from GramGPT, for webhooks.
  name: GramGPT Webhooks API
  slug: gramgpt-io-webhooks-api
artifact_total: 38
asyncapis:
- description: ''
  name: Gramgpt Io Webhooks
  slug: gramgpt-io-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.gramgpt.io/
- group: agent
  href: https://artifacts.apis.io/gramgpt-io/agentic-access/gramgpt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gramgpt-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gramgpt-io/rate-limits/gramgpt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gramgpt-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gramgpt-io/plans/gramgpt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gramgpt-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/rules/gramgpt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gramgpt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/json-ld/gramgpt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gramgpt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gramgpt-io/vocabulary/gramgpt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gramgpt-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gramgpt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/asyncapi/gramgpt-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gramgpt-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/data-model/gramgpt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gramgpt-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gramgpt-io/changelog/gramgpt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gramgpt-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/conventions/gramgpt-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gramgpt-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/conventions/gramgpt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gramgpt-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gramgpt-io/security/gramgpt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gramgpt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gramgpt-io/scopes/gramgpt-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gramgpt-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/lifecycle/gramgpt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gramgpt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/errors/gramgpt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gramgpt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gramgpt-io/conformance/gramgpt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gramgpt-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/gramgpt-io/overlays/gramgpt-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gramgpt-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gramgpt-io/llms/gramgpt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gramgpt-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gramgpt-io/mcp/gramgpt-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gramgpt-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gramgpt-io/mcp/gramgpt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gramgpt-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gramgpt-io/well-known/gramgpt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gramgpt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gramgpt-io/hosts/gramgpt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gramgpt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gramgpt-io/integrations/gramgpt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gramgpt-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gramgpt-io/vendors/gramgpt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gramgpt-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gramgpt-io/packages/gramgpt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gramgpt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gramgpt-io/packages/gramgpt-io-packages.yml
  title: ''
  type: Packages
  url: packages/gramgpt-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://gramgpt.io/security
- group: company
  title: ''
  type: Website
  url: https://gramgpt.io/
- group: auth
  href: https://artifacts.apis.io/gramgpt-io/authentication/gramgpt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gramgpt-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gramgpt-io/security/gramgpt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gramgpt-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://gramgpt.io/api/v1/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://gramgpt.io/en/prices
- group: company
  title: ''
  type: Blog
  url: https://gramgpt.io/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gramgpt
- group: start
  title: ''
  type: SignUp
  url: https://gramgpt.io/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gramgpt.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gramgpt.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://gramgpt.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gramgpt.io/privacy
created: '2026-12-25'
description: 'GramGPT is a cloud AI automation platform for Telegram, operated by OsOO "Market Link" (Bishkek, Kyrgyz Republic): it manages fleets of Telegram accounts and runs modules for audience parsing, AI commenting, chatting and dialogs, account warming, mass reactions, story views, inviting and DM/group broadcasts, plus an account and proxy marketplace. Its Public API v1 (beta) exposes the panel actions as REST endpoints and as a remote MCP server sharing one Bearer key, with webhooks for task completion, incoming DMs and keyword matches.'
image: https://gramgpt.io/__og-image__/static/og.png
json_schemas:
- name: _Account
  property_count: 35
  slug: gramgpt-io-account
- name: LibraryPhoto
  property_count: 7
  slug: gramgpt-io-library-photo
- name: Patched_Prompt
  property_count: 22
  slug: gramgpt-io-patched-prompt
- name: Patched_WebhookUpdate
  property_count: 3
  slug: gramgpt-io-patched-webhook-update
- name: _Prompt
  property_count: 22
  slug: gramgpt-io-prompt
- name: _WebhookCreate
  property_count: 2
  slug: gramgpt-io-webhook-create
jsonld:
- class_count: 15
  name: Gramgpt Io Context
  property_count: 88
  slug: gramgpt-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at gramgpt.io over streamable HTTP requiring OAuth; 66 tools listed.
  name: GramGPT MCP server
  slug: gramgpt-mcp-server
modified: '2026-12-25'
name: GramGPT
nav: Providers
network: true
overview: 'GramGPT publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Blacklists API, History API, and 14 more. Tagged areas include Company, Telegram, Social Media Automation, Marketing Automation, and Artificial Intelligence.


  The GramGPT catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GramGPT''s developer surface includes changelog, authentication, documentation, pricing, engineering blog, signup flow, and 35 more developer resources.'
plans:
- name: GramGPT Plans Pricing
  plan_count: 16
  slug: gramgpt-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: GramGPT Rate Limits
  slug: gramgpt-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: GramGPT API Rules
  rule_count: 47
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 4
  slug: gramgpt-io-rules
scopes:
- name: GramGPT Scopes
  scope_count: 2
  slug: gramgpt-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.53
      facet: regulatory
      mean: 15.1
      score: 45.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.35
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 41.3
    discoverability: 80.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GramGPT Authentication
  slug: gramgpt-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GramGPT Domain Security
  slug: gramgpt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GramGPT Vulnerability Disclosure
  slug: gramgpt-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: account-health-check
  slug: gramgpt-io-account-health-check
  url: https://artifacts.apis.io/gramgpt-io/skills/gramgpt-io-account-health-check.md
- name: buy-accounts-marketplace
  slug: gramgpt-io-buy-accounts-marketplace
  url: https://artifacts.apis.io/gramgpt-io/skills/gramgpt-io-buy-accounts-marketplace.md
- name: run-module-with-dry-run
  slug: gramgpt-io-run-module-with-dry-run
  url: https://artifacts.apis.io/gramgpt-io/skills/gramgpt-io-run-module-with-dry-run.md
- name: webhook-setup
  slug: gramgpt-io-webhook-setup
  url: https://artifacts.apis.io/gramgpt-io/skills/gramgpt-io-webhook-setup.md
slug: gramgpt-io
tags:
- Company
- Telegram
- Social Media Automation
- Marketing Automation
- Artificial Intelligence
- MCP
- Messaging
website: https://gramgpt.io/
---
