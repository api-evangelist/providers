---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lowe's Agentic Access
  operation_count: 3
  slug: lowes-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://apis.lowes.com
  baseurl_source: declared
  description: Check product availability and stock levels.
  name: Lowe's Inventory API
  slug: lowes-inventory-api
- baseURL: https://apis.lowes.com
  baseurl_source: declared
  description: Search and retrieve product information.
  name: Lowe's Products API
  slug: lowes-products-api
- baseURL: https://apis.lowes.com
  baseurl_source: declared
  description: Access store location and information data.
  name: Lowe's Stores API
  slug: lowes-stores-api
artifact_total: 14
collections:
- collection_type: open
  name: Lowe's Product Inventory API
  slug: open-lowes-inventory-api
- collection_type: open
  name: Lowe's Product API
  slug: open-lowes-product-api
- collection_type: open
  name: Lowe's Product Inventory Products API
  slug: open-lowes-products-api
- collection_type: open
  name: Lowe's Product Inventory Stores API
  slug: open-lowes-stores-api
common:
- group: build
  href: https://artifacts.apis.io/lowes/packages/lowes-packages.yml
  title: ''
  type: SDKs
  url: packages/lowes-packages.yml
- group: build
  href: https://artifacts.apis.io/lowes/packages/lowes-packages.yml
  title: ''
  type: Packages
  url: packages/lowes-packages.yml
- group: design
  href: https://artifacts.apis.io/lowes/rules/lowes-rules.yml
  title: ''
  type: Spectral
  url: rules/lowes-rules.yml
- group: design
  href: https://artifacts.apis.io/lowes/vocabulary/lowes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lowes-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lowes/conformance/lowes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lowes-conformance.yml
- group: other
  href: https://artifacts.apis.io/lowes/overlays/lowes-products-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lowes-products-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lowes/hosts/lowes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lowes-hosts.yml
- group: other
  href: https://artifacts.apis.io/lowes/vendors/lowes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lowes-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lowes.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lowes.com/
- group: commercial
  href: https://artifacts.apis.io/lowes/plans/lowes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lowes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lowes/rate-limits/lowes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lowes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lowes/finops/lowes-finops.yml
  title: ''
  type: FinOps
  url: finops/lowes-finops.yml
- group: other
  href: https://artifacts.apis.io/lowes/capabilities/lowes-capability-edges.yml
  title: Lowe's Business Capability Map
  type: CapabilityMap
  url: capabilities/lowes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lowes/agentic-access/lowes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lowes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lowes/security/lowes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lowes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lowes/authentication/lowes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lowes-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lowes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lowes
- group: start
  title: ''
  type: Portal
  url: https://portal.apim.lowes.com/
- group: company
  title: ''
  type: Website
  url: https://www.lowes.com/
- group: start
  title: ''
  type: Signup
  url: https://portal.apim.lowes.com/signup
- group: start
  title: ''
  type: Login
  url: https://portal.apim.lowes.com/signin
coverage:
  checked: '2026-12-10'
  detail: Developer portal pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.lowes.com/portal
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-21'
description: Lowe's Companies, Inc. is an American retail company specializing in home improvement. Lowe's operates a developer portal built on Microsoft Azure API Management that provides partners and developers access to product, inventory, pricing, and store APIs for integration with Lowe's retail operations. Discover APIs, learn how to use them, try them out interactively, and sign up to acquire keys.
finops:
- has_sources: true
  method: generated
  name: Lowe's Finops
  primary_unit: ''
  service_category: Retail
  slug: lowes-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lowes.png
layout: provider
modified: '2026-05-19'
name: Lowe's
nav: Providers
network: true
overview: 'Lowe''s publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Inventory API, Products API, and Stores API. Tagged areas include E-Commerce, Home Improvement, Product, Retail, and Fortune 100.


  The Lowe''s catalog on APIs.io includes 1 Spectral governance ruleset.


  Lowe''s'' developer surface includes documentation, API reference, authentication, developer portal, signup flow, and 18 more developer resources.'
plans:
- name: Lowe's Plans Pricing
  plan_count: 1
  slug: lowes-plans-pricing
press:
- date: ''
  title: Lowe's puts project expertise into every hand
  url: https://openai.com/index/lowes/
- date: ''
  title: Lowe's Boosts Pro Efficiency with AI-Driven Material Lists ...
  url: https://www.prnewswire.com/news-releases/lowes-boosts-pro-efficiency-with-ai-driven-material-lists-a-new-tool-that-delivers-product-quotes-in-minutes-302778296.html
- date: ''
  title: Chandhu Nair
  url: https://corporate.lowes.com/who-we-are/lowes-leadership/senior-leadership/chandhu-nair
- date: ''
  title: Lowe's Launches First Ai-Powered Home Improvement ...
  url: https://corporate.lowes.com/newsroom/press-releases/lowes-launches-first-ai-powered-home-improvement-virtual-advisor-03-05-25
- date: ''
  title: Lowe's deploys First at-scale AI assistant for Retail ...
  url: https://corporate.lowes.com/newsroom/press-releases/lowes-deploys-first-scale-ai-assistant-retail-associates-05-05-25
random_paper: 34
rate_limits:
- limit_count: 1
  name: Lowe's Rate Limits
  slug: lowes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Lowe's API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: lowes-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 34.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.74
  coverage:
    artifact_dirs: 28
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lowes/lowes-2026-06-20T184736.png
security:
- kind: authentication
  name: Lowe's Authentication
  slug: lowes-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lowe's Domain Security
  slug: lowes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lowes
tags:
- E-Commerce
- Home Improvement
- Product
- Retail
- Fortune 100
website: https://www.lowes.com/
---
