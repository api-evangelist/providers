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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: false
    agentic_commerce: platform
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Single Origin e‑commerce platform
  name: Single Origin API
  slug: single-origin-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/single-origin/llms/single-origin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/single-origin-llms.txt
- group: agent
  href: https://artifacts.apis.io/single-origin/well-known/single-origin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/single-origin-well-known.yml
- group: other
  href: https://artifacts.apis.io/single-origin/hosts/single-origin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/single-origin-hosts.yml
- group: other
  href: https://artifacts.apis.io/single-origin/vendors/single-origin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/single-origin-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.singleo.com.au/pages/privacy-policy-terms-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://singleo.com.au/blogs/news
- group: start
  title: ''
  type: Login
  url: https://singleo.com.au/account/login
- group: auth
  href: https://artifacts.apis.io/single-origin/security/single-origin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/single-origin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://singleo.com.au/
created: '2026-11-30'
description: Single Origin is a specialty coffee retailer offering a curated selection of single‑origin beans, blends, and coffee‑related products. The company operates an online store featuring coffee beans, equipment, merchandise, and subscription services. It emphasizes sustainable sourcing, direct trade relationships with coffee growers, and provides detailed information about coffee origins, processing methods, and brewing guides. Customers can purchase whole beans, ground coffee, and accessories, and learn about the company’s commitment to ethical practices and quality coffee experiences.
image: https://cdn.shopify.com/s/files/1/1103/9622/files/SingleO-logotransparent-1x1-Content-Sync_1a504000-0feb-4699-85a1-9038d84a0943.png?v=1789538234
layout: provider
modified: '2026-11-30'
name: Single Origin
nav: Providers
network: true
overview: Single Origin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Retail, E-Commerce, and Sustainable.
random_paper: 15
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Single Origin Domain Security
  slug: single-origin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: single-origin
tags:
- Company
- Coffee
- Retail
- E-Commerce
- Sustainable
website: https://singleo.com.au/
---
