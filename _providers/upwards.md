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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/upwards/llms/upwards-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upwards-llms.txt
- group: other
  href: https://artifacts.apis.io/upwards/hosts/upwards-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upwards-hosts.yml
- group: other
  href: https://artifacts.apis.io/upwards/vendors/upwards-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upwards-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upwards.com/
- group: start
  title: ''
  type: Login
  url: https://upwards.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.upwards.com/
- group: auth
  href: https://artifacts.apis.io/upwards/security/upwards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upwards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upwards.com/
- group: company
  title: ''
  type: About
  url: https://upwards.com/about
- group: company
  title: ''
  type: Blog
  url: https://upwards.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.upwards.com/en/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upwards.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upwards.com/privacy
- group: company
  title: ''
  type: Press
  url: https://upwards.com/page/press
- group: other
  title: ''
  type: X-SecondaryMarket
  url: https://www.nasdaqprivatemarket.com/company/upwards/
created: '2026-12-24'
description: Upwards (formerly WeeCare) is a Los Angeles-based childcare network and care benefits company that matches families with daycares, preschools, nannies, babysitters and caregivers, and helps in-home and center-based childcare providers grow their programs. It also offers employer-sponsored childcare benefits. The company is privately held and is listed on secondary marketplaces such as Nasdaq Private Market; no public developer API or developer portal is published on upwards.com.
image: https://static.upwards.com/images/home/upwards-og.png
layout: provider
modified: '2026-12-24'
name: Upwards
nav: Providers
network: true
overview: 'Upwards is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Childcare, Daycare, Marketplace, and Employee Benefits.


  Upwards'' developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 9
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
    discoverability: 57.1
    operational_transparency: 14.3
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
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upwards Domain Security
  slug: upwards-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: upwards
tags:
- Company
- Childcare
- Daycare
- Marketplace
- Employee Benefits
- Family Services
website: https://upwards.com/
---
