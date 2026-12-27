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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/utusingapore/well-known/utusingapore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/utusingapore-well-known.yml
- group: other
  href: https://artifacts.apis.io/utusingapore/hosts/utusingapore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/utusingapore-hosts.yml
- group: other
  href: https://artifacts.apis.io/utusingapore/vendors/utusingapore-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/utusingapore-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://utu.global/register-your-destination-interests/
- group: company
  title: ''
  type: Newsroom
  url: https://utu.global/media/
- group: docs
  title: ''
  type: Documentation
  url: https://help.utu.global/
- group: auth
  href: https://artifacts.apis.io/utusingapore/security/utusingapore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utusingapore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utu.global/
- group: company
  title: ''
  type: About
  url: https://utu.global/about/
- group: company
  title: ''
  type: Blog
  url: https://utu.global/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.utu.global/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.utu.global/hc/en-us/articles/360043075994-General-Terms-Conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.utu.global/hc/en-us/articles/360043076034-Privacy-Policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ututaxfree/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/utusingapore
created: '2026-12-24'
description: utu is a Singapore-based company that runs a traveller shopping and tax-free rewards platform. Travellers use utu vouchers in the city and at the airport with partner merchants in destinations such as Switzerland and the UAE, and utu works with retailers and businesses to reach international shoppers. The company was co-founded by CEO Asad Jumabhoy and, according to press coverage, launched in 2016 as a cross-border coalition loyalty programme. Its website does not publish a public developer API.
image: https://utu.global/wp-content/uploads/2025/03/utu-icon.svg
layout: provider
modified: '2026-12-24'
name: utu
nav: Providers
network: true
overview: 'utu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Tax-Free Shopping, Loyalty, and Rewards.


  utu''s developer surface includes signup flow, documentation, engineering blog, support, and 11 more developer resources.'
plans:
- name: utu Plans Pricing
  plan_count: 0
  slug: utusingapore-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: utu Rate Limits
  slug: utusingapore-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: utu Domain Security
  slug: utusingapore-domain-security
  summary_line: TLSv1.3 · DMARC
slug: utusingapore
tags:
- Company
- Travel
- Tax-Free Shopping
- Loyalty
- Rewards
- Retail
- Singapore
website: https://utu.global/
---
