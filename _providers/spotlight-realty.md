---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- group: build
  href: https://artifacts.apis.io/spotlight-realty/integrations/spotlight-realty-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spotlight-realty-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/spotlight-realty/plans/spotlight-realty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spotlight-realty-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/spotlight-realty/hosts/spotlight-realty-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spotlight-realty-hosts.yml
- group: other
  href: https://artifacts.apis.io/spotlight-realty/vendors/spotlight-realty-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spotlight-realty-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spotlight-realty/security/spotlight-realty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotlight-realty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spotlight.realty/
- group: company
  title: ''
  type: About
  url: https://spotlight.realty/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spotlight.realty/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spotlight.realty/terms-of-service
created: '2026-12-23'
description: Spotlight Realty is a Y Combinator-backed, AI-powered real estate brokerage serving New York City and Long Island. Its AI agent responds to inquiries, schedules showings, follows up with prospects and helps with applications, while the brokerage handles staging, photography and virtual tours, MLS listing and syndication to platforms such as Zillow, StreetEasy and Realtor.com, offer review and digital closing, for home sellers, landlords and enterprise clients at reduced commission rates. No public developer API, documentation or developer portal was found on its site.
image: https://spotlight.realty/icon.svg
layout: provider
modified: '2026-12-23'
name: Spotlight Realty
nav: Providers
network: true
overview: Spotlight Realty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Artificial Intelligence, Brokerage, and Property Listings.
plans:
- name: Spotlight Realty Plans Pricing
  plan_count: 1
  slug: spotlight-realty-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Spotlight Realty Rate Limits
  slug: spotlight-realty-rate-limits
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spotlight Realty Domain Security
  slug: spotlight-realty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spotlight-realty
tags:
- Company
- Real Estate
- Artificial Intelligence
- Brokerage
- Property Listings
- Leasing
- PropTech
website: https://spotlight.realty/
---
