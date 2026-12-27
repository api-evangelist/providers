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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: 7BE Agentic Access
  operation_count: 21
  slug: 7be-io-agentic-access
  summary_line: 21 operations · 13 acting
api_count: 1
apis:
- description: Keyless read API that sends one request to the independent online stores on the 0cean network and returns their own offers as JSON (title, price, currency, stock, store, product and checkout links), p
  name: 0cean Open Network API
  slug: 0cean-open-network-api
- description: Remote MCP servers (streamable HTTP, no sign-in) that let AI assistants ask the stores, shop for a wish, read delivery policies and categories, and, with keys, manage a seller door, a buyer cart and c
  name: 0cean MCP Server
  slug: 0cean-mcp-server
- baseURL: https://get0cean.com
  baseurl_source: declared
  description: The Oauth API from 7BE, for oauth.
  name: 7BE OAuth API
  slug: 7be-io-oauth-api
- baseURL: https://get0cean.com
  baseurl_source: declared
  description: The Sellers API from 7BE, for sellers.
  name: 7BE Sellers API
  slug: 7be-io-sellers-api
- baseURL: https://get0cean.com
  baseurl_source: declared
  description: The Shipstation API from 7BE, for shipstation.
  name: 7BE Shipstation API
  slug: 7be-io-shipstation-api
artifact_total: 21
asyncapis:
- description: ''
  name: 7Be Io Webhooks Catalog
  slug: 7be-io-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/7be-io/agentic-access/7be-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/7be-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/7be-io/rate-limits/7be-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/7be-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/7be-io/plans/7be-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7be-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/7be-io/rules/7be-io-rules.yml
  title: ''
  type: Spectral
  url: rules/7be-io-rules.yml
- group: design
  href: https://artifacts.apis.io/7be-io/json-ld/7be-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/7be-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/7be-io/vocabulary/7be-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/7be-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/7be-io/asyncapi/7be-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/7be-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/7be-io/data-model/7be-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/7be-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/7be-io/conventions/7be-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/7be-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/7be-io/conventions/7be-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/7be-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://get0cean.com/contact#security
- group: design
  href: https://artifacts.apis.io/7be-io/errors/7be-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/7be-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/7be-io/conformance/7be-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/7be-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/7be-io/mcp/7be-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/7be-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/7be-io/mcp/7be-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/7be-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/7be-io/well-known/7be-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/7be-io-security.txt
- group: auth
  href: https://artifacts.apis.io/7be-io/well-known/7be-io-get0cean-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/7be-io-get0cean-security.txt
- group: agent
  href: https://artifacts.apis.io/7be-io/well-known/7be-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/7be-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/7be-io/hosts/7be-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/7be-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/7be-io/integrations/7be-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/7be-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/7be-io/scopes/7be-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/7be-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/7be-io/authentication/7be-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/7be-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/7be-io/security/7be-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/7be-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/7be-io/security/7be-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7be-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://7be.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://7be.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://7be.io/terms
- group: operate
  title: ''
  type: Support
  url: https://7be.io/contact
- group: start
  title: ''
  type: DeveloperPortal
  url: https://get0cean.com/channel
- group: docs
  title: ''
  type: Documentation
  url: https://get0cean.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://get0cean.com/how
- group: company
  title: ''
  type: Blog
  url: https://get0cean.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://get0cean.com/help
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/get0cean
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://7be.io/privacy
created: '2026-12-24'
description: 7BE Inc. is a Delaware company (registered 2022) that operates 0cean, an open shopping network where buyers and their AI agents ask independent online stores directly for products, prices, stock and delivery, and each store answers for itself. 0cean publishes a keyless read API, remote MCP servers for AI assistants, and a seller and channel REST API (OpenAPI 3.1) for cross-listing, order, shipping and feed tools, with OAuth 2.0, signed Standard Webhooks and refunds on the seller own Stripe account. 7BE's earlier service for online stores (store checks, Shopify and WooCommerce apps, feeds, verified reviews) is closed.
image: https://7be.io/icon.svg
json_schemas:
- name: Card
  property_count: 25
  slug: 7be-io-card
- name: Event
  property_count: 5
  slug: 7be-io-event
- name: Item
  property_count: 21
  slug: 7be-io-item
- name: Order
  property_count: 18
  slug: 7be-io-order
- name: Shipment
  property_count: 7
  slug: 7be-io-shipment
jsonld:
- class_count: 7
  name: 7Be Io Context
  property_count: 55
  slug: 7be-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at get0cean.com; 21 tools listed.
  name: 0cean MCP servers
  slug: open-network
modified: '2026-12-24'
name: 7BE
nav: Providers
network: true
overview: '7BE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including OAuth API, Sellers API, Shipstation API, and 2 more. Tagged areas include Company, Commerce, Shopping, E-Commerce, and AI Agents.


  The 7BE catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  7BE''s developer surface includes authentication, support, documentation, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: 7BE Plans Pricing
  plan_count: 2
  slug: 7be-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 6
  name: 7BE Rate Limits
  slug: 7be-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: 7BE API Rules
  rule_count: 42
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 5
  slug: 7be-io-rules
scopes:
- name: 7BE Scopes
  scope_count: 1
  slug: 7be-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 37.2
    discoverability: 78.3
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 7BE Authentication
  slug: 7be-io-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: 7BE Domain Security
  slug: 7be-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 7BE Vulnerability Disclosure
  slug: 7be-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 7be-io
tags:
- Company
- Commerce
- Shopping
- E-Commerce
- AI Agents
- MCP
- Marketplace
- Sellers
- Webhook
website: https://7be.io/
---
