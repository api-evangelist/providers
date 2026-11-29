---
access_model:
  confidence: high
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
  - rate-limits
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Printify Agentic Access
  operation_count: 33
  slug: printify-agentic-access
  summary_line: 33 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Blueprints, print providers, variants, and shipping in the Printify catalog.
  name: Printify Catalog API
  slug: printify-catalog-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Order submission, shipping calculation, production, and cancellation.
  name: Printify Orders API
  slug: printify-orders-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Products in a shop and their publishing lifecycle.
  name: Printify Products API
  slug: printify-products-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Stores connected to a Printify account.
  name: Printify Shops API
  slug: printify-shops-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Artwork uploads to the merchant Media Library.
  name: Printify Uploads API
  slug: printify-uploads-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Event notifications delivered to merchant endpoints.
  name: Printify Webhooks API
  slug: printify-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: Printify Catalog API
  slug: open-printify-catalog-api
- collection_type: open
  name: Printify Catalog Orders API
  slug: open-printify-orders-api
- collection_type: open
  name: Printify Catalog Products API
  slug: open-printify-products-api
- collection_type: open
  name: Printify Catalog Shops API
  slug: open-printify-shops-api
- collection_type: open
  name: Printify Catalog Uploads API
  slug: open-printify-uploads-api
- collection_type: open
  name: Printify Catalog Webhooks API
  slug: open-printify-webhooks-api
- collection_type: open
  name: Printify API
  slug: open-printify
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://printify.com/pricing/
- group: other
  href: https://artifacts.apis.io/printify/capabilities/printify-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/printify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/printify/agentic-access/printify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/printify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/printify/security/printify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printify/security/printify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/printify/authentication/printify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/printify-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://printify.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/printify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/printify
- group: company
  title: ''
  type: Website
  url: https://printify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.printify.com/
- group: commercial
  href: https://artifacts.apis.io/printify/plans/printify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/printify/rate-limits/printify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/printify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/printify/finops/printify-finops.yml
  title: ''
  type: FinOps
  url: finops/printify-finops.yml
created: '2026-06-25'
description: Printify is a print-on-demand marketplace connecting merchants with a global network of print providers. The Printify REST API lets applications manage a Printify shop on a merchant's behalf - browsing the catalog of blueprints and print providers, creating and publishing products, submitting and tracking orders, uploading artwork, and subscribing to webhooks.
finops:
- has_sources: true
  method: generated
  name: Printify Finops
  primary_unit: ''
  service_category: Ecommerce and Fulfillment
  slug: printify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/printify.png
layout: provider
modified: '2026-06-25'
name: Printify
nav: Providers
network: true
overview: 'Printify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catalog API, Orders API, Products API, and 3 more. Tagged areas include Print on Demand, E-Commerce, Marketplace, Fulfillment, and Merchandise.


  The Printify catalog on APIs.io includes 1 Spectral governance ruleset.


  Printify''s developer surface includes pricing, authentication, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Printify Plans Pricing
  plan_count: 3
  slug: printify-plans-pricing
- name: Printify Price Estimates
  plan_count: 0
  slug: printify-price-estimates
random_paper: 1
rate_limits:
- limit_count: 4
  name: Printify Rate Limits
  slug: printify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Printify API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: printify-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 35.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 13.1
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/printify/printify-2026-09-02T152036.png
security:
- kind: authentication
  name: Printify Authentication
  slug: printify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Printify Domain Security
  slug: printify-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Printify Vulnerability Disclosure
  slug: printify-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: printify
tags:
- Print on Demand
- E-Commerce
- Marketplace
- Fulfillment
- Merchandise
website: https://printify.com/
---
