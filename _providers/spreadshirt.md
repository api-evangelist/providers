---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Spreadshirt Public Shop API — REST API for building custom e-commerce storefronts against the Spreadshirt EU (spreadshirt.net) and North American (spreadshirt.com) marketplaces, using SprdAuth API-key
  name: Spreadshirt Public Shop API
  slug: spreadshirt-public-shop-api
- baseURL: https://api.spreadconnect.app
  baseurl_source: declared
  description: The Articles API from Spreadshirt — 2 operation(s) for articles.
  name: Spreadshirt Articles API
  slug: spreadshirt-articles-api
- baseURL: https://api.spreadconnect.app
  baseurl_source: declared
  description: The Spreadconnect API allows you to connect to the Spreadconnect system and lets you manage your products, submit orders and get them fulfilled via requests. To make sure that the requests send to the
  name: Spreadshirt Authentication API
  slug: spreadshirt-authentication-api
- baseURL: https://api.spreadconnect.app
  baseurl_source: declared
  description: The Designs API from Spreadshirt — 1 operation(s) for designs.
  name: Spreadshirt Designs API
  slug: spreadshirt-designs-api
- baseURL: https://api.spreadconnect.app
  baseurl_source: declared
  description: There are different ways to place an order in Spreadconnect REST API. You can choose a simple way, where you have to send just one request or you can use a more complex way, with more control over the
  name: Spreadshirt Orders API
  slug: spreadshirt-orders-api
- baseURL: https://api.spreadconnect.app
  baseurl_source: declared
  description: Product types represent our available base products that can be used for customisation. This information can also be found in the User Interface of the Spreadconnect application when creating a produc
  name: Spreadshirt Product Types API
  slug: spreadshirt-product-types-api
- baseURL: https://api.spreadconnect.app
  baseurl_source: declared
  description: Get the available stock on the variants of the created articles.
  name: Spreadshirt Stocks API
  slug: spreadshirt-stocks-api
- baseURL: https://api.spreadconnect.app
  baseurl_source: declared
  description: 'This api offers you webhook subscriptions that will notify you about changes with your order via a POST request. ### Acknowledge notifications Notifications are following the at *least once principal*'
  name: Spreadshirt Subscriptions API
  slug: spreadshirt-subscriptions-api
artifact_total: 23
asyncapis:
- description: ''
  name: Spreadshirt Webhooks
  slug: spreadshirt-webhooks
collections:
- collection_type: open
  name: Spreadconnect fulfillment service REST Articles API
  slug: open-spreadshirt-articles-api
- collection_type: open
  name: Spreadconnect fulfillment service REST Articles Authentication API
  slug: open-spreadshirt-authentication-api
- collection_type: open
  name: Spreadconnect fulfillment service REST Articles Designs API
  slug: open-spreadshirt-designs-api
- collection_type: open
  name: Spreadconnect fulfillment service REST Articles Orders API
  slug: open-spreadshirt-orders-api
- collection_type: open
  name: Spreadconnect fulfillment service REST Articles Product Types API
  slug: open-spreadshirt-product-types-api
- collection_type: open
  name: Spreadconnect fulfillment service REST Articles Stocks API
  slug: open-spreadshirt-stocks-api
- collection_type: open
  name: Spreadconnect fulfillment service REST Articles Subscriptions API
  slug: open-spreadshirt-subscriptions-api
common:
- group: other
  href: https://artifacts.apis.io/spreadshirt/capabilities/spreadshirt-capability-edges.yml
  title: Spreadshirt Business Capability Map
  type: CapabilityMap
  url: capabilities/spreadshirt-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/spreadshirt/security/spreadshirt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spreadshirt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spreadshirt/security/spreadshirt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spreadshirt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spreadshirt/authentication/spreadshirt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spreadshirt-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.spreadshirt.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.spreadshop.com/spreadconnect
- group: docs
  title: ''
  type: Documentation
  url: https://api.spreadconnect.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.spreadconnect.app/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://faq.spod.com/hc/en-us/articles/360020927339-How-do-I-get-started-with-the-API
- group: operate
  title: ''
  type: Support
  url: https://faq.spod.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://login.spreadconnect.app
- group: start
  title: ''
  type: Login
  url: https://login.spreadconnect.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spreadshirt
- group: auth
  href: https://artifacts.apis.io/spreadshirt/well-known/spreadshirt-security.txt
  title: ''
  type: Security
  url: well-known/spreadshirt-security.txt
- group: auth
  href: https://artifacts.apis.io/spreadshirt/well-known/spreadshirt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spreadshirt-security.txt
- group: agent
  href: https://artifacts.apis.io/spreadshirt/well-known/spreadshirt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spreadshirt-well-known.yml
- group: design
  href: https://artifacts.apis.io/spreadshirt/errors/spreadshirt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spreadshirt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spreadshirt/lifecycle/spreadshirt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spreadshirt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spreadshirt/conventions/spreadshirt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spreadshirt-conventions.yml
- group: operate
  href: https://artifacts.apis.io/spreadshirt/rate-limits/spreadshirt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spreadshirt-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spreadshirt/asyncapi/spreadshirt-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spreadshirt-webhooks.yml
- group: start
  href: https://artifacts.apis.io/spreadshirt/sandbox/spreadshirt-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spreadshirt-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/spreadshirt/mcp/spreadshirt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spreadshirt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spreadshirt/llms/spreadshirt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spreadshirt-llms.txt
- group: other
  href: https://artifacts.apis.io/spreadshirt/overlays/spreadshirt-spreadconnect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spreadshirt-spreadconnect-overlay.yaml
- group: design
  href: https://artifacts.apis.io/spreadshirt/conformance/spreadshirt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spreadshirt-conformance.yml
- group: build
  href: https://artifacts.apis.io/spreadshirt/packages/spreadshirt-packages.yml
  title: ''
  type: Packages
  url: packages/spreadshirt-packages.yml
- group: design
  href: https://artifacts.apis.io/spreadshirt/data-model/spreadshirt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spreadshirt-data-model.yml
- group: agent
  href: https://artifacts.apis.io/spreadshirt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Spreadshirt (Spread Group) is a European print-on-demand and custom apparel platform that lets individuals and businesses design, sell, and order personalized T-shirts, hoodies, accessories, and merchandise. It exposes two developer surfaces: the SpreadConnect (SPOD) fulfillment REST API, which connects any shop system to on-demand production and drop-shipping (articles, orders, product types, stock, designs, and webhook subscriptions), and the older Spreadshirt Public Shop API for building custom storefronts against the EU and North American marketplaces. Added to the API Evangelist network as a consumer / print-on-demand provider and enriched by the pipeline.'
image: https://www.spreadshirt.com/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Spreadshirt
nav: Providers
network: true
overview: 'Spreadshirt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Articles API, Authentication API, Designs API, and 5 more. Tagged areas include Company, Consumer, Print on Demand, E-Commerce, and Apparel.


  The Spreadshirt catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spreadshirt''s developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, sandbox, and 22 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 1
  name: Spreadshirt Rate Limits
  slug: spreadshirt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Spreadshirt API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 11
  slug: spreadshirt-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.23
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 42.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spreadshirt/spreadshirt-2026-08-17T082038.png
security:
- kind: authentication
  name: Spreadshirt Authentication
  slug: spreadshirt-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spreadshirt Domain Security
  slug: spreadshirt-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spreadshirt Vulnerability Disclosure
  slug: spreadshirt-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Create and fulfill a print-on-demand order
  slug: spreadshirt-create-and-fulfill-order
  url: https://artifacts.apis.io/spreadshirt/skills/spreadshirt-create-and-fulfill-order.md
- name: Upload a design and publish it as an article
  slug: spreadshirt-publish-design-article
  url: https://artifacts.apis.io/spreadshirt/skills/spreadshirt-publish-design-article.md
slug: spreadshirt
tags:
- Company
- Consumer
- Print on Demand
- E-Commerce
- Apparel
- Custom Merchandise
- Fulfillment
- Dropshipping
- Webhook
website: https://www.spreadshirt.com/
---
