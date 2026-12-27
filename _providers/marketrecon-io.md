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
    idempotency: derived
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 4
  name: MarketRecon Agentic Access
  operation_count: 103
  slug: marketrecon-io-agentic-access
  summary_line: 103 operations · 45 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'A free remote MCP server that needs no account: eight read-only tools answer who competes with a company, what it documents, how two companies compare, who ships a capability, market maps, quoted cust'
  name: MarketRecon Open MCP Server
  slug: marketrecon-open-mcp
- description: The authenticated remote MCP server for MarketRecon account holders, configured in Claude Code, Cursor or any MCP client with an API key as a bearer token, so an agent can read the caller's own market
  name: MarketRecon Account MCP Server
  slug: marketrecon-account-mcp
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The api-keys API from MarketRecon, for api-keys.
  name: MarketRecon API Keys API
  slug: marketrecon-io-api-keys-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The auth API from MarketRecon, for auth.
  name: MarketRecon Auth API
  slug: marketrecon-io-auth-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The chat API from MarketRecon, for chat.
  name: MarketRecon Chat API
  slug: marketrecon-io-chat-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The context API from MarketRecon, for context.
  name: MarketRecon Context API
  slug: marketrecon-io-context-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The data API from MarketRecon, for data.
  name: MarketRecon Data API
  slug: marketrecon-io-data-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The deals API from MarketRecon, for deals.
  name: MarketRecon Deals API
  slug: marketrecon-io-deals-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The decisions API from MarketRecon, for decisions.
  name: MarketRecon Decisions API
  slug: marketrecon-io-decisions-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The directory API from MarketRecon, for directory.
  name: MarketRecon Directory API
  slug: marketrecon-io-directory-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The enrich API from MarketRecon, for enrich.
  name: MarketRecon Enrich API
  slug: marketrecon-io-enrich-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The events API from MarketRecon, for events.
  name: MarketRecon Events API
  slug: marketrecon-io-events-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The feedback API from MarketRecon, for feedback.
  name: MarketRecon Feedback API
  slug: marketrecon-io-feedback-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The graph API from MarketRecon, for graph.
  name: MarketRecon Graph API
  slug: marketrecon-io-graph-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The growth API from MarketRecon, for growth.
  name: MarketRecon Growth API
  slug: marketrecon-io-growth-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The Health API from MarketRecon, for health.
  name: MarketRecon Health API
  slug: marketrecon-io-health-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The monitors API from MarketRecon, for monitors.
  name: MarketRecon Monitors API
  slug: marketrecon-io-monitors-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The reports API from MarketRecon, for reports.
  name: MarketRecon Reports API
  slug: marketrecon-io-reports-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The scan API from MarketRecon, for scan.
  name: MarketRecon Scan API
  slug: marketrecon-io-scan-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The sources API from MarketRecon, for sources.
  name: MarketRecon Sources API
  slug: marketrecon-io-sources-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The stripe API from MarketRecon, for stripe.
  name: MarketRecon Stripe API
  slug: marketrecon-io-stripe-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The trust API from MarketRecon, for trust.
  name: MarketRecon Trust API
  slug: marketrecon-io-trust-api
- baseURL: https://api.marketrecon.io
  baseurl_source: declared
  description: The .well Known API from MarketRecon, for .well known.
  name: MarketRecon .well Known API
  slug: marketrecon-io-well-known-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/marketrecon-io/agentic-access/marketrecon-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketrecon-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/marketrecon-io/rate-limits/marketrecon-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketrecon-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketrecon-io/plans/marketrecon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketrecon-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketrecon-io/rules/marketrecon-io-rules.yml
  title: ''
  type: Spectral
  url: rules/marketrecon-io-rules.yml
- group: design
  href: https://artifacts.apis.io/marketrecon-io/json-ld/marketrecon-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketrecon-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketrecon-io/vocabulary/marketrecon-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketrecon-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marketrecon-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marketrecon-io/data-model/marketrecon-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketrecon-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketrecon-io/conventions/marketrecon-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/marketrecon-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/marketrecon-io/conventions/marketrecon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketrecon-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/marketrecon-io/scopes/marketrecon-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/marketrecon-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/marketrecon-io/errors/marketrecon-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketrecon-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketrecon-io/conformance/marketrecon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketrecon-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/marketrecon-io/overlays/marketrecon-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketrecon-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/marketrecon-io/mcp/marketrecon-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/marketrecon-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/marketrecon-io/well-known/marketrecon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketrecon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketrecon-io/hosts/marketrecon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marketrecon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/marketrecon-io/integrations/marketrecon-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/marketrecon-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marketrecon-io/vendors/marketrecon-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marketrecon-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/marketrecon-io/authentication/marketrecon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketrecon-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.marketrecon.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketrecon.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marketrecon.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marketrecon.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.marketrecon.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.marketrecon.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.marketrecon.io/login?mode=signup
- group: start
  title: ''
  type: Login
  url: https://www.marketrecon.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://api.marketrecon.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.marketrecon.io/assistant
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.marketrecon.io/privacy
- group: auth
  href: https://artifacts.apis.io/marketrecon-io/security/marketrecon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketrecon-io-domain-security.yml
created: '2026-12-25'
description: 'MarketRecon is a UK-operated competitive intelligence service for product teams: give it a website or an idea and it identifies the competitors, reads their sites, documentation, pricing and changelogs plus third-party reviews and discussions, and assembles a sourced dashboard in which every claim links to the page it came from and the date it was read. It keeps watching the market weekly, maintains a shared market graph of companies and capabilities, exposes a bearer-authenticated REST API (FastAPI, OpenAPI 3.1) behind its web app, and publishes a free, no-account remote MCP server plus an authenticated MCP server so AI assistants can query the mapped markets.'
json_schemas:
- name: GrowthScanRequest
  property_count: 12
  slug: marketrecon-io-growth-scan-request
- name: ProductContextRequest
  property_count: 6
  slug: marketrecon-io-product-context-request
- name: ScanRequest
  property_count: 15
  slug: marketrecon-io-scan-request
- name: ScanResults
  property_count: 9
  slug: marketrecon-io-scan-results
- name: ScanStatusResponse
  property_count: 15
  slug: marketrecon-io-scan-status-response
- name: ScoutPreviewRequest
  property_count: 6
  slug: marketrecon-io-scout-preview-request
jsonld:
- class_count: 42
  name: Marketrecon Io Context
  property_count: 152
  slug: marketrecon-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.marketrecon.io over streamable HTTP; 8 tools listed.
  name: MarketRecon MCP Server
  slug: marketrecon-open
modified: '2026-12-25'
name: MarketRecon
nav: Providers
network: true
overview: 'MarketRecon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including API Keys API, Auth API, Chat API, and 20 more. Tagged areas include Company, Competitive Intelligence, Market Research, MCP, and AI Agents.


  The MarketRecon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketRecon''s developer surface includes authentication, pricing, engineering blog, support, signup flow, API reference, documentation, and 25 more developer resources.'
plans:
- name: MarketRecon Plans Pricing
  plan_count: 4
  slug: marketrecon-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: MarketRecon Rate Limits
  slug: marketrecon-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MarketRecon API Rules
  rule_count: 49
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 8
  slug: marketrecon-io-rules
scopes:
- name: MarketRecon Scopes
  scope_count: 3
  slug: marketrecon-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 36.6
    discoverability: 65.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: MarketRecon Authentication
  slug: marketrecon-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MarketRecon Domain Security
  slug: marketrecon-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: query-market-graph
  slug: marketrecon-io-query-market-graph
  url: https://artifacts.apis.io/marketrecon-io/skills/marketrecon-io-query-market-graph.md
- name: run-market-scan
  slug: marketrecon-io-run-market-scan
  url: https://artifacts.apis.io/marketrecon-io/skills/marketrecon-io-run-market-scan.md
- name: watch-competitors
  slug: marketrecon-io-watch-competitors
  url: https://artifacts.apis.io/marketrecon-io/skills/marketrecon-io-watch-competitors.md
slug: marketrecon-io
tags:
- Company
- Competitive Intelligence
- Market Research
- MCP
- AI Agents
- Product Management
- Software-as-a-Service
website: https://www.marketrecon.io/
---
