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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/downer-group/well-known/downer-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/downer-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/downer-group/hosts/downer-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/downer-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/downer-group/vendors/downer-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/downer-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/downer-group/security/downer-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/downer-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://downergroup.com/
- group: company
  title: ''
  type: Newsroom
  url: https://downergroup.com/news/
- group: operate
  title: ''
  type: Support
  url: https://downergroup.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://downergroup.com/policies/
- group: company
  title: ''
  type: InvestorRelations
  url: https://downergroup.com/investor-centre/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/downer/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/DownerGroup
created: '2026-10-21'
description: Downer Group (Downer) is a leading provider of integrated infrastructure services across Australia and New Zealand, listed on the Australian Securities Exchange and the New Zealand Exchange and employing more than 26,000 people. It works across sectors including airports, defence, education, energy, health, housing, rail, roads and bridges, marine and ports, and facilities management. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); no public API, developer portal or documentation was found on downergroup.com.
image: https://downergroup.com/wp-content/uploads/sites/4/2026/03/Downer-Opengraph-1.png
layout: provider
modified: '2026-10-21'
name: Downer Group
nav: Providers
network: true
overview: 'Downer Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Engineering, Facilities Management, and Transport.


  Downer Group''s developer surface includes support, YouTube channel, and 9 more developer resources.'
plans:
- name: Downer Group Plans Pricing
  plan_count: 0
  slug: downer-group-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Downer Group Rate Limits
  slug: downer-group-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 7.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/downer-group/downer-group-2026-11-03T131004.png
security:
- kind: domain-security
  name: Downer Group Domain Security
  slug: downer-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: downer-group
tags:
- Company
- Infrastructure
- Engineering
- Facilities Management
- Transport
- Australia
- New Zealand
website: https://downergroup.com/
---
