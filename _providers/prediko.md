---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Prediko''s public REST API for inventory operations: manage orders and deliveries, read SKUs and procurement suggestions, manage bill-of-materials and production consumption, and sync suppliers and war'
  name: Prediko API
  slug: prediko-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/prediko/plans/prediko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prediko-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.prediko.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://prediko.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.prediko.io/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://api.prediko.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.prediko.io/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.prediko.io/docs/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prediko.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.prediko.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.prediko.io/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prediko.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.prediko.io/product-updates
- group: operate
  href: https://artifacts.apis.io/prediko/changelog/prediko-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prediko-changelog.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prediko.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.prediko.io/integrations
- group: auth
  href: https://artifacts.apis.io/prediko/authentication/prediko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prediko-authentication.yml
- group: design
  href: https://artifacts.apis.io/prediko/lifecycle/prediko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prediko-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prediko/conventions/prediko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prediko-conventions.yml
- group: design
  href: https://artifacts.apis.io/prediko/errors/prediko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prediko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prediko/data-model/prediko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prediko-data-model.yml
- group: design
  href: https://artifacts.apis.io/prediko/conformance/prediko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prediko-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prediko/mcp/prediko-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/prediko-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prediko/llms/prediko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prediko-llms.txt
- group: agent
  href: https://artifacts.apis.io/prediko/well-known/prediko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prediko-well-known.yml
- group: auth
  href: https://artifacts.apis.io/prediko/well-known/prediko-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prediko-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.prediko.io/security
- group: auth
  href: https://artifacts.apis.io/prediko/security/prediko-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prediko-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prediko/security/prediko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prediko-domain-security.yml
- group: other
  href: https://artifacts.apis.io/prediko/privacy/prediko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prediko-privacy-policy.yml
created: '2026-07-17'
description: Prediko is an AI-powered inventory management and planning platform for Shopify D2C and B2B brands, covering demand forecasting, supply and replenishment planning, purchase-order management, raw-materials and bill-of-materials tracking, and multi-location inventory. Prediko exposes a public REST API (https://api.prediko.io/api/v1) authenticated with pk_live_ bearer API keys, letting merchants and integrators manage orders, read SKU stock levels and procurement suggestions, sync suppliers and warehouses, and automate inventory workflows. "Pia" is Prediko's AI inventory agent. The company is backed by Techstars.
image: https://cdn.prod.website-files.com/68ceeb4f2c25c399d42f4726/696653966c56edb6b763849e_predikoinventorymanagement.png
layout: provider
modified: '2026-10-06'
name: Prediko
nav: Providers
network: true
overview: 'Prediko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inventory, Demand Forecasting, Supply Chain, and E-Commerce.


  Prediko''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, changelog, and 22 more developer resources.'
plans:
- name: Prediko Plans Pricing
  plan_count: 2
  slug: prediko-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    base: 31.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 33.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prediko/prediko-2026-09-02T151915.png
security:
- kind: authentication
  name: Prediko Authentication
  slug: prediko-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prediko Domain Security
  slug: prediko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prediko Vulnerability Disclosure
  slug: prediko-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: prediko
tags:
- Company
- Inventory
- Demand Forecasting
- Supply Chain
- E-Commerce
- Shopify
- Purchase Orders
- Retail
- Artificial Intelligence
website: https://prediko.io/
---
