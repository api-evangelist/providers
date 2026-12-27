---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Lengow Agentic Access
  operation_count: 14
  slug: lengow-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.lengow.io
  baseurl_source: declared
  description: The Authentication API from Lengow — 2 operation(s) for authentication.
  name: Lengow Authentication API
  phrasing_intents:
  - id: GetAuthenticationToken
    intent: Get a session token for API requests
    question: How do I get a session token to authenticate my requests to the Lengow API?
  - id: GetCurrentSession
    intent: Check the current session
    question: When does my current session token expire?
  phrasing_ops: 2
  slug: lengow-authentication-api
- baseURL: https://api.lengow.io
  baseurl_source: declared
  description: The Catalogues API from Lengow — 5 operation(s) for catalogues.
  name: Lengow Catalogues API
  phrasing_intents:
  - id: list_catalogues_public_catalogues_get
    intent: List catalogues
    question: Which catalogues are linked to my account?
  - id: get_catalogue_public_catalogues__catalogue_id__get
    intent: Get a catalogue
    question: How do I look up one catalogue by its ID?
  - id: list_attributes_public_catalogues__catalogue_id__attributes_get
    intent: List a catalogue's attributes
    question: Which attribute keys does a catalogue accept for products?
  - id: delete_products_public_catalogues__catalogue_id__products_delete
    intent: Delete several products from a catalogue
    question: How do I remove many products from a catalogue at once?
  - id: list_products_public_catalogues__catalogue_id__products_get
    intent: List products in a catalogue
    question: What products are in a given catalogue?
  - id: update_products_public_catalogues__catalogue_id__products_patch
    intent: Update attributes of many catalogue products
    question: How do I change the price of many products in a catalogue?
  - id: upsert_products_public_catalogues__catalogue_id__products_post
    intent: Create or replace catalogue products
    question: How do I push a full product feed into a catalogue?
  - id: delete_product_public_catalogues__catalogue_id__products__product_id_value__delete
    intent: Delete a product from a catalogue
    question: How do I delete one product from a catalogue?
  phrasing_ops: 10
  slug: lengow-catalogues-api
- baseURL: https://api.lengow.io
  baseurl_source: declared
  description: The Marketplaces API from Lengow — 1 operation(s) for marketplaces.
  name: Lengow Marketplaces API
  phrasing_intents:
  - id: GetProductReports
    intent: Export a feed's product errors as CSV
    question: How do I export the errors for an ads feed as CSV?
  phrasing_ops: 1
  slug: lengow-marketplaces-api
- baseURL: https://api.lengow.io
  baseurl_source: declared
  description: The Rate limits API from Lengow — 1 operation(s) for rate limits.
  name: Lengow Rate limits API
  phrasing_intents:
  - id: GetRateLimits
    intent: Get API rate limits
    question: What is my current API quota and how much remains?
  phrasing_ops: 1
  slug: lengow-rate-limits-api
artifact_total: 15
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.lengow.com/rss.xml
- group: other
  href: https://artifacts.apis.io/lengow/capabilities/lengow-capability-edges.yml
  title: Lengow Business Capability Map
  type: CapabilityMap
  url: capabilities/lengow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lengow/agentic-access/lengow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lengow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lengow/security/lengow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lengow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lengow/security/lengow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lengow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lengow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lengow.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.lengow.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lengow.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.lengow.com/hc/en-us/articles/360011980072-Getting-started-on-the-Lengow-API
- group: operate
  title: ''
  type: Support
  url: https://help.lengow.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.lengow.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.lengow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lengow
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lengow.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://my.lengow.io/
- group: start
  title: ''
  type: Login
  url: https://my.lengow.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lengow.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lengow.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lengow.io/#api-release-notes
- group: build
  href: https://artifacts.apis.io/lengow/packages/lengow-packages.yml
  title: ''
  type: Packages
  url: packages/lengow-packages.yml
- group: build
  href: https://artifacts.apis.io/lengow/packages/lengow-packages.yml
  title: ''
  type: SDKs
  url: packages/lengow-packages.yml
- group: agent
  href: https://artifacts.apis.io/lengow/well-known/lengow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lengow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lengow/well-known/lengow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lengow-security.txt
- group: agent
  href: https://artifacts.apis.io/lengow/llms/lengow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lengow-llms.txt
- group: auth
  href: https://artifacts.apis.io/lengow/authentication/lengow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lengow-authentication.yml
- group: design
  href: https://artifacts.apis.io/lengow/conventions/lengow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lengow-conventions.yml
- group: design
  href: https://artifacts.apis.io/lengow/errors/lengow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lengow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lengow/lifecycle/lengow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lengow-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lengow/changelog/lengow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lengow-changelog.yml
- group: design
  href: https://artifacts.apis.io/lengow/conformance/lengow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lengow-conformance.yml
- group: design
  href: https://artifacts.apis.io/lengow/data-model/lengow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lengow-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/lengow/plans/lengow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lengow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lengow/rate-limits/lengow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lengow-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/lengow/overlays/lengow-channel-execution-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lengow-channel-execution-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lengow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://api.lengow.io/.well-known/security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.lengow.com/gdpr/
- group: other
  href: https://artifacts.apis.io/lengow/compliance/lengow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lengow-compliance.yml
created: '2026-08-17'
description: Lengow is a French e-commerce automation platform (Nantes, founded 2009; part of the Lengow group alongside Netrivals and NetMonitor) that connects merchant product catalogues to marketplaces, price-comparison sites and advertising channels across Europe. Its Channel Execution suite covers NetMarkets for marketplace management and NetAmplify for advertising feed management, plus NetRivals price intelligence and NetMonitor reseller monitoring. Lengow publishes a public REST API at api.lengow.io covering order retrieval and order actions (accept, refuse, ship, cancel, refund) across marketplaces, marketplace metadata, invoice and delivery documents, Zalando ZFS warehouse communication, product integration reports, and a beta v1.0 catalogue API for products and attributes. Authentication is a session token exchanged from an account access_token + secret pair. First-party e-commerce plugins are published on GitHub for PrestaShop, Magento 2, WooCommerce, Shopware 6 and Salesforce
  Commerce Cloud.
finops:
- has_sources: true
  method: derived
  name: Lengow Finops
  primary_unit: ''
  service_category: ''
  slug: lengow-finops
  template: true
image: https://www.lengow.com/wp-content/uploads/2024/12/Lengow_Homepage_Loop.png
layout: provider
modified: '2026-10-06'
name: Lengow
nav: Providers
network: true
overview: 'Lengow publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Catalogues API, Marketplaces API, and 1 more. Tagged areas include Company, Software-as-a-Service, E-Commerce, Marketplace, and Product Feeds.


  The Lengow catalog on APIs.io includes 1 Spectral governance ruleset.


  Lengow''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Lengow Plans Pricing
  plan_count: 0
  slug: lengow-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Lengow Rate Limits
  slug: lengow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Lengow API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 6
  slug: lengow-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.23
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 61.0
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/lengow/lengow-2026-09-02T150237.png
security:
- kind: authentication
  name: Lengow Authentication
  slug: lengow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lengow Domain Security
  slug: lengow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lengow Vulnerability Disclosure
  slug: lengow-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Authenticate against the Lengow API and check your rate budget
  slug: lengow-authenticate-and-check-limits
  url: https://artifacts.apis.io/lengow/skills/lengow-authenticate-and-check-limits.md
- name: Pull a Lengow feed integration report and triage product errors
  slug: lengow-pull-feed-integration-report
  url: https://artifacts.apis.io/lengow/skills/lengow-pull-feed-integration-report.md
- name: Sync products into a Lengow catalogue
  slug: lengow-sync-catalogue-products
  url: https://artifacts.apis.io/lengow/skills/lengow-sync-catalogue-products.md
slug: lengow
tags:
- Company
- Software-as-a-Service
- E-Commerce
- Marketplace
- Product Feeds
- Retail
- Advertising
- Order Management
- Price Intelligence
- France
website: https://www.lengow.com/
---
