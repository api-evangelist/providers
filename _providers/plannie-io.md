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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: Plannie Agentic Access
  operation_count: 75
  slug: plannie-io-agentic-access
  summary_line: 75 operations · 57 acting
api_count: 1
apis:
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: 'The household activity feed: an audit trail of changes with actor attribution (app member or API key). Scope: `activity.read`.'
  name: Plannie Activity API
  slug: plannie-io-activity-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: 'Recurring check-in prompts family members answer (mood, gratitude, …). Scopes: `checkins.read` / `checkins.write`.'
  name: Plannie Check Ins API
  slug: plannie-io-check-ins-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: Recurring chores with per-member assignments and star values. Read-only through the API (`chores.read`); chores are managed and completed in the app.
  name: Plannie Chores API
  slug: plannie-io-chores-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: 'Calendar events on the family calendar, including recurring events. Busy-only calendars come back masked (`privacy: "busy"`) for API keys, except a connected assistant acting for that calendar''s owner'
  name: Plannie Events API
  slug: plannie-io-events-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: 'The family document library ("Files"): folders, Latest uploads (unfiled files that expire unless kept into a folder), starred files, search, signed download URLs, uploads and a base64 ingest shortcut '
  name: Plannie Files API
  slug: plannie-io-files-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: Lists (grocery, packing, notes) with sections and blocks — checklist items, headings, text, dividers and photos. Text blocks carry a `contentFormat` (`plain` or `md`); photo blocks carry a read-only `
  name: Plannie Lists API
  slug: plannie-io-lists-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: 'The weekly meal plan: breakfast, lunch, dinner and snack slots per day. Scopes: `meals.read` / `meals.write`.'
  name: Plannie Meals API
  slug: plannie-io-meals-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: Read-only household member directory — use it to resolve the member ids referenced by events, tasks, chores and check-ins. Available to any valid key, no scope required.
  name: Plannie Members API
  slug: plannie-io-members-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: 'The household recipe box that meal planning draws from. Scopes: `meals.read` / `meals.write`.'
  name: Plannie Recipes API
  slug: plannie-io-recipes-api
- baseURL: https://api.plannie.io
  baseurl_source: declared
  description: 'The older family task board, which the Plannie app no longer shows. For to-dos people will see, add `task` blocks to a list (see `lists`). Scopes: `tasks.read` / `tasks.write`.'
  name: Plannie Tasks API
  slug: plannie-io-tasks-api
artifact_total: 19
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://api.plannie.io/mcp
- group: agent
  href: https://artifacts.apis.io/plannie-io/agentic-access/plannie-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plannie-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plannie-io/plans/plannie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plannie-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/rules/plannie-io-rules.yml
  title: ''
  type: Spectral
  url: rules/plannie-io-rules.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/vocabulary/plannie-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plannie-io-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/plannie-io/changelog/plannie-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plannie-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/conventions/plannie-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plannie-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/conventions/plannie-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plannie-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/plannie-io/security/plannie-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/plannie-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/lifecycle/plannie-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plannie-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/errors/plannie-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/plannie-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/errors/plannie-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plannie-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plannie-io/conformance/plannie-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plannie-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/plannie-io/overlays/plannie-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plannie-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/plannie-io/llms/plannie-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plannie-io-llms.txt
- group: build
  href: https://artifacts.apis.io/plannie-io/mcp/plannie-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plannie-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/plannie-io/well-known/plannie-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plannie-io-security.txt
- group: agent
  href: https://artifacts.apis.io/plannie-io/well-known/plannie-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plannie-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/plannie-io/hosts/plannie-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plannie-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/plannie-io/integrations/plannie-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plannie-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plannie-io/vendors/plannie-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plannie-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/plannie-io/packages/plannie-io-packages.yml
  title: ''
  type: SDKs
  url: packages/plannie-io-packages.yml
- group: build
  href: https://artifacts.apis.io/plannie-io/packages/plannie-io-packages.yml
  title: ''
  type: Packages
  url: packages/plannie-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/plannie-io/authentication/plannie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plannie-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plannie-io/scopes/plannie-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plannie-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/plannie-io/security/plannie-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plannie-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plannie-io/security/plannie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plannie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plannie.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plannie.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://api.plannie.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://plannie.io/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://plannie.io/help/getting-started/guided-setup/
- group: operate
  title: ''
  type: Support
  url: https://plannie.io/help/
- group: operate
  title: ''
  type: Contact
  url: https://plannie.io/contact/
- group: company
  title: ''
  type: About
  url: https://plannie.io/about/
- group: company
  title: ''
  type: Blog
  url: https://plannie.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://plannie.io/blog/releases/
- group: company
  title: ''
  type: Newsroom
  url: https://plannie.io/press/
- group: operate
  title: ''
  type: Roadmap
  url: https://plannie.io/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://plannie.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plannie.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plannie.io/legal/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://plannie.io/llms.txt
created: '2026-12-25'
description: Plannie is a shared family calendar and household organiser built by a small team in Stockholm, Sweden. Families use it for colour-coded plans, two-way Google, Outlook and Apple calendar sync, chores, meal planning, shared grocery and to-do lists, and an AI family assistant. For developers, Plannie publishes a remote MCP server so ChatGPT, Claude, Cursor and other MCP clients can connect to a family's Plannie via OAuth or a scoped API key, alongside an open REST API with a public API reference.
image: https://plannie.io/og/og-default.png
layout: provider
mcp_servers:
- description: ''
  name: Plannie MCP Server
  slug: mcp
modified: '2026-12-25'
name: Plannie
nav: Providers
network: true
overview: 'Plannie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activity API, Check Ins API, Chores API, and 7 more. Tagged areas include Company, Family Calendar, Calendar Sync, Household Organization, and Productivity.


  The Plannie catalog on APIs.io includes 1 Spectral governance ruleset.


  Plannie''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: Plannie Plans Pricing
  plan_count: 3
  slug: plannie-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Plannie Rate Limits
  slug: plannie-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Plannie API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 2
  slug: plannie-io-rules
scopes:
- name: Plannie Scopes
  scope_count: 13
  slug: plannie-io-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.68
      facet: regulatory
      mean: 17.9
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.11
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 58.8
    developer_ergonomics: 62.8
    discoverability: 86.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plannie Authentication
  slug: plannie-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Plannie Domain Security
  slug: plannie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Plannie Vulnerability Disclosure
  slug: plannie-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: plannie-io
tags:
- Company
- Family Calendar
- Calendar Sync
- Household Organization
- Productivity
- MCP
- AI Assistant
website: https://plannie.io/
---
