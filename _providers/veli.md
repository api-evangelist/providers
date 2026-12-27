---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Veli Agentic Access
  operation_count: 10
  slug: veli-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 5
apis:
- baseURL: https://api.veli.io/v1
  baseurl_source: spec
  description: Buy/sell order execution signals
  name: Veli Orders API
  slug: veli-orders-api
- baseURL: https://api.veli.io/v1
  baseurl_source: spec
  description: Portfolio performance and returns
  name: Veli Performance API
  slug: veli-performance-api
- baseURL: https://api.veli.io/v1
  baseurl_source: spec
  description: User portfolio creation and management
  name: Veli Portfolios API
  slug: veli-portfolios-api
- baseURL: https://api.veli.io/v1
  baseurl_source: spec
  description: Portfolio holdings and allocations
  name: Veli Positions API
  slug: veli-positions-api
- baseURL: https://api.veli.io/v1
  baseurl_source: spec
  description: Investment strategy catalog and configuration
  name: Veli Strategies API
  slug: veli-strategies-api
artifact_total: 52
collections:
- collection_type: open
  name: Veli Orders API
  slug: open-veli-orders-api
- collection_type: open
  name: Veli Orders Performance API
  slug: open-veli-performance-api
- collection_type: open
  name: Veli Orders Portfolios API
  slug: open-veli-portfolios-api
- collection_type: open
  name: Veli Orders Positions API
  slug: open-veli-positions-api
- collection_type: open
  name: Veli Orders Strategies API
  slug: open-veli-strategies-api
- collection_type: open
  name: Veli API
  slug: open-veli
common:
- group: commercial
  href: https://artifacts.apis.io/veli/plans/veli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veli-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veli/rate-limits/veli-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veli-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veli/finops/veli-finops.yml
  title: ''
  type: FinOps
  url: finops/veli-finops.yml
- group: agent
  href: https://artifacts.apis.io/veli/agentic-access/veli-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veli-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/veli/security/veli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veli-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/veli/authentication/veli-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veli-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://veli.io/
- group: start
  title: ''
  type: Portal
  url: https://veli.io/
- group: docs
  title: ''
  type: Documentation
  url: https://veli.io/
- group: design
  href: https://artifacts.apis.io/veli/rules/veli-spectral-rules.yml
  title: Veli API Spectral Rules
  type: SpectralRules
  url: rules/veli-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/veli/vocabulary/veli-vocabulary.yml
  title: Veli Vocabulary
  type: Vocabulary
  url: vocabulary/veli-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://veli.io/feed/
created: '2026-03-16'
description: Veli provides crypto investment strategies via API, enabling platforms to offer smart investment solutions while handling running investment strategies, buying, selling, rebalancing, and fee collection behind the scenes. Partners retain custody and execution while Veli manages the strategy logic.
examples:
- key_count: 3
  name: Veli Asset Allocation Example
  slug: veli-asset-allocation-example
- key_count: 4
  name: Veli Create Portfolio Request Example
  slug: veli-create-portfolio-request-example
- key_count: 4
  name: Veli Order Example
  slug: veli-order-example
- key_count: 7
  name: Veli Performance Response Example
  slug: veli-performance-response-example
- key_count: 8
  name: Veli Portfolio Example
  slug: veli-portfolio-example
- key_count: 7
  name: Veli Position Example
  slug: veli-position-example
- key_count: 10
  name: Veli Strategy Example
  slug: veli-strategy-example
features:
- description: Deploy pre-built or custom crypto investment strategies including index tracking, theme portfolios, and algorithmic rebalancing.
  name: Automated Investment Strategies
- description: Automatic portfolio rebalancing to maintain target allocations as market prices shift, with configurable rebalancing thresholds.
  name: Portfolio Rebalancing
- description: Partners retain full custody and execution of assets while Veli provides the strategy logic, signals, and portfolio management.
  name: Partner Custody
- description: Built-in fee management for partner platforms to charge management fees on invested assets with automated collection workflows.
  name: Fee Collection
- description: Portfolio performance metrics, returns, allocation breakdowns, and transaction history for investor reporting and dashboards.
  name: Performance Reporting
finops:
- has_sources: false
  method: generated
  name: Veli Finops
  primary_unit: request
  service_category: API
  slug: veli-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/veli.png
integrations:
- description: Integrate with major crypto exchanges for execution of buy/sell orders triggered by Veli strategy signals.
  name: Crypto Exchanges
- description: Connect portfolio data to tracking apps and dashboards via Veli performance and allocation APIs.
  name: Portfolio Trackers
- description: Integrate identity verification and compliance checks with Veli user management for regulated investment products.
  name: KYC/AML Providers
json_schemas:
- name: AssetAllocation
  property_count: 3
  slug: veli-asset-allocation
- name: CreatePortfolioRequest
  property_count: 4
  slug: veli-create-portfolio-request
- name: Order
  property_count: 4
  slug: veli-order
- name: PerformanceResponse
  property_count: 7
  slug: veli-performance-response
- name: Portfolio
  property_count: 8
  slug: veli-portfolio
- name: Position
  property_count: 7
  slug: veli-position
- name: Strategy
  property_count: 10
  slug: veli-strategy
json_structures:
- name: Veli Asset Allocation Structure
  property_count: 3
  slug: veli-asset-allocation-structure
- name: Veli Create Portfolio Request Structure
  property_count: 4
  slug: veli-create-portfolio-request-structure
- name: Veli Order Structure
  property_count: 4
  slug: veli-order-structure
- name: Veli Performance Response Structure
  property_count: 7
  slug: veli-performance-response-structure
- name: Veli Portfolio Structure
  property_count: 8
  slug: veli-portfolio-structure
- name: Veli Position Structure
  property_count: 7
  slug: veli-position-structure
- name: Veli Strategy Structure
  property_count: 10
  slug: veli-strategy-structure
layout: provider
modified: '2026-05-19'
name: Veli
nav: Providers
network: true
overview: 'Veli is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Orders API, Performance API, Portfolios API, and 2 more. Tagged areas include Cryptocurrency, DeFi, Finance, Investment, and Portfolio Management.


  The Veli catalog on APIs.io includes 2 Spectral governance rulesets.


  Veli''s developer surface includes authentication, developer portal, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Veli Plans Pricing
  plan_count: 3
  slug: veli-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Veli Rate Limits
  slug: veli-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Veli — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: veli-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Veli API Rules
  rule_count: 36
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 22
  slug: veli-spectral-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.0
    catalog_earned_first_party: 0.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 26.6
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/veli/veli-2026-06-20T200905.png
security:
- kind: authentication
  name: Veli Authentication
  slug: veli-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Veli Domain Security
  slug: veli-domain-security
  summary_line: TLSv1.2 · DMARC
slug: veli
tags:
- Cryptocurrency
- DeFi
- Finance
- Investment
- Portfolio Management
use_cases:
- description: Exchanges integrate Veli to offer automated investment portfolios (crypto index funds, theme portfolios) to their retail user base.
  name: Crypto Exchange Investment Products
- description: Neobanks and fintech apps add crypto investment strategy features powered by Veli while maintaining regulatory compliance and custody.
  name: Neobank Wealth Features
- description: Build automated crypto wealth management products with goal-based portfolio construction, risk profiling, and rebalancing automation.
  name: Robo-Advisor for Crypto
- description: Launch branded crypto investment products using Veli's strategy engine without building portfolio management infrastructure.
  name: White-Label Investment Platform
website: https://veli.io/
---
