---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Adobe Commerce providing access to products, catalogs, categories, customers, carts, checkout, orders, inventory, sales rules, CMS content, and store configuration. Endpoints follow the p
  name: Adobe Commerce REST API
  slug: adobe-commerce-rest-api
- description: GraphQL API for Adobe Commerce optimized for headless storefronts, progressive web apps, and mobile experiences. Provides queries and mutations for products, categories, carts, checkout, customers, an
  name: Adobe Commerce GraphQL API
  slug: adobe-commerce-graphql-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/adobe-commerce/security/adobe-commerce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adobe-commerce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adobe-commerce/security/adobe-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adobe-commerce-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adobe-commerce
- group: company
  title: ''
  type: Website
  url: https://business.adobe.com/products/magento/magento-commerce.html
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/commerce/webapi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.adobe.com/commerce/
- group: start
  title: ''
  type: Signup
  url: https://business.adobe.com/products/magento/get-started.html
- group: commercial
  title: ''
  type: Pricing
  url: https://business.adobe.com/products/magento/magento-commerce.html
- group: operate
  title: ''
  type: Support
  url: https://experienceleague.adobe.com/en/docs/commerce
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magento
created: '2026-05-11'
description: Adobe Commerce (formerly Magento Commerce) is an enterprise e-commerce platform for building and operating online storefronts, marketplaces, and B2B/B2C catalogs across web, mobile, and headless experiences. The Adobe Commerce Web APIs expose REST and GraphQL access to products, categories, customers, carts, orders, inventory, and configuration with OAuth 1.0a and token-based (Bearer) authentication against a merchant-hosted base URL.
graphqls:
- description: GraphQL API for Adobe Commerce optimized for headless storefronts, progressive web apps, and mobile experiences. Provides queries and mutations for products, categories, carts, checkout, customers, an
  name: Adobe Commerce GraphQL API
  slug: adobe-commerce-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adobe-commerce.png
layout: provider
modified: '2026-05-11'
name: Adobe Commerce
nav: Providers
network: true
overview: 'Adobe Commerce is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Commerce, Magento, Adobe, and Online Store.


  Adobe Commerce''s developer surface includes documentation, signup flow, pricing, support, and 6 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.06
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adobe-commerce/adobe-commerce-2026-06-20T164845.png
security:
- kind: domain-security
  name: Adobe Commerce Domain Security
  slug: adobe-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adobe Commerce Vulnerability Disclosure
  slug: adobe-commerce-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: adobe-commerce
tags:
- E-Commerce
- Commerce
- Magento
- Adobe
- Online Store
- Marketplace
website: https://business.adobe.com/products/magento/magento-commerce.html
---
