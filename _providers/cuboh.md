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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Cuboh Agentic Access
  operation_count: 20
  slug: cuboh-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: https://core.cuboh.net
  baseurl_source: declared
  description: Merchant (location) status and integration completion.
  name: Cuboh Locations API
  slug: cuboh-locations-api
- baseURL: https://core.cuboh.net
  baseurl_source: declared
  description: Menu retrieval, push, creation, update, and validation.
  name: Cuboh Menu API
  slug: cuboh-menu-api
- baseURL: https://core.cuboh.net
  baseurl_source: declared
  description: Order creation, retrieval, and lifecycle actions.
  name: Cuboh Orders API
  slug: cuboh-orders-api
- baseURL: https://core.cuboh.net
  baseurl_source: declared
  description: Signed event notifications delivered to partner-hosted URLs.
  name: Cuboh Webhooks API
  slug: cuboh-webhooks-api
artifact_total: 16
collections:
- collection_type: open
  name: Cuboh Integration Locations API
  slug: open-cuboh-locations-api
- collection_type: open
  name: Cuboh Integration Locations Menu API
  slug: open-cuboh-menu-api
- collection_type: open
  name: Cuboh Integration Locations Orders API
  slug: open-cuboh-orders-api
- collection_type: open
  name: Cuboh Integration API
  slug: open-cuboh
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cuboh.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cuboh.com/pricing
- group: other
  href: https://artifacts.apis.io/cuboh/capabilities/cuboh-capability-edges.yml
  title: Cuboh Business Capability Map
  type: CapabilityMap
  url: capabilities/cuboh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cuboh/agentic-access/cuboh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cuboh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cuboh/security/cuboh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuboh-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cuboh/authentication/cuboh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuboh-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getcuboh
- group: company
  title: ''
  type: Website
  url: https://www.cuboh.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cuboh.com/direct
- group: commercial
  href: https://artifacts.apis.io/cuboh/plans/cuboh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cuboh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cuboh/rate-limits/cuboh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cuboh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cuboh/finops/cuboh-finops.yml
  title: ''
  type: FinOps
  url: finops/cuboh-finops.yml
created: '2026-06-21'
description: Cuboh is a restaurant online-ordering management platform that consolidates third-party delivery and pickup orders (DoorDash, Uber Eats, Grubhub, and more) onto a single tablet and into the restaurant POS. For technology partners, Cuboh exposes partner-gated Direct and Connect integration APIs covering orders, menus, merchant locations, and webhooks. API access is provisioned by Cuboh during a partner onboarding and QA-certification process; there is no public self-serve signup.
finops:
- has_sources: true
  method: generated
  name: Cuboh Finops
  primary_unit: ''
  service_category: Management and Governance
  slug: cuboh-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cuboh.png
layout: provider
modified: '2026-10-06'
name: Cuboh
nav: Providers
network: true
overview: 'Cuboh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Locations API, Menu API, Orders API, and 1 more. Tagged areas include Restaurant, Online Ordering, Delivery, Point-of-Sale, and Order Aggregation.


  The Cuboh catalog on APIs.io includes 1 Spectral governance ruleset.


  Cuboh''s developer surface includes engineering blog, pricing, authentication, documentation, and 8 more developer resources.'
plans:
- name: Cuboh Plans Pricing
  plan_count: 7
  slug: cuboh-plans-pricing
- name: Cuboh Price Estimates
  plan_count: 0
  slug: cuboh-price-estimates
random_paper: 9
rate_limits:
- limit_count: 5
  name: Cuboh Rate Limits
  slug: cuboh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Cuboh API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: cuboh-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 52.3
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 30.1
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
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cuboh/cuboh-2026-07-25T210903.png
security:
- kind: authentication
  name: Cuboh Authentication
  slug: cuboh-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cuboh Domain Security
  slug: cuboh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cuboh
tags:
- Restaurant
- Online Ordering
- Delivery
- Point-of-Sale
- Order Aggregation
website: https://www.cuboh.com/
---
