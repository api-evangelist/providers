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
    cli: quarter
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Clickwise Agentic Access
  operation_count: 53
  slug: clickwise-net-agentic-access
  summary_line: 53 operations · 20 acting
api_count: 4
apis:
- baseURL: https://partners.clickwise.net/api/v1/publisher
  baseurl_source: declared
  description: The Account API from Clickwise — 2 operation(s) for account.
  name: Clickwise Account API
  slug: clickwise-net-account-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  conformant_ops: 0
  description: The deals API from Clickwise — 2 operation(s) for deals.
  name: Clickwise Deals API
  slug: clickwise-net-deals-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  description: The feeds API from Clickwise — 1 operation(s) for feeds.
  name: Clickwise Feeds API
  slug: clickwise-net-feeds-api
- baseURL: https://partners.clickwise.net/api/v1/publisher
  baseurl_source: declared
  description: The Links API from Clickwise — 2 operation(s) for links.
  name: Clickwise Links API
  slug: clickwise-net-links-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  conformant_ops: 0
  description: The monetize API from Clickwise — 8 operation(s) for monetize.
  name: Clickwise Monetize API
  slug: clickwise-net-monetize-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  conformant_ops: 0
  description: The news API from Clickwise — 2 operation(s) for news.
  name: Clickwise News API
  slug: clickwise-net-news-api
- baseURL: https://partners.clickwise.net/api/v1/publisher
  baseurl_source: declared
  description: The Offers API from Clickwise — 2 operation(s) for offers.
  name: Clickwise Offers API
  slug: clickwise-net-offers-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  description: The onboarding API from Clickwise — 9 operation(s) for onboarding.
  name: Clickwise Onboarding API
  slug: clickwise-net-onboarding-api
- baseURL: https://partners.clickwise.net/api/v1/publisher
  baseurl_source: declared
  description: The Postbacks API from Clickwise — 4 operation(s) for postbacks.
  name: Clickwise Postbacks API
  slug: clickwise-net-postbacks-api
- baseURL: https://partners.clickwise.net/api/v1/publisher
  baseurl_source: declared
  description: The Products API from Clickwise — 2 operation(s) for products.
  name: Clickwise Products API
  slug: clickwise-net-products-api
- baseURL: https://partners.clickwise.net/api/v1/publisher
  baseurl_source: declared
  description: The Programs API from Clickwise — 4 operation(s) for programs.
  name: Clickwise Programs API
  slug: clickwise-net-programs-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  conformant_ops: 0
  description: The public API from Clickwise — 2 operation(s) for public.
  name: Clickwise Public API
  slug: clickwise-net-public-api
- baseURL: https://partners.clickwise.net/api/v1/publisher
  baseurl_source: declared
  description: The Reporting API from Clickwise — 3 operation(s) for reporting.
  name: Clickwise Reporting API
  slug: clickwise-net-reporting-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  description: The subscribers API from Clickwise — 3 operation(s) for subscribers.
  name: Clickwise Subscribers API
  slug: clickwise-net-subscribers-api
- baseURL: https://partners.clickwise.net
  baseurl_source: declared
  description: The widgets API from Clickwise — 3 operation(s) for widgets.
  name: Clickwise Widgets API
  slug: clickwise-net-widgets-api
artifact_total: 39
asyncapis:
- description: ''
  name: Clickwise Net Webhooks
  slug: clickwise-net-webhooks
common:
- group: other
  href: https://artifacts.apis.io/clickwise-net/capabilities/clickwise-net-capability-edges.yml
  title: Clickwise Business Capability Map
  type: CapabilityMap
  url: capabilities/clickwise-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clickwise-net/agentic-access/clickwise-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clickwise-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clickwise-net/rate-limits/clickwise-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clickwise-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clickwise-net/plans/clickwise-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clickwise-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/rules/clickwise-net-rules.yml
  title: ''
  type: Spectral
  url: rules/clickwise-net-rules.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/json-ld/clickwise-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clickwise-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/clickwise-net/vocabulary/clickwise-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clickwise-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clickwise-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/asyncapi/clickwise-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clickwise-net-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/data-model/clickwise-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clickwise-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/components/clickwise-net-components.yml
  title: ''
  type: Components
  url: components/clickwise-net-components.yml
- group: build
  href: https://artifacts.apis.io/clickwise-net/cli/clickwise-net-cli.yml
  title: ''
  type: CLI
  url: cli/clickwise-net-cli.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/conventions/clickwise-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clickwise-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/conventions/clickwise-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clickwise-net-conventions.yml
- group: start
  href: https://artifacts.apis.io/clickwise-net/sandbox/clickwise-net-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clickwise-net-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/clickwise-net/scopes/clickwise-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clickwise-net-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clickwise-net/lifecycle/clickwise-net-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clickwise-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/lifecycle/clickwise-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clickwise-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/errors/clickwise-net-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clickwise-net-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/errors/clickwise-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clickwise-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clickwise-net/conformance/clickwise-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clickwise-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/clickwise-net/overlays/clickwise-net-panel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clickwise-net-panel-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clickwise-net/llms/clickwise-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickwise-net-llms.txt
- group: build
  href: https://artifacts.apis.io/clickwise-net/mcp/clickwise-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clickwise-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clickwise-net/mcp/clickwise-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clickwise-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clickwise-net/well-known/clickwise-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clickwise-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/clickwise-net/hosts/clickwise-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clickwise-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/clickwise-net/integrations/clickwise-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clickwise-net-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/clickwise-net/packages/clickwise-net-packages.yml
  title: ''
  type: SDKs
  url: packages/clickwise-net-packages.yml
- group: build
  href: https://artifacts.apis.io/clickwise-net/packages/clickwise-net-packages.yml
  title: ''
  type: Packages
  url: packages/clickwise-net-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://partners.clickwise.net/developers/trackers
- group: docs
  title: ''
  type: APIReference
  url: https://partners.clickwise.net/llms.txt
- group: auth
  href: https://artifacts.apis.io/clickwise-net/authentication/clickwise-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clickwise-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clickwise-net/security/clickwise-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickwise-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partners.clickwise.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.clickwise.net/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://partners.clickwise.net/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/softdevfz
- group: build
  title: ''
  type: Postman
  url: https://partners.clickwise.net/api/v1/publisher/postman.json
- group: start
  title: ''
  type: Login
  url: https://partners.clickwise.net/en/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partners.clickwise.net/en/publisher-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partners.clickwise.net/en/privacy/
- group: company
  title: ''
  type: Blog
  url: https://partners.clickwise.net/en/news/
- group: commercial
  href: https://artifacts.apis.io/clickwise-net/terms/clickwise-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clickwise-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clickwise-net/privacy/clickwise-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clickwise-net-privacy-policy.yml
created: '2026-11-04'
description: Clickwise is a pay-per-sale affiliate network that matches publishers, creators and apps with affiliate programs that fit their niche and gives them tracked links, while brands pay only when a sale is confirmed, with no exclusivity or upfront fees. Programs are run by SOFT DEV FZ LLC and AFVENTURES NETWORK S.L. For developers it publishes a Publisher API (OpenAPI 3.1), a Postman collection, a remote MCP server with OAuth for AI agents, llms.txt, quickstarts and a HasOffers-compatible endpoint.
image: https://partners.clickwise.net/static/img/social/og-home.jpg
json_schemas:
- name: AffiliateOnboardingStartRequest
  property_count: 12
  slug: clickwise-net-affiliate-onboarding-start-request
- name: Conversion
  property_count: 9
  slug: clickwise-net-conversion
- name: LinkBatchResult
  property_count: 4
  slug: clickwise-net-link-batch-result
- name: Link
  property_count: 6
  slug: clickwise-net-link
- name: Me
  property_count: 4
  slug: clickwise-net-me
- name: MerchantOnboardingStartRequest
  property_count: 12
  slug: clickwise-net-merchant-onboarding-start-request
- name: PostbackConfig
  property_count: 6
  slug: clickwise-net-postback-config
- name: ProductPage
  property_count: 10
  slug: clickwise-net-product-page
- name: Program
  property_count: 12
  slug: clickwise-net-program
jsonld:
- class_count: 16
  name: Clickwise Net Context
  property_count: 107
  slug: clickwise-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at partners.clickwise.net.
  name: Clickwise MCP Server
  slug: clickwise-net-mcp-yml
modified: '2026-11-04'
name: Clickwise
nav: Providers
network: true
overview: 'Clickwise publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Deals API, Feeds API, and 12 more. Tagged areas include Company, Affiliate Marketing, Affiliate Network, Performance Marketing, and Tracked Links.


  The Clickwise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clickwise''s developer surface includes CLI, sandbox, getting-started guide, API reference, authentication, documentation, engineering blog, and 38 more developer resources.'
plans:
- name: Clickwise Plans Pricing
  plan_count: 2
  slug: clickwise-net-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 7
  name: Clickwise Rate Limits
  slug: clickwise-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Clickwise API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 8
  slug: clickwise-net-rules
scopes:
- name: Clickwise Scopes
  scope_count: 2
  slug: clickwise-net-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.47
  coverage:
    artifact_dirs: 37
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 71.7
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Clickwise Authentication
  slug: clickwise-net-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Clickwise Domain Security
  slug: clickwise-net-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: clickwise-net-configure-conversion-postback
  slug: clickwise-net-configure-conversion-postback
  url: https://artifacts.apis.io/clickwise-net/skills/clickwise-net-configure-conversion-postback.md
- name: clickwise-net-join-a-program
  slug: clickwise-net-join-a-program
  url: https://artifacts.apis.io/clickwise-net/skills/clickwise-net-join-a-program.md
- name: clickwise-net-onboard-a-merchant
  slug: clickwise-net-onboard-a-merchant
  url: https://artifacts.apis.io/clickwise-net/skills/clickwise-net-onboard-a-merchant.md
- name: clickwise-net-report-performance
  slug: clickwise-net-report-performance
  url: https://artifacts.apis.io/clickwise-net/skills/clickwise-net-report-performance.md
- name: clickwise-net-search-products-and-link
  slug: clickwise-net-search-products-and-link
  url: https://artifacts.apis.io/clickwise-net/skills/clickwise-net-search-products-and-link.md
slug: clickwise-net
tags:
- Company
- Affiliate Marketing
- Affiliate Network
- Performance Marketing
- Tracked Links
- Publishers
- E-Commerce
- MCP
website: https://partners.clickwise.net/
---
