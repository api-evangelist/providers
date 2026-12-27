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
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Blockout dates
  name: Happy Cabbage Analytics Blockout Dates API
  slug: happy-cabbage-analytics-blockout-dates-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Daily product sales and stock metadata
  name: Happy Cabbage Analytics Daily Sales Metadata API
  slug: happy-cabbage-analytics-daily-sales-metadata-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: API key identity and organization context
  name: Happy Cabbage Analytics Identity API
  slug: happy-cabbage-analytics-identity-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Inventory health data
  name: Happy Cabbage Analytics Inventory Health API
  slug: happy-cabbage-analytics-inventory-health-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Orders
  name: Happy Cabbage Analytics Orders API
  slug: happy-cabbage-analytics-orders-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Package-level product inventory
  name: Happy Cabbage Analytics Packages API
  slug: happy-cabbage-analytics-packages-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Organization POS brand metadata and mappings
  name: Happy Cabbage Analytics POS Brands API
  slug: happy-cabbage-analytics-pos-brands-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Organization POS category metadata and mappings
  name: Happy Cabbage Analytics POS Categories API
  slug: happy-cabbage-analytics-pos-categories-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Product-level inventory, sales, and demand metrics
  name: Happy Cabbage Analytics Product Inventory API
  slug: happy-cabbage-analytics-product-inventory-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Product-line inventory, demand, and replenishment metrics
  name: Happy Cabbage Analytics Product Line Inventory API
  slug: happy-cabbage-analytics-product-line-inventory-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Product-lines
  name: Happy Cabbage Analytics Product Lines API
  slug: happy-cabbage-analytics-product-lines-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Organization location metadata
  name: Happy Cabbage Analytics Stores API
  slug: happy-cabbage-analytics-stores-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Canonical brand metadata across POS systems
  name: Happy Cabbage Analytics Universal Brands API
  slug: happy-cabbage-analytics-universal-brands-api
- baseURL: https://api.happycabbage.ai
  baseurl_source: declared
  description: Canonical product category metadata across POS systems
  name: Happy Cabbage Analytics Universal Categories API
  slug: happy-cabbage-analytics-universal-categories-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/happy-cabbage-analytics/capabilities/happy-cabbage-analytics-capability-edges.yml
  title: Happy Cabbage Analytics Business Capability Map
  type: CapabilityMap
  url: capabilities/happy-cabbage-analytics-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.happycabbage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cabbage.pub/swagger-ui/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://cabbage.pub/swagger-ui/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.happycabbage.io/the-patch
- group: operate
  title: ''
  type: Support
  url: https://www.happycabbage.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.happycabbage.io/buyers-free-trial
- group: start
  title: ''
  type: Login
  url: https://restock.happycabbage.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lrn.mobi/hca_privacy_policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happycabbage
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.happycabbage.io/release-notes
- group: operate
  href: https://artifacts.apis.io/happy-cabbage-analytics/changelog/happy-cabbage-analytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/happy-cabbage-analytics-changelog.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.happycabbage.io/integrations
- group: docs
  href: https://artifacts.apis.io/happy-cabbage-analytics/openapi/_original/happy-cabbage-analytics-happy-buyers-external-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/happy-cabbage-analytics-happy-buyers-external-openapi.yml
- group: auth
  href: https://artifacts.apis.io/happy-cabbage-analytics/authentication/happy-cabbage-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/happy-cabbage-analytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/happy-cabbage-analytics/conventions/happy-cabbage-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/happy-cabbage-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/happy-cabbage-analytics/errors/happy-cabbage-analytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/happy-cabbage-analytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/happy-cabbage-analytics/data-model/happy-cabbage-analytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/happy-cabbage-analytics-data-model.yml
- group: design
  href: https://artifacts.apis.io/happy-cabbage-analytics/lifecycle/happy-cabbage-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/happy-cabbage-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/happy-cabbage-analytics/conformance/happy-cabbage-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happy-cabbage-analytics-conformance.yml
- group: build
  href: https://artifacts.apis.io/happy-cabbage-analytics/packages/happy-cabbage-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/happy-cabbage-analytics-packages.yml
- group: commercial
  href: https://artifacts.apis.io/happy-cabbage-analytics/plans/happy-cabbage-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/happy-cabbage-analytics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/happy-cabbage-analytics/rate-limits/happy-cabbage-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/happy-cabbage-analytics-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/happy-cabbage-analytics/llms/happy-cabbage-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/happy-cabbage-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/happy-cabbage-analytics/overlays/happy-cabbage-analytics-happy-buyers-external-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/happy-cabbage-analytics-happy-buyers-external-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/happy-cabbage-analytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/happy-cabbage-analytics/security/happy-cabbage-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happy-cabbage-analytics-domain-security.yml
created: '2026-08-22'
description: Happy Cabbage Analytics is a cannabis retail software company founded in 2019 and headquartered in San Francisco, California, whose Happy Buyers platform gives dispensary buyers AI-assisted inventory management, demand forecasting, replenishment and purchase-order workflows on top of data pulled from their point-of-sale system. The platform reads live sell-through from POS integrations (Dutchie, Flowhub, Blaze, Treez, Meadow) and wholesale menus (Distru, Apex Trading), then scores inventory health by store, category and brand, predicts days-on-hand, groups SKUs into product lines, and drafts vendor orders with invoices attached. Happy Cabbage sold its Happy Marketers text-marketing suite to Alpine IQ in June 2025 and now focuses on Happy Buyers. A public Happy Buyers External API entered beta in June 2026 and is documented with a Swagger UI, exposing organization metadata, inventory health, product/product-line inventory, packages, daily sales metadata and full order management
  to API-key holders — the same API the company's own published AI-agent workflows are built on.
image: https://cdn.prod.website-files.com/5d46254e52d2932dcbc10ee9/65cba367661e3aebedb84daf_HCA_Logo_primary.png
layout: provider
modified: '2026-09-16'
name: Happy Cabbage Analytics
nav: Providers
network: true
overview: 'Happy Cabbage Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Blockout Dates API, Daily Sales Metadata API, Identity API, and 11 more. Tagged areas include Cannabis, Retail, Inventory, Analytics, and Purchasing.


  The Happy Cabbage Analytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Happy Cabbage Analytics'' developer surface includes documentation, API reference, engineering blog, support, signup flow, changelog, authentication, and 20 more developer resources.'
plans:
- name: Happy Cabbage Analytics Plans Pricing
  plan_count: 0
  slug: happy-cabbage-analytics-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Happy Cabbage Analytics Rate Limits
  slug: happy-cabbage-analytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Happy Cabbage Analytics API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 7
  slug: happy-cabbage-analytics-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 58.4
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/happy-cabbage-analytics/happy-cabbage-analytics-2026-09-02T145659.png
security:
- kind: authentication
  name: Happy Cabbage Analytics Authentication
  slug: happy-cabbage-analytics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Happy Cabbage Analytics Domain Security
  slug: happy-cabbage-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: happy-cabbage-draft-replenishment-order
  slug: happy-cabbage-analytics-draft-replenishment-order
  url: https://artifacts.apis.io/happy-cabbage-analytics/skills/happy-cabbage-analytics-draft-replenishment-order.md
- name: happy-cabbage-inventory-health-review
  slug: happy-cabbage-analytics-inventory-health-review
  url: https://artifacts.apis.io/happy-cabbage-analytics/skills/happy-cabbage-analytics-inventory-health-review.md
- name: happy-cabbage-manage-product-lines
  slug: happy-cabbage-analytics-manage-product-lines
  url: https://artifacts.apis.io/happy-cabbage-analytics/skills/happy-cabbage-analytics-manage-product-lines.md
slug: happy-cabbage-analytics
tags:
- Cannabis
- Retail
- Inventory
- Analytics
- Purchasing
- Point-of-Sale
- Wholesale
- Demand Forecasting
- Supply Chain
- Agent-Native
website: https://www.happycabbage.io/
---
