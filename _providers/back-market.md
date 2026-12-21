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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Back Market Agentic Access
  operation_count: 39
  slug: back-market-agentic-access
  summary_line: 39 operations · 14 acting
api_count: 1
apis:
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Backbox API from Back Market — 2 operation(s) for backbox.
  name: Back Market Backbox API
  slug: back-market-backbox-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Backship API from Back Market — 4 operation(s) for backship.
  name: Back Market Backship API
  slug: back-market-backship-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Care API from Back Market — 6 operation(s) for care.
  name: Back Market Care API
  slug: back-market-care-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Categories API from Back Market — 2 operation(s) for categories.
  name: Back Market Categories API
  slug: back-market-categories-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Listings API from Back Market — 3 operation(s) for listings.
  name: Back Market Listings API
  slug: back-market-listings-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Orderline API from Back Market — 1 operation(s) for orderline.
  name: Back Market Orderline API
  slug: back-market-orderline-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Orders API from Back Market — 3 operation(s) for orders.
  name: Back Market Orders API
  slug: back-market-orders-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The Buy Back API from Back Market — 12 operation(s) for buy back.
  name: Back Market Buy Back API
  slug: back-market-buy-back-api
- baseURL: https://preprod.backmarket.co.jp
  baseurl_source: declared
  description: The task manager API from Back Market — 1 operation(s) for task manager.
  name: Back Market task manager API
  slug: back-market-task-manager-api
artifact_total: 29
collections:
- collection_type: open
  name: Back Market - API Guidelines Backbox API
  slug: open-back-market-backbox-api
- collection_type: open
  name: Back Market - API Guidelines Backship API
  slug: open-back-market-backship-api
- collection_type: open
  name: Back Market - API Guidelines Buy Back API
  slug: open-back-market-buyback-api
- collection_type: open
  name: Back Market - API Guidelines Care API
  slug: open-back-market-care-api
- collection_type: open
  name: Back Market - API Guidelines Categories API
  slug: open-back-market-categories-api
- collection_type: open
  name: Back Market - API Guidelines Listings API
  slug: open-back-market-listings-api
- collection_type: open
  name: Back Market - API Guidelines Orderline API
  slug: open-back-market-orderline-api
- collection_type: open
  name: Back Market - API Guidelines Orders API
  slug: open-back-market-orders-api
- collection_type: open
  name: Back Market - API Guidelines Task Manager API
  slug: open-back-market-taskmanager-api
common:
- group: other
  href: https://artifacts.apis.io/back-market/capabilities/back-market-capability-edges.yml
  title: Back Market Business Capability Map
  type: CapabilityMap
  url: capabilities/back-market-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.backmarket.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.backmarket.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://api.backmarket.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.backmarket.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.backmarket.dev/#getting-started
- group: operate
  title: ''
  type: Support
  url: https://merchant-support.backmarket.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.backmarket.com/en-us/help
- group: company
  title: ''
  type: Blog
  url: https://www.backmarket.com/en-us/c
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BackMarket
- group: start
  title: ''
  type: SignUp
  url: https://www.backmarket.com/en-us/seller/home
- group: start
  title: ''
  type: Login
  url: https://www.backmarket.com/bo-seller
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.backmarket.com/en-us/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backmarket.com/en-us/legal/data-protection
- group: docs
  href: https://artifacts.apis.io/back-market/openapi/_original/back-market-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/back-market-openapi-original.yml
- group: auth
  href: https://artifacts.apis.io/back-market/authentication/back-market-authentication.yml
  title: ''
  type: Authentication
  url: authentication/back-market-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://www.backmarket.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/back-market/security/back-market-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/back-market-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/back-market/well-known/back-market-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/back-market-security.txt
- group: agent
  href: https://artifacts.apis.io/back-market/well-known/back-market-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/back-market-well-known.yml
- group: auth
  href: https://artifacts.apis.io/back-market/security/back-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/back-market-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/back-market/agentic-access/back-market-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/back-market-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/back-market/packages/back-market-packages.yml
  title: ''
  type: Packages
  url: packages/back-market-packages.yml
- group: operate
  href: https://artifacts.apis.io/back-market/rate-limits/back-market-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/back-market-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/back-market/sandbox/back-market-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/back-market-sandbox.yml
- group: design
  href: https://artifacts.apis.io/back-market/conventions/back-market-conventions.yml
  title: ''
  type: Conventions
  url: conventions/back-market-conventions.yml
- group: design
  href: https://artifacts.apis.io/back-market/errors/back-market-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/back-market-problem-types.yml
- group: design
  href: https://artifacts.apis.io/back-market/lifecycle/back-market-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/back-market-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/back-market/conformance/back-market-conformance.yml
  title: ''
  type: Conformance
  url: conformance/back-market-conformance.yml
- group: design
  href: https://artifacts.apis.io/back-market/data-model/back-market-data-model.yml
  title: ''
  type: DataModel
  url: data-model/back-market-data-model.yml
- group: agent
  href: https://artifacts.apis.io/back-market/mcp/back-market-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/back-market-mcp.yml
- group: agent
  href: https://artifacts.apis.io/back-market/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/back-market/llms/back-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/back-market-llms.txt
- group: other
  href: https://artifacts.apis.io/back-market/overlays/back-market-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/back-market-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/back-market/rules/back-market-rules.yml
  title: ''
  type: Rules
  url: rules/back-market-rules.yml
- group: commercial
  href: https://artifacts.apis.io/back-market/terms/back-market-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/back-market-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/back-market/privacy/back-market-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/back-market-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/back-market/eligibility/back-market-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/back-market-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/back-market/ai-preferences/back-market-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/back-market-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/back-market/data-license/back-market-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/back-market-data-license.yml
created: '2026-08-02'
description: Back Market is a French-founded global online marketplace dedicated exclusively to refurbished consumer electronics — smartphones, laptops, tablets, consoles, watches, audio and home appliances — operating across 17 countries on three regional platforms (EU via backmarket.fr, North America via backmarket.com, Asia-Pacific via backmarket.co.jp). For the ~1,800 professional refurbishers selling on the platform, Back Market publishes a seller-facing REST API (the "Back Market API Guidelines") covering the marketplace taxonomy, product and listing management, order and orderline workflows, BuyBack (trade-in) orders and listings, Backship deliveries and returns, the Care after-sales platform (claims, messages, refunds, item transfers), and Backbox competitive pricing data. The API is documented as an OpenAPI 3.0.3 contract rendered with Stoplight Elements at api.backmarket.dev, authenticated with a Basic token issued from the seller Back Office, and mirrored by preprod environments
  on every regional platform.
image: https://api.backmarket.dev/statics/backmarket-logo.svg
layout: provider
modified: '2026-08-02'
name: Back Market
nav: Providers
network: true
overview: 'Back Market publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Backbox API, Backship API, Care API, and 6 more. Tagged areas include Company, E-Commerce, Marketplace, Retail, and Refurbished Electronics.


  The Back Market catalog on APIs.io includes 1 Spectral governance ruleset.


  Back Market''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 33 more developer resources.'
random_paper: 10
rate_limits:
- limit_count: 13
  name: Back Market Rate Limits
  slug: back-market-rate-limits
rules:
- authorship: provider
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Back Market API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 4
  slug: back-market-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.25
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 15.9
    contract_quality: 61.2
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/back-market/back-market-2026-08-07T162100.png
security:
- kind: authentication
  name: Back Market Authentication
  slug: back-market-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Back Market Domain Security
  slug: back-market-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Back Market Vulnerability Disclosure
  slug: back-market-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: Run Back Market after-sales (Care) cases
  slug: back-market-after-sales-care
- name: Triage Back Market BuyBack trade-in orders
  slug: back-market-buyback-triage
- name: Fulfill Back Market orders end to end
  slug: back-market-fulfill-orders
- name: Price listings against the Back Market BackBox
  slug: back-market-price-against-backbox
- name: Sync a refurbished catalog to Back Market listings
  slug: back-market-sync-listings
slug: back-market
tags:
- Company
- E-Commerce
- Marketplace
- Retail
- Refurbished Electronics
- Circular Economy
- Order
- Listings
- Product Catalog
- Logistics
- Customer Service
website: https://www.backmarket.com/
---
