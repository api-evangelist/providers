---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The PrestaShop Webservice API enables third-party applications to access and manage shop data through CRUD operations on 60+ resources including products, categories, orders, customers, carriers, stoc
  name: PrestaShop Webservice API
  slug: prestashop-webservice-api
- description: The PrestaShop Admin API is a modern REST API introduced in PrestaShop 9 based on API Platform framework using CQRS patterns. It supports OAuth 2.0 client credentials authentication and provides acces
  name: PrestaShop Admin API
  slug: prestashop-admin-api
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PrestaShop/PrestaShop/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PrestaShop/PrestaShop/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/PrestaShop/PrestaShop/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/PrestaShop/PrestaShop/blob/develop/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/prestashop/security/prestashop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prestashop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prestashop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://devdocs.prestashop-project.org/9/webservice/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/PrestaShop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prestashop
- group: company
  title: ''
  type: Blog
  url: https://build.prestashop-project.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://prestashop.com/prestashop-offers/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prestashop.com/
- group: other
  title: ''
  type: X
  url: https://x.com/PrestaShop
- group: commercial
  href: https://artifacts.apis.io/prestashop/plans/prestashop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prestashop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prestashop/rate-limits/prestashop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prestashop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prestashop/finops/prestashop-finops.yml
  title: ''
  type: FinOps
  url: finops/prestashop-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/prestashop/skills
created: '2026-06-13'
description: PrestaShop is an open-source e-commerce platform with a REST API for managing products, categories, orders, customers, carriers, stock, and tax rules for online stores. The Webservice API provides full CRUD access to 60+ shop resources using HTTP Basic authentication, while the newer Admin API supports OAuth 2.0 client credentials for programmatic store management.
finops:
- has_sources: false
  method: generated
  name: PrestaShop Finops
  primary_unit: ''
  service_category: ''
  slug: prestashop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prestashop.png
layout: provider
modified: '2026-06-13'
name: PrestaShop
nav: Providers
network: true
overview: 'PrestaShop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Open Source, Product, Order, and Customers.


  PrestaShop''s developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: PrestaShop Plans Pricing
  plan_count: 3
  slug: prestashop-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: PrestaShop Rate Limits
  slug: prestashop-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prestashop/prestashop-2026-06-20T192052.png
security:
- kind: domain-security
  name: PrestaShop Domain Security
  slug: prestashop-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: prestashop
tags:
- E-Commerce
- Open Source
- Product
- Order
- Customers
- Inventory
- Catalog
- Carrier
- Stocks
- Tax
website: https://www.prestashop.com/
---
