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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ListingSpark provides real estate listing services. API documentation is available at the app subdomain.
  name: ListingSpark API
  slug: listingspark-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/listingspark/plans/listingspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listingspark-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/listingspark/llms/listingspark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listingspark-llms.txt
- group: agent
  href: https://artifacts.apis.io/listingspark/well-known/listingspark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listingspark-well-known.yml
- group: other
  href: https://artifacts.apis.io/listingspark/hosts/listingspark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listingspark-hosts.yml
- group: other
  href: https://artifacts.apis.io/listingspark/vendors/listingspark-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listingspark-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.listingspark.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.listingspark.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.listingspark.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.listingspark.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://www.listingspark.com/blog
- group: auth
  href: https://artifacts.apis.io/listingspark/security/listingspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listingspark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.listingspark.com/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 403
    url: https://app.listingspark.com/openapi.json
  - status: 403
    url: https://app.listingspark.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: ListingSpark is a licensed brokerage that offers a software‑driven platform for buying and selling residential real estate in Texas, Florida, Georgia, and Tennessee. It provides flat‑fee services for homeowners, investors, and buyers, handling MLS listings, showings, negotiations, and closing support without charging a percentage commission.
layout: provider
modified: '2026-12-05'
name: ListingSpark
nav: Providers
network: true
overview: 'ListingSpark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, MLS, Flat Fee Brokerage, Home Sellers, and Home Buyers.


  ListingSpark''s developer surface includes pricing, getting-started guide, engineering blog, and 9 more developer resources.'
plans:
- name: ListingSpark Plans Pricing
  plan_count: 7
  slug: listingspark-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.11
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listingspark/listingspark-2026-12-08T224921.png
security:
- kind: domain-security
  name: ListingSpark Domain Security
  slug: listingspark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: listingspark
tags:
- Real Estate
- MLS
- Flat Fee Brokerage
- Home Sellers
- Home Buyers
- Investor
website: https://www.listingspark.com/
---
