---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/renthop/plans/renthop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renthop-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/renthop/hosts/renthop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/renthop-hosts.yml
- group: build
  href: https://artifacts.apis.io/renthop/integrations/renthop-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/renthop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/renthop/vendors/renthop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/renthop-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.renthop.com/
- group: auth
  href: https://artifacts.apis.io/renthop/security/renthop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renthop-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.renthop.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.renthop.com/agent-guide/welcome-aboard
- group: operate
  title: ''
  type: Support
  url: https://www.renthop.com/agent-guide/agent-faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.renthop.com/account/advertise
- group: start
  title: ''
  type: Login
  url: https://www.renthop.com/account/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.renthop.com/resources/press
- group: company
  title: ''
  type: About
  url: https://www.renthop.com/resources/about
- group: commercial
  title: ''
  type: TermsOfService
  url: http://www.renthop.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.renthop.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://privacy.renthop.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://privacy.renthop.com/privacy-policy
created: '2026-12-23'
description: RentHop is a New York-based apartment rental marketplace, operated by LM2 Research, Inc., that ranks rental listings by quality using its HopScore algorithms rather than by price or posting date, and serves renters across most major U.S. cities. Agents, landlords and management companies advertise listings a la carte or through Pro Plans with monthly Pro Credits, and brokerages can syndicate listings into RentHop slots via XML feeds in third-party formats such as RealtyMX, OLR and Nestio. RentHop publishes no public developer API; its feed specification is available only on request.
image: https://www.renthop.com/images/renthop_icon_small.png
layout: provider
modified: '2026-12-23'
name: RentHop
nav: Providers
network: true
overview: 'RentHop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Rentals, Apartments, and Marketplace.


  RentHop''s developer surface includes engineering blog, documentation, support, pricing, and 13 more developer resources.'
plans:
- name: RentHop Plans Pricing
  plan_count: 4
  slug: renthop-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: RentHop Rate Limits
  slug: renthop-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RentHop Domain Security
  slug: renthop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: renthop
tags:
- Company
- Real Estate
- Rentals
- Apartments
- Marketplace
- Listings
- Property Listing Syndication
website: https://www.renthop.com/
---
