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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gridserve/plans/gridserve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridserve-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gridserve/hosts/gridserve-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridserve-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gridserve.com/legal-area/terms-and-conditions-for-use-of-a-gridserve-ev-charging-facility/
- group: start
  title: ''
  type: SignUp
  url: https://www.gridserve.com/sign-up-now-for-automated-charging-receipts-direct-to-your-inbox-every-time-you-plug-in/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gridserve.com/news/
- group: auth
  href: https://artifacts.apis.io/gridserve/security/gridserve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridserve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gridserve.com
- group: operate
  title: ''
  type: Support
  url: https://www.gridserve.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gridserve.com/pricing-2/
- group: commercial
  title: ''
  type: PrivacyNotice
  url: https://www.gridserve.com/legal-area/privacy-notice/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://gridserve.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Gridserve operates an award‑winning nationwide electric vehicle (EV) charging network across the United Kingdom. The company provides reliable, fast, and contactless charging at a growing number of locations, including retail sites, workplaces, and dedicated charging hubs. Gridserve’s platform includes a mobile app for drivers to locate, start, and pay for charging sessions, as well as backend services for operators to manage stations, monitor performance, and integrate with energy markets. Their mission is to make EV charging easy and accessible, supporting the transition to sustainable transport.
layout: provider
modified: '2026-12-13'
name: Gridserve
nav: Providers
network: true
overview: 'Gridserve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Energy, Sustainability, and United Kingdom.


  Gridserve''s developer surface includes signup flow, support, pricing, and 7 more developer resources.'
plans:
- name: Gridserve Plans Pricing
  plan_count: 6
  slug: gridserve-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gridserve Domain Security
  slug: gridserve-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gridserve
tags:
- Company
- EV Charging
- Energy
- Sustainability
- United Kingdom
website: https://www.gridserve.com
---
