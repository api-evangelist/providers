---
access_model:
  confidence: high
  label: Contract Only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.mikmak.com/pricing (404)
  - https://docs.mikmak.ai/reference/mikmak-headless-commerce-api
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: MikMak Aura provides real-time intelligence, fueled by AI, to connect marketing spend across channels to actual sales performance at retailers.
  name: MikMak Aura
  slug: mikmak-aura
- description: The MikMak Commerce MCP Server is a hosted Model Context Protocol surface in front of the Headless Commerce API (v1). It exposes three strictly-typed, read-only, non-destructive tools — search_product
  name: MikMak Commerce MCP Server
  slug: mikmak-commerce-mcp
- description: The MikMak where-to-buy tag is the client-side distribution of MikMak Commerce for brand-owned websites. A single async script loaded from wtb-tag.mikmak.ai renders buy-now buttons, in-page containers
  name: MikMak Commerce for Brand.com (WTB Tag)
  slug: mikmak-brand-com-tag
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Authentication API from MikMak — 1 operation(s) for authentication.
  name: MikMak Authentication API
  phrasing_intents:
  - id: postReportingAuthenticate
    intent: Get an access token for reporting
    question: How do I get an access token to query reporting data?
  phrasing_ops: 1
  slug: mikmak-authentication-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Availabilities API from MikMak — 1 operation(s) for availabilities.
  name: MikMak Availabilities API
  phrasing_intents:
  - id: getCommerceV1AvailabilitiesById
    intent: Get store availability for products
    question: Which stores carry a product at a given location?
  phrasing_ops: 1
  slug: mikmak-availabilities-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Cart API from MikMak — 1 operation(s) for cart.
  name: MikMak Cart API
  phrasing_intents:
  - id: getCommerceV1AvailabilitiesCartById
    intent: Check store availability for a cart
    question: Which stores carry the products in my cart?
  phrasing_ops: 1
  slug: mikmak-cart-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Custom Reports API from MikMak — 6 operation(s) for custom reports.
  name: MikMak Custom Reports API
  phrasing_intents:
  - id: custom_report_fields_reporting_v1_custom_report_fields_post
    intent: List dimensions and metrics for a report
    question: Which dimensions and metrics can I use in a custom report?
  - id: custom_report_filters_reporting_v1_custom_report_filters_post
    intent: Get filter values for a report
    question: What values can I filter a report by for each dimension?
  - id: custom_report_advanced_filters_reporting_v1_custom_report_advanced_filters_post
    intent: Get advanced filter metadata
    question: What operators can I use on advanced filters?
  - id: custom_report_single_filter_reporting_v1_custom_report_single_filter_post
    intent: Get values for one filter dimension
    question: What values exist for a single dimension across a date range?
  - id: custom_report_reporting_v1_custom_report_post
    intent: Run a paginated custom report
    question: How do I run a custom report and page through it?
  - id: custom_report_export_reporting_v1_custom_report_export_post
    intent: Export a custom report
    question: How do I export a custom report to a file?
  phrasing_ops: 6
  slug: mikmak-custom-reports-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Experiences API from MikMak — 2 operation(s) for experiences.
  name: MikMak Experiences API
  phrasing_intents:
  - id: getCommerceV1ExperiencesConfigById
    intent: Get a commerce experience's config
    question: Which retailers are pinned and in what order for a commerce experience?
  - id: getCommerceV1Experiences
    intent: List commerce experiences
    question: What commerce experiences are available to my account?
  phrasing_ops: 2
  slug: mikmak-experiences-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Facet API from MikMak — 1 operation(s) for facet.
  name: MikMak Facet API
  phrasing_intents:
  - id: getCommerceV1ProductsFacet
    intent: Get product facets for a commerce experience
    question: How do I get the product facets for a commerce experience?
  phrasing_ops: 1
  slug: mikmak-facet-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Historical Pricing Reports API from MikMak — 4 operation(s) for historical pricing reports.
  name: MikMak Historical Pricing Reports API
  phrasing_intents:
  - id: pricing_intelligence_report_fields_reporting_v1_pricing_intelligence_report_fields_post
    intent: List valid dimensions and metrics for a report
    question: Which dimensions and metrics can I use in a pricing intelligence report?
  - id: pricing_intelligence_filters_reporting_v1_pricing_intelligence_filters_post
    intent: List valid filter values for a date range
    question: What values can a filter take for a given date range?
  - id: pricing_intelligence_reporting_v1_pricing_intelligence_post
    intent: Retrieve a paginated pricing intelligence report
    question: Can I pull a historical pricing report for a date range?
  - id: pricing_intelligence_export_reporting_v1_pricing_intelligence_export_post
    intent: Export a pricing intelligence report
    question: Can I export a pricing intelligence report to a file?
  phrasing_ops: 4
  slug: mikmak-historical-pricing-reports-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Offers API from MikMak — 1 operation(s) for offers.
  name: MikMak Offers API
  phrasing_intents:
  - id: getCommerceV1ProductcatalogOffersModelsById
    intent: Find offers for a product
    question: Where can I buy a product at the best price?
  phrasing_ops: 1
  slug: mikmak-offers-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Product API from MikMak — 1 operation(s) for product.
  name: MikMak Product API
  phrasing_intents:
  - id: getCommerceV1ProductsById
    intent: Get a product by GTIN or UPC
    question: How do I look up a product by its GTIN or UPC?
  phrasing_ops: 1
  slug: mikmak-product-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Product Search API from MikMak — 1 operation(s) for product search.
  name: MikMak Product Search API
  phrasing_intents:
  - id: getCommerceV1SearchProducts
    intent: Search products in a commerce experience
    question: How do I search products in a commerce experience?
  phrasing_ops: 1
  slug: mikmak-product-search-api
- baseURL: https://api.mikmak.ai
  baseurl_source: declared
  description: The Shoppable Recipe Reports API from MikMak — 4 operation(s) for shoppable recipe reports.
  name: MikMak Shoppable Recipe Reports API
  phrasing_intents:
  - id: shoppable_recipe_report_fields_reporting_v1_shoppable_recipe_report_fields_post
    intent: List valid report dimensions and metrics
    question: Which dimensions and metrics can I use in a shoppable recipe report?
  - id: shoppable_recipe_report_filters_reporting_v1_shoppable_recipe_report_filters_post
    intent: List valid filter values for a date range
    question: What values can a recipe report filter take for a given date range?
  - id: shoppable_recipe_report_reporting_v1_shoppable_recipe_report_post
    intent: Run a paginated recipe report
    question: How do I pull a shoppable recipe report for a date range?
  - id: shoppable_recipe_export_reporting_v1_shoppable_recipe_report_export_post
    intent: Export a recipe report
    question: Can I export a shoppable recipe report to a file?
  phrasing_ops: 4
  slug: mikmak-shoppable-recipe-reports-api
artifact_total: 28
collections:
- collection_type: open
  name: Commerce API (v1)
  slug: open-mikmak-commerce-api
- collection_type: open
  name: MikMak Insights API
  slug: open-mikmak-insights-api
common:
- group: commercial
  href: https://artifacts.apis.io/mikmak/plans/mikmak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mikmak-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/mikmak/finops/mikmak-finops.yml
  title: ''
  type: FinOps
  url: finops/mikmak-finops.yml
- group: other
  href: https://artifacts.apis.io/mikmak/capabilities/mikmak-capability-edges.yml
  title: MikMak Business Capability Map
  type: CapabilityMap
  url: capabilities/mikmak-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mikmak.ai/docs/developer-portal
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mikmak.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mikmak.ai/reference/mikmak-headless-commerce-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mikmak.ai/docs/quick-start-1
- group: operate
  title: ''
  type: Support
  url: https://docs.mikmak.ai/page/support
- group: operate
  title: ''
  type: Help Center
  url: https://help.mikmak.ai/hc
- group: company
  title: ''
  type: Blog
  url: https://www.mikmak.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.mikmak.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mikmak-tv
- group: operate
  title: ''
  type: Contact
  url: https://www.mikmak.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mikmak.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mikmak.com/legal/privacypolicy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mikmak.com/product-updates
- group: operate
  href: https://artifacts.apis.io/mikmak/changelog/mikmak-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mikmak-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mikmak/llms/mikmak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mikmak-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.mikmak.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/mikmak/mcp/mikmak-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mikmak-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mikmak/authentication/mikmak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mikmak-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mikmak/scopes/mikmak-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mikmak-scopes.yml
- group: design
  href: https://artifacts.apis.io/mikmak/conventions/mikmak-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mikmak-conventions.yml
- group: design
  href: https://artifacts.apis.io/mikmak/lifecycle/mikmak-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mikmak-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mikmak/conformance/mikmak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mikmak-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mikmak/security/mikmak-trust-center.yml
  title: ''
  type: Compliance
  url: security/mikmak-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mikmak/security/mikmak-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mikmak-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mikmak/security/mikmak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mikmak-domain-security.yml
- group: design
  href: https://artifacts.apis.io/mikmak/errors/mikmak-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mikmak-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mikmak/data-model/mikmak-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mikmak-data-model.yml
- group: design
  href: https://artifacts.apis.io/mikmak/components/mikmak-components.yml
  title: ''
  type: Components
  url: components/mikmak-components.yml
- group: build
  href: https://artifacts.apis.io/mikmak/packages/mikmak-packages.yml
  title: ''
  type: Packages
  url: packages/mikmak-packages.yml
- group: operate
  href: https://artifacts.apis.io/mikmak/rate-limits/mikmak-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mikmak-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/mikmak/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: Login
  url: https://platform.mikmak.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Swaven
- group: operate
  title: ''
  type: SLA
  url: https://www.mikmak.com/legal/sla
- group: other
  title: ''
  type: Subprocessors
  url: https://www.mikmak.com/legal/subprocessors
- group: build
  href: https://artifacts.apis.io/mikmak/mcp/mikmak-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mikmak-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/mikmak/overlays/mikmak-commerce-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mikmak-commerce-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mikmak/overlays/mikmak-insights-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mikmak-insights-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/mikmak/openapi/_original/mikmak-commerce-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/mikmak-commerce-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/mikmak/openapi/_original/mikmak-insights-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/mikmak-insights-api-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/mikmak/terms/mikmak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mikmak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mikmak/privacy/mikmak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mikmak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mikmak/compliance/mikmak-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mikmak-compliance.yml
- group: other
  href: https://artifacts.apis.io/mikmak/eligibility/mikmak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mikmak-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mikmak/data-license/mikmak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mikmak-data-license.yml
created: '2025-02-21'
description: MikMak is an eCommerce enablement and analytics platform for multichannel brands, converting shoppers across social media, retail media, brand-owned websites, search, CTV, display and QR codes. The platform pairs a Headless Commerce API — product lookup, retailer availability, offers, carts and experience configuration across a global retailer network — with the MikMak Insights reporting API that pushes purchase-intent and attributable-sales data into data lakes and BI tools, and a hosted Model Context Protocol server that exposes the same commerce surface to AI agents. MikMak acquired the French shoppable-media company Swaven in 2021, whose where-to-buy tag technology still powers the brand.com widget and whose name persists in the platform's asset hosts.
finops:
- has_sources: true
  method: derived
  name: MikMak Finops
  primary_unit: ''
  service_category: ''
  slug: mikmak-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mikmak.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP; 3 tools listed.
  name: MikMak Commerce MCP Server
  slug: mikmak-commerce-mcp-server
modified: '2026-09-16'
name: MikMak
nav: Providers
network: true
overview: 'MikMak publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Availabilities API, Cart API, and 11 more. Tagged areas include Analytics, Commerce, E-Commerce, Multi-Channel, and Retail Media.


  The MikMak catalog on APIs.io includes 1 Spectral governance ruleset.


  MikMak''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 41 more developer resources.'
plans:
- name: MikMak Plans Pricing
  plan_count: 0
  slug: mikmak-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: MikMak Rate Limits
  slug: mikmak-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: MikMak API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 8
  slug: mikmak-rules
scopes:
- name: MikMak Scopes
  scope_count: 1
  slug: mikmak-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.81
  coverage:
    artifact_dirs: 40
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 50.6
    discoverability: 68.3
    operational_transparency: 52.4
  previous_composite: 51.8
  provenance:
    conformance: derived
    contracts:
      callable: 63.6
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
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
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mikmak/mikmak-2026-06-20T185553.png
security:
- kind: authentication
  name: MikMak Authentication
  slug: mikmak-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: MikMak Domain Security
  slug: mikmak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MikMak Trust Center
  slug: mikmak-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
skill_count: 3
skills:
- name: mikmak-insights-report
  slug: mikmak-insights-report
  url: https://artifacts.apis.io/mikmak/skills/mikmak-insights-report.md
- name: mikmak-product-detail
  slug: mikmak-product-detail
  url: https://artifacts.apis.io/mikmak/skills/mikmak-product-detail.md
- name: mikmak-where-to-buy
  slug: mikmak-where-to-buy
  url: https://artifacts.apis.io/mikmak/skills/mikmak-where-to-buy.md
slug: mikmak
tags:
- Analytics
- Commerce
- E-Commerce
- Multi-Channel
- Retail Media
- Where to Buy
- Shoppable Media
- Product Availability
- MCP
- Agent-Native
- Reporting
- Consumer Packaged Goods
website: https://www.mikmak.com
---
