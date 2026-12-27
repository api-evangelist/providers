---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_card: conformant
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
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Birinchi Shop Agentic Access
  operation_count: 30
  slug: birinchishop-uz-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless) exposing the partner API as tools filtered by key scopes, plus developer tools for request logs and webhook debugging. Authenticates w
  name: Birinchishop Partner MCP Server
  slug: partner-mcp
- description: 'Keyless remote MCP server for shoppers: search the store catalog, read product details and delivery terms, check order status and place a cash-on-delivery order only with the shopper explicit confirma'
  name: Birinchi Shop Shopper MCP Server
  slug: shop-mcp
- description: 'Agent2Agent (A2A) shop agent with JSON-RPC and HTTP+JSON bindings: deterministic product search, product details, order status, store info and confirmed cash-on-delivery order placement.'
  name: Birinchi Shop A2A Shop Agent
  slug: a2a-shop-agent
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Account API from Birinchi Shop, for account.
  name: Birinchi Shop Account API
  slug: birinchishop-uz-account-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: Meta (Facebook/Instagram) ad campaigns. Spending-increasing actions require the partner's confirmation.
  name: Birinchi Shop Ads API
  slug: birinchishop-uz-ads-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: AI manager recommendations and order sale chance.
  name: Birinchi Shop AI API
  slug: birinchishop-uz-ai-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Events API from Birinchi Shop, for events.
  name: Birinchi Shop Events API
  slug: birinchishop-uz-events-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Links API from Birinchi Shop, for links.
  name: Birinchi Shop Links API
  slug: birinchishop-uz-links-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Meta API from Birinchi Shop, for meta.
  name: Birinchi Shop Meta API
  slug: birinchishop-uz-meta-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Offers API from Birinchi Shop, for offers.
  name: Birinchi Shop Offers API
  slug: birinchishop-uz-offers-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Orders API from Birinchi Shop, for orders.
  name: Birinchi Shop Orders API
  slug: birinchishop-uz-orders-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: Test mode helpers. Work only with a test key (bsk_test_...).
  name: Birinchi Shop Sandbox API
  slug: birinchishop-uz-sandbox-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Stats API from Birinchi Shop, for stats.
  name: Birinchi Shop Stats API
  slug: birinchishop-uz-stats-api
- baseURL: https://birinchishop.uz/api/v1
  baseurl_source: declared
  description: The Webhooks API from Birinchi Shop, for webhooks.
  name: Birinchi Shop Webhooks API
  slug: birinchishop-uz-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Birinchishop Uz Webhooks
  slug: birinchishop-uz-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/birinchishop-uz/agentic-access/birinchishop-uz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/birinchishop-uz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/birinchishop-uz/rate-limits/birinchishop-uz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/birinchishop-uz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/birinchishop-uz/plans/birinchishop-uz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/birinchishop-uz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/rules/birinchishop-uz-rules.yml
  title: ''
  type: Spectral
  url: rules/birinchishop-uz-rules.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/json-ld/birinchishop-uz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/birinchishop-uz-context.jsonld
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/vocabulary/birinchishop-uz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/birinchishop-uz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/birinchishop-uz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/asyncapi/birinchishop-uz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/birinchishop-uz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/data-model/birinchishop-uz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/birinchishop-uz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/birinchishop-uz/changelog/birinchishop-uz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/birinchishop-uz-changelog.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/conventions/birinchishop-uz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/birinchishop-uz-conventions.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/conventions/birinchishop-uz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/birinchishop-uz-conventions.yml
- group: start
  href: https://artifacts.apis.io/birinchishop-uz/sandbox/birinchishop-uz-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/birinchishop-uz-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://birinchishop.uz/en/changelog
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/lifecycle/birinchishop-uz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/birinchishop-uz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/errors/birinchishop-uz-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/birinchishop-uz-error-codes.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/errors/birinchishop-uz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/birinchishop-uz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/birinchishop-uz/conformance/birinchishop-uz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/birinchishop-uz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/birinchishop-uz/llms/birinchishop-uz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/birinchishop-uz-llms.txt
- group: other
  href: https://artifacts.apis.io/birinchishop-uz/a2a/birinchishop-uz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/birinchishop-uz-a2a.yml
- group: build
  href: https://artifacts.apis.io/birinchishop-uz/mcp/birinchishop-uz-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/birinchishop-uz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/birinchishop-uz/mcp/birinchishop-uz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/birinchishop-uz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/birinchishop-uz/well-known/birinchishop-uz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/birinchishop-uz-security.txt
- group: agent
  href: https://artifacts.apis.io/birinchishop-uz/well-known/birinchishop-uz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/birinchishop-uz-well-known.yml
- group: other
  href: https://artifacts.apis.io/birinchishop-uz/hosts/birinchishop-uz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/birinchishop-uz-hosts.yml
- group: build
  href: https://artifacts.apis.io/birinchishop-uz/integrations/birinchishop-uz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/birinchishop-uz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/birinchishop-uz/vendors/birinchishop-uz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/birinchishop-uz-vendors.yml
- group: build
  href: https://artifacts.apis.io/birinchishop-uz/packages/birinchishop-uz-packages.yml
  title: ''
  type: SDKs
  url: packages/birinchishop-uz-packages.yml
- group: build
  href: https://artifacts.apis.io/birinchishop-uz/packages/birinchishop-uz-packages.yml
  title: ''
  type: Packages
  url: packages/birinchishop-uz-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.birinchishop.uz/status
- group: auth
  title: ''
  type: Security
  url: https://birinchishop.uz/en/security
- group: auth
  href: https://artifacts.apis.io/birinchishop-uz/scopes/birinchishop-uz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/birinchishop-uz-scopes.yml
- group: auth
  href: https://artifacts.apis.io/birinchishop-uz/authentication/birinchishop-uz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/birinchishop-uz-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://birinchishop.uz/
- group: auth
  href: https://artifacts.apis.io/birinchishop-uz/security/birinchishop-uz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/birinchishop-uz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/birinchishop-uz/security/birinchishop-uz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birinchishop-uz-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.birinchishop.uz/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.birinchishop.uz/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.birinchishop.uz/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.birinchishop.uz/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://birinchishop.uz/en/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://birinchishop.uz/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://birinchishop.uz/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://birinchishop.uz/en/terms
- group: start
  title: ''
  type: Login
  url: https://birinchishop.uz/login
- group: company
  title: ''
  type: Blog
  url: https://birinchishop.uz/en/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Birinchishop
- group: operate
  title: ''
  type: Support
  url: https://t.me/birinchishop_support
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://birinchishop.uz/en/privacy-policy
created: '2026-12-23'
description: 'Birinchi Shop (birinchishop.uz) is a cash-on-delivery CPA affiliate network and online store in Uzbekistan: partners (affiliates, media buyers, tracker owners) promote product offers and earn a fixed payout per delivered order, while the platform runs the warehouse, call center and delivery. Its public Partner API v1 lets partners browse offers, create tracking links, submit and track orders, read statistics and the event feed, manage Meta ad campaigns with human-in-the-loop confirmation, and receive signed webhooks or S2S postbacks, with test keys for a sandbox. It also runs a partner MCP server (API key or OAuth 2.1), a keyless shopper MCP server and A2A agents for AI assistants, plus official Node.js, Python and PHP SDKs. The platform and brand are owned by "AFFILIATE 7" LLC.'
image: https://birinchishop.uz/og-image.jpg?v=5
json_schemas:
- name: Campaign
  property_count: 9
  slug: birinchishop-uz-campaign
- name: Insights
  property_count: 10
  slug: birinchishop-uz-insights
- name: Offer
  property_count: 17
  slug: birinchishop-uz-offer
- name: OrderCreate
  property_count: 18
  slug: birinchishop-uz-order-create
- name: Order
  property_count: 23
  slug: birinchishop-uz-order
- name: StatsRow
  property_count: 16
  slug: birinchishop-uz-stats-row
jsonld:
- class_count: 18
  name: Birinchishop Uz Context
  property_count: 125
  slug: birinchishop-uz-context
layout: provider
mcp_servers:
- description: Remote MCP server at birinchishop.uz requiring OAuth.
  name: Birinchi Shop MCP servers
  slug: birinchi-shop-mcp-servers
modified: '2026-12-23'
name: Birinchi Shop
nav: Providers
network: true
overview: 'Birinchi Shop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Ads API, AI API, and 11 more. Tagged areas include Affiliate Marketing, CPA Network, E-Commerce, Cash on Delivery, and Uzbekistan.


  The Birinchi Shop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Birinchi Shop''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 42 more developer resources.'
plans:
- name: Birinchi Shop Plans Pricing
  plan_count: 1
  slug: birinchishop-uz-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Birinchi Shop Rate Limits
  slug: birinchishop-uz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Birinchi Shop API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 12
  slug: birinchishop-uz-rules
scopes:
- name: Birinchi Shop Scopes
  scope_count: 14
  slug: birinchishop-uz-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 15.1
      score: 45.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.57
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 82.5
    developer_ergonomics: 76.2
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Birinchi Shop Authentication
  slug: birinchishop-uz-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Birinchi Shop Domain Security
  slug: birinchishop-uz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Birinchi Shop Vulnerability Disclosure
  slug: birinchishop-uz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: birinchishop-uz-register-webhook
  slug: birinchishop-uz-register-webhook
  url: https://artifacts.apis.io/birinchishop-uz/skills/birinchishop-uz-register-webhook.md
- name: birinchishop-uz-submit-test-order
  slug: birinchishop-uz-submit-test-order
  url: https://artifacts.apis.io/birinchishop-uz/skills/birinchishop-uz-submit-test-order.md
- name: birinchishop-uz-sync-order-statuses
  slug: birinchishop-uz-sync-order-statuses
  url: https://artifacts.apis.io/birinchishop-uz/skills/birinchishop-uz-sync-order-statuses.md
slug: birinchishop-uz
tags:
- Affiliate Marketing
- CPA Network
- E-Commerce
- Cash on Delivery
- Uzbekistan
- Webhook
- MCP
- A2A
- Lead Generation
- Company
website: https://birinchishop.uz/
---
