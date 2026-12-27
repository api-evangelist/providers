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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AppSigma Agentic Access
  operation_count: 22
  slug: appsigma-io-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing every App Store API endpoint as a read-only MCP tool, billed in credits like the REST call. Clients sign in through AppSigma OAuth or send an API key; the de
  name: AppSigma App Store Data MCP Server
  slug: app-store-data-mcp
- description: 'Remote OAuth-protected MCP server over your own AppSigma organization: tracked apps, keywords, position changes, competitors, store activity and review insights, with tools to track apps and add keywo'
  name: AppSigma Account MCP Server
  slug: account-mcp
- baseURL: https://api.appsigma.io/v1
  baseurl_source: declared
  description: Look up any iOS app on the Apple App Store by its numeric ID, or paginate the catalog with rich filters (genre, device, price range, release window, ad-supported, in-app purchases, achievements, etc.)
  name: AppSigma Applications API
  slug: appsigma-io-applications-api
- baseURL: https://api.appsigma.io/v1
  baseurl_source: declared
  description: 'App Store chart data: who''s #1 right now, and how positions moved over time. Three chart types are supported — Top **Free**, Top **Paid**, and Top **Grossing** — and you can filter by Apple genre ID ('
  name: AppSigma Charts API
  slug: appsigma-io-charts-api
- baseURL: https://api.appsigma.io/v1
  baseurl_source: declared
  description: App Store developer (publisher) profiles. Resolve the studio behind any app, then list every other app they ship and every in-app event they're running. Useful for portfolio analysis, identifying seri
  name: AppSigma Developers API
  slug: appsigma-io-developers-api
- baseURL: https://api.appsigma.io/v1
  baseurl_source: declared
  description: Apple's hand-picked editorial content — the "Today" stories, app collections, and curated lists Apple surfaces inside the App Store. Editorial coverage is one of the strongest signals in App Store dis
  name: AppSigma Editorial Items API
  slug: appsigma-io-editorialitems-api
- baseURL: https://api.appsigma.io/v1
  baseurl_source: declared
  description: 'In-app events — Apple''s product surface for time-bound, in-app content (live competitions, premieres, season launches, special offers). Each event has start / end / promotion-start dates, a title and '
  name: AppSigma Events API
  slug: appsigma-io-events-api
- baseURL: https://api.appsigma.io/v1
  baseurl_source: declared
  description: 'Free-text search over the App Store, proxying Apple''s iTunes Search API. Returns the same ranked result list a user would see when typing the query into the App Store, including any sponsored ("ads") '
  name: AppSigma Search API
  slug: appsigma-io-search-api
- baseURL: https://api.appsigma.io/v1
  baseurl_source: declared
  description: 'Self-service visibility into your own API key: plan, subscription status, credit balance, and a day-by-day burn history. Unlike every other endpoint in this API, `GET /usage` is never billed.'
  name: AppSigma Usage API
  slug: appsigma-io-usage-api
artifact_total: 26
common:
- group: build
  href: https://artifacts.apis.io/appsigma-io/integrations/appsigma-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/appsigma-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/appsigma-io/agentic-access/appsigma-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appsigma-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/appsigma-io/rate-limits/appsigma-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appsigma-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appsigma-io/plans/appsigma-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appsigma-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appsigma-io/rules/appsigma-io-rules.yml
  title: ''
  type: Spectral
  url: rules/appsigma-io-rules.yml
- group: design
  href: https://artifacts.apis.io/appsigma-io/json-ld/appsigma-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appsigma-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/appsigma-io/vocabulary/appsigma-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appsigma-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appsigma-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appsigma-io/data-model/appsigma-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appsigma-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/appsigma-io/conventions/appsigma-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appsigma-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/appsigma-io/sandbox/appsigma-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/appsigma-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/appsigma-io/scopes/appsigma-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/appsigma-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/appsigma-io/lifecycle/appsigma-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appsigma-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/appsigma-io/errors/appsigma-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appsigma-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appsigma-io/conformance/appsigma-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appsigma-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appsigma-io/llms/appsigma-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appsigma-io-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/appsigma-io/llms/appsigma-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appsigma-io-llms.txt
- group: build
  href: https://artifacts.apis.io/appsigma-io/mcp/appsigma-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/appsigma-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/appsigma-io/mcp/appsigma-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appsigma-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/appsigma-io/well-known/appsigma-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appsigma-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/appsigma-io/hosts/appsigma-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/appsigma-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/appsigma-io/vendors/appsigma-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/appsigma-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/appsigma-io/authentication/appsigma-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appsigma-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appsigma-io/security/appsigma-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appsigma-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appsigma.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://appsigma.io/app-store-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appsigma.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.appsigma.io/
- group: company
  title: ''
  type: Blog
  url: https://appsigma.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appsigma-io
- group: commercial
  title: ''
  type: Pricing
  url: https://appsigma.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://appsigma.io/login
- group: start
  title: ''
  type: Login
  url: https://appsigma.io/login
- group: operate
  title: ''
  type: Support
  url: https://appsigma.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appsigma.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appsigma.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/appsigmaio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://appsigma.io/privacy
created: '2026-12-24'
description: AppSigma offers App Store analytics for developers, providing daily keyword position tracking, competitor gap analysis, review insights, and chart history through a dashboard, REST API, and MCP server. It integrates with AI agents such as Claude, ChatGPT, and Cursor to automate keyword recommendations and subtitle rewrites. The service includes a free plan for one app and five keywords, with paid plans expanding app, keyword, and team limits.
image: https://appsigma.io/og-default.png
json_schemas:
- name: Application
  property_count: 39
  slug: appsigma-io-application
- name: ApplicationShort
  property_count: 17
  slug: appsigma-io-application-short
- name: EditorialItem
  property_count: 13
  slug: appsigma-io-editorial-item
- name: Event
  property_count: 12
  slug: appsigma-io-event
- name: Review
  property_count: 12
  slug: appsigma-io-review
- name: UsageStats
  property_count: 7
  slug: appsigma-io-usage-stats
jsonld:
- class_count: 32
  name: Appsigma Io Context
  property_count: 118
  slug: appsigma-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.appsigma.io requiring OAuth.
  name: AppSigma MCP servers
  slug: appsigma-mcp-servers
modified: '2026-12-24'
name: AppSigma
nav: Providers
network: true
overview: 'AppSigma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Charts API, Developers API, and 6 more. Tagged areas include ASO, App Store Analytics, Keyword Tracking, Review Insights, and Chart Tracking.


  The AppSigma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AppSigma''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: AppSigma Plans Pricing
  plan_count: 3
  slug: appsigma-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: AppSigma Rate Limits
  slug: appsigma-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: AppSigma API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: appsigma-io-rules
scopes:
- name: AppSigma Scopes
  scope_count: 4
  slug: appsigma-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 57.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.71
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.1
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: AppSigma Authentication
  slug: appsigma-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: AppSigma Domain Security
  slug: appsigma-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: aso-teardown
  slug: appsigma-io-aso-teardown
  url: https://artifacts.apis.io/appsigma-io/skills/appsigma-io-aso-teardown.md
- name: track-top-charts
  slug: appsigma-io-track-top-charts
  url: https://artifacts.apis.io/appsigma-io/skills/appsigma-io-track-top-charts.md
slug: appsigma-io
tags:
- ASO
- App Store Analytics
- Keyword Tracking
- Review Insights
- Chart Tracking
- AI Agents
website: https://appsigma.io/
---
