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
api_count: 1
apis:
- description: 'Data Access Features offered to approved You Got Listings Team accounts as a paid add-on: APIs and XML custom feeds for sending eligible rental listing data to a client''s website, apps, social media a'
  name: YGL API and Custom Feeds
  slug: ygl-api-and-custom-feeds
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/you-got-listings/plans/you-got-listings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/you-got-listings-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/you-got-listings/hosts/you-got-listings-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/you-got-listings-hosts.yml
- group: build
  href: https://artifacts.apis.io/you-got-listings/integrations/you-got-listings-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/you-got-listings-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.yougotlistings.com/
- group: auth
  href: https://artifacts.apis.io/you-got-listings/security/you-got-listings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/you-got-listings-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yougotlistings.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.yougotlistings.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.yougotlistings.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yougotlistings.com/terms
- group: commercial
  title: ''
  type: UsageTerms
  url: https://www.yougotlistings.com/api-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yougotlistings.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.yougotlistings.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.yougotlistings.com/privacy-policy
created: '2026-12-24'
description: 'You Got Listings (YGL, You Got Listings, Inc.) is all-in-one rental listing software for real estate professionals: listing management, unified search across advertised, public and MLS rental inventory, listing syndication to rental websites, renter lead management, showing automation, rental applications, TransUnion credit and background reports, and leases with e-signatures. Team accounts can add API access and custom XML data feeds, governed by YGL''s API and Custom Feed Agreement, to send eligible listing data to websites, apps and marketing tools.'
image: https://www.yougotlistings.com/marketing-2026/og.jpg
layout: provider
modified: '2026-12-24'
name: You Got Listings
nav: Providers
network: true
overview: 'You Got Listings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Rentals, Listings, and Property Management.


  You Got Listings'' developer surface includes pricing, support, and 11 more developer resources.'
plans:
- name: You Got Listings Plans Pricing
  plan_count: 4
  slug: you-got-listings-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: You Got Listings Rate Limits
  slug: you-got-listings-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: You Got Listings Domain Security
  slug: you-got-listings-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: you-got-listings
tags:
- Company
- Real Estate
- Rentals
- Listings
- Property Management
- Leasing
- Tenant Screening
- CRM
website: https://www.yougotlistings.com/
---
