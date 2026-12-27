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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Flower Shop Network Agentic Access
  operation_count: 11
  slug: flower-shop-network-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.flowershopnetwork.com/api/
  baseurl_source: declared
  description: Token issuance and validation
  name: Flower Shop Network Authentication API
  slug: flower-shop-network-authentication-api
- baseURL: https://api.flowershopnetwork.com/api/
  baseurl_source: declared
  description: Florist directory lookup
  name: Flower Shop Network Florists API
  slug: flower-shop-network-florists-api
- baseURL: https://api.flowershopnetwork.com/api/
  baseurl_source: declared
  description: Wire order receipt, acceptance, sending, and delivery
  name: Flower Shop Network Orders API
  slug: flower-shop-network-orders-api
- baseURL: https://api.flowershopnetwork.com/api/
  baseurl_source: declared
  description: Product catalog access
  name: Flower Shop Network Products API
  slug: flower-shop-network-products-api
artifact_total: 15
collections:
- collection_type: open
  name: Flower Shop Network JSON Authentication API
  slug: open-flower-shop-network-authentication-api
- collection_type: open
  name: Flower Shop Network JSON Authentication Florists API
  slug: open-flower-shop-network-florists-api
- collection_type: open
  name: Flower Shop Network JSON Authentication Orders API
  slug: open-flower-shop-network-orders-api
- collection_type: open
  name: Flower Shop Network JSON Authentication Products API
  slug: open-flower-shop-network-products-api
- collection_type: open
  name: Flower Shop Network JSON API
  slug: open-flower-shop-network
common:
- group: commercial
  href: https://artifacts.apis.io/flower-shop-network/plans/flower-shop-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flower-shop-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flower-shop-network/rate-limits/flower-shop-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flower-shop-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flower-shop-network/finops/flower-shop-network-finops.yml
  title: ''
  type: FinOps
  url: finops/flower-shop-network-finops.yml
- group: other
  href: https://artifacts.apis.io/flower-shop-network/capabilities/flower-shop-network-capability-edges.yml
  title: Flower Shop Network Business Capability Map
  type: CapabilityMap
  url: capabilities/flower-shop-network-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flower-shop-network/agentic-access/flower-shop-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flower-shop-network-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flower-shop-network/security/flower-shop-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flower-shop-network-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flower-shop-network
- group: company
  title: ''
  type: Website
  url: https://www.flowershopnetwork.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.flowershopnetwork.com/
- group: company
  title: ''
  type: Blog
  url: https://www.flowershopnetwork.com/blog/feed/
created: '2025-02-24'
description: Flower Shop Network is a platform that connects customers with local florists across the country. They provide an online marketplace where users can browse and purchase a wide variety of floral arrangements for all occasions, and expose a JSON API for partner POS systems to authenticate, look up products and florists, and exchange wire orders across the FSN florist network.
finops:
- has_sources: false
  method: generated
  name: Flower Shop Network Finops
  primary_unit: request
  service_category: API
  slug: flower-shop-network-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flower-shop-network.png
layout: provider
modified: '2026-05-19'
name: Flower Shop Network
nav: Providers
network: true
overview: 'Flower Shop Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Florists API, Orders API, and 1 more. Tagged areas include Florists, Flowers, Wire Orders, and Point-of-Sale.


  The Flower Shop Network catalog on APIs.io includes 1 Spectral governance ruleset.


  Flower Shop Network''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Flower Shop Network Plans Pricing
  plan_count: 3
  slug: flower-shop-network-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Flower Shop Network Rate Limits
  slug: flower-shop-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Flower Shop Network API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: flower-shop-network-rules
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 43.3
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 20.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flower-shop-network/flower-shop-network-2026-06-20T181329.png
security:
- kind: domain-security
  name: Flower Shop Network Domain Security
  slug: flower-shop-network-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: flower-shop-network
tags:
- Florists
- Flowers
- Wire Orders
- Point-of-Sale
website: https://www.flowershopnetwork.com/
---
