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
- group: other
  href: https://artifacts.apis.io/dalrymple-bay-infrastructure/hosts/dalrymple-bay-infrastructure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dalrymple-bay-infrastructure-hosts.yml
- group: other
  href: https://artifacts.apis.io/dalrymple-bay-infrastructure/vendors/dalrymple-bay-infrastructure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dalrymple-bay-infrastructure-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dalrymple-bay-infrastructure/security/dalrymple-bay-infrastructure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dalrymple-bay-infrastructure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dbinfrastructure.com.au/
- group: company
  title: ''
  type: About
  url: https://dbinfrastructure.com.au/about/overview/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.dbinfrastructure.com.au/
- group: operate
  title: ''
  type: Support
  url: https://dbinfrastructure.com.au/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dbinfrastructure.com.au/privacy-policy/
- group: other
  title: ''
  type: Disclaimer
  url: https://dbinfrastructure.com.au/disclaimer/
- group: start
  title: ''
  type: Login
  url: https://dbinfrastructure.com.au/login/
- group: start
  title: ''
  type: SignUp
  url: https://dbinfrastructure.com.au/register/
- group: other
  href: https://artifacts.apis.io/dalrymple-bay-infrastructure/privacy/dalrymple-bay-infrastructure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dalrymple-bay-infrastructure-privacy-policy.yml
created: '2026-10-21'
description: Dalrymple Bay Infrastructure (DBI) is an ASX-listed Australian infrastructure company whose foundation asset is the Dalrymple Bay Terminal (DBT) in Queensland, described by DBI as the world's largest metallurgical coal export facility and a global gateway from the Bowen Basin. DBI aims to provide safe and efficient terminal infrastructure and services for producers and consumers of Australian coal exports, delivering value to securityholders through stable cashflows and investment in capacity expansion. Its website publishes investor relations material (ASX announcements, reports, distributions), terminal access and regulatory information, sustainability and corporate governance documents. No public developer API, documentation or developer portal was found on its site.
image: https://dbinfrastructure.com.au/wp-content/uploads/2023/10/logo.svg
layout: provider
modified: '2026-10-21'
name: Dalrymple Bay Infrastructure
nav: Providers
network: true
overview: 'Dalrymple Bay Infrastructure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Ports, Coal Export, and Australia.


  Dalrymple Bay Infrastructure''s developer surface includes support, signup flow, and 10 more developer resources.'
plans:
- name: Dalrymple Bay Infrastructure Plans Pricing
  plan_count: 0
  slug: dalrymple-bay-infrastructure-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Dalrymple Bay Infrastructure Rate Limits
  slug: dalrymple-bay-infrastructure-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/dalrymple-bay-infrastructure/dalrymple-bay-infrastructure-2026-11-03T130025.png
security:
- kind: domain-security
  name: Dalrymple Bay Infrastructure Domain Security
  slug: dalrymple-bay-infrastructure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dalrymple-bay-infrastructure
tags:
- Company
- Infrastructure
- Ports
- Coal Export
- Australia
- ASX Listed
- Logistics
website: https://dbinfrastructure.com.au/
---
