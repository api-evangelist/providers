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
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PinnFeed Agentic Access
  operation_count: 13
  slug: pinnfeed-io-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server (Streamable HTTP, spec 2025-06-18) that exposes PinnFeed odds data to AI assistants through tools for account, sports, event search, live and prematch odds,
  name: PinnFeed MCP Server
  slug: pinnfeed-mcp-server
- description: 'WebSocket stream of real-time Pinnacle odds deltas with welcome, subscribe, snapshot, ping (feed freshness) and server_restart frames; available from the Builder plan upward. Clients connect with wss:'
  name: PinnFeed WebSocket Stream
  slug: pinnfeed-websocket
- baseURL: https://pinnfeed.io
  baseurl_source: declared
  description: Key and plan metadata
  name: PinnFeed Account API
  slug: pinnfeed-io-account-api
- baseURL: https://pinnfeed.io
  baseurl_source: declared
  description: Historical closing odds (Builder and above)
  name: PinnFeed Closing lines API
  slug: pinnfeed-io-closing-lines-api
- baseURL: https://pinnfeed.io
  baseurl_source: declared
  description: Model Context Protocol (Streamable HTTP)
  name: PinnFeed MCP API
  slug: pinnfeed-io-mcp-api
- baseURL: https://pinnfeed.io
  baseurl_source: declared
  description: Sports, events, markets, drops
  name: PinnFeed Odds API
  slug: pinnfeed-io-odds-api
- baseURL: https://pinnfeed.io
  baseurl_source: declared
  description: First prematch price PinnFeed recorded for each line (Builder and above).
  name: PinnFeed Opening lines API
  slug: pinnfeed-io-opening-lines-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/pinnfeed-io/agentic-access/pinnfeed-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinnfeed-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pinnfeed-io/rate-limits/pinnfeed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinnfeed-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinnfeed-io/plans/pinnfeed-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinnfeed-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/rules/pinnfeed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pinnfeed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/json-ld/pinnfeed-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinnfeed-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/vocabulary/pinnfeed-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinnfeed-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pinnfeed-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/data-model/pinnfeed-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinnfeed-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pinnfeed-io/changelog/pinnfeed-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pinnfeed-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/conventions/pinnfeed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinnfeed-io-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pinnfeed.io/health
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/lifecycle/pinnfeed-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pinnfeed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/errors/pinnfeed-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinnfeed-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinnfeed-io/conformance/pinnfeed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinnfeed-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinnfeed-io/llms/pinnfeed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinnfeed-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pinnfeed-io/mcp/pinnfeed-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pinnfeed-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pinnfeed-io/mcp/pinnfeed-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pinnfeed-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pinnfeed-io/well-known/pinnfeed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinnfeed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinnfeed-io/hosts/pinnfeed-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pinnfeed-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pinnfeed-io/integrations/pinnfeed-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pinnfeed-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/pinnfeed-io/packages/pinnfeed-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pinnfeed-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pinnfeed-io/packages/pinnfeed-io-packages.yml
  title: ''
  type: Packages
  url: packages/pinnfeed-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pinnfeed-io/authentication/pinnfeed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinnfeed-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pinnfeed-io/security/pinnfeed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinnfeed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinnfeed.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pinnfeed.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pinnfeed.io/docs/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://pinnfeed.io/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://pinnfeed.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://pinnfeed.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pinnfeed
- group: start
  title: ''
  type: SignUp
  url: https://pinnfeed.io/signup
- group: start
  title: ''
  type: Login
  url: https://pinnfeed.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinnfeed.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinnfeed.io/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://pinnfeed.io/postman/pinnfeed.postman_collection.json
- group: operate
  title: ''
  type: Support
  url: mailto:support@pinnfeed.io
- group: company
  title: ''
  type: Blog
  url: https://pinnfeed-io.hashnode.dev
- group: company
  title: ''
  type: Twitter
  url: https://x.com/PinnFeed
- group: operate
  title: ''
  type: FAQ
  url: https://pinnfeed.io/faq
- group: company
  title: ''
  type: About
  url: https://pinnfeed.io/about
- group: build
  title: ''
  type: Examples
  url: https://pinnfeed.io/docs/examples
- group: build
  title: ''
  type: Integrations
  url: https://pinnfeed.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pinnfeed.io/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://pinnfeed.io/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://pinnfeed.io/legal/privacy
created: '2026-12-25'
description: PinnFeed (pinnfeed.io) is a self-serve developer API for real-time Pinnacle sports betting odds. It serves normalized REST snapshots of events and markets, a WebSocket stream of price deltas, no-vig fair prices, dropping-odds alerts, and opening and closing-line history for closing-line-value analysis, plus a hosted Streamable HTTP MCP server for AI assistants. Authentication is a ps_live_ API key; a free REST tier is delayed 30 seconds and paid plans are real time. PinnFeed is independent and not affiliated with Pinnacle.
image: https://pinnfeed.io/og/default.png
json_schemas:
- name: Account
  property_count: 4
  slug: pinnfeed-io-account
- name: ClosingRecord
  property_count: 8
  slug: pinnfeed-io-closing-record
- name: Drop
  property_count: 18
  slug: pinnfeed-io-drop
- name: Event
  property_count: 17
  slug: pinnfeed-io-event
jsonld:
- class_count: 8
  name: Pinnfeed Io Context
  property_count: 52
  slug: pinnfeed-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pinnfeed.io over streamable HTTP requiring an API key; 9 tools listed.
  name: PinnFeed MCP Server
  slug: pinnfeed
modified: '2026-12-25'
name: PinnFeed
nav: Providers
network: true
overview: 'PinnFeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Closing lines API, MCP API, and 4 more. Tagged areas include Company, Sports Betting, Odds, Sports Data, and Real-Time.


  The PinnFeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PinnFeed''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 39 more developer resources.'
plans:
- name: PinnFeed Plans Pricing
  plan_count: 5
  slug: pinnfeed-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 10
  name: PinnFeed Rate Limits
  slug: pinnfeed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: PinnFeed API Rules
  rule_count: 70
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 3
  slug: pinnfeed-io-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.06
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.4
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PinnFeed Authentication
  slug: pinnfeed-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: PinnFeed Domain Security
  slug: pinnfeed-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: pinnfeed-closing-line-value
  slug: pinnfeed-io-closing-line-value
  url: https://artifacts.apis.io/pinnfeed-io/skills/pinnfeed-io-closing-line-value.md
- name: pinnfeed-live-odds-and-drops
  slug: pinnfeed-io-live-odds-and-drops
  url: https://artifacts.apis.io/pinnfeed-io/skills/pinnfeed-io-live-odds-and-drops.md
slug: pinnfeed-io
tags:
- Company
- Sports Betting
- Odds
- Sports Data
- Real-Time
- WebSocket
- MCP
website: https://pinnfeed.io/
---
