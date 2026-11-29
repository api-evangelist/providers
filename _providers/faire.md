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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.4
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: REST API for Faire brands to manage products, inventory, orders, shipments, and returns.
  name: Faire External API v2 (Brand)
  slug: external-api-v2-brand
- description: REST API endpoints for retailers to browse products, place orders, and manage their account on Faire.
  name: Faire External API v2 (Retailer)
  slug: external-api-v2-retailer
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.faire.com/news
- group: auth
  href: https://artifacts.apis.io/faire/security/faire-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faire-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faire/security/faire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faire-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Faire
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fairewholesale
- group: company
  title: ''
  type: Website
  url: https://www.faire.com/
- group: other
  title: ''
  type: Developer
  url: https://developers.faire.com/docs
- group: commercial
  href: https://artifacts.apis.io/faire/plans/faire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/faire/rate-limits/faire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/faire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/faire/finops/faire-finops.yml
  title: ''
  type: FinOps
  url: finops/faire-finops.yml
created: '2026-05-08'
description: 'Faire is a wholesale marketplace connecting independent retailers with brands. The Faire External API v2 supports both sides of the marketplace: brand-side endpoints for products, orders, inventory, and shipments, and retailer-side endpoints for browsing and ordering.'
finops:
- has_sources: true
  method: generated
  name: Faire Finops
  primary_unit: ''
  service_category: Marketplace
  slug: faire-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/faire.png
layout: provider
modified: '2026-10-06'
name: Faire
nav: Providers
network: true
overview: 'Faire is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Wholesale, Retail, and E-Commerce.


  Faire''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Faire Plans Pricing
  plan_count: 2
  slug: faire-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Faire Rate Limits
  slug: faire-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.9
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/faire/faire-2026-10-11T185227.png
security:
- kind: domain-security
  name: Faire Domain Security
  slug: faire-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Faire Vulnerability Disclosure
  slug: faire-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: faire
tags:
- Marketplace
- Wholesale
- Retail
- E-Commerce
website: https://www.faire.com/
---
