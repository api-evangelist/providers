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
  href: https://artifacts.apis.io/voltic/plans/voltic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voltic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/voltic/hosts/voltic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voltic-hosts.yml
- group: other
  href: https://artifacts.apis.io/voltic/vendors/voltic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voltic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voltic/security/voltic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://volticshipping.com/
- group: company
  title: ''
  type: Blog
  url: https://www.volticshipping.com/insights
- group: start
  title: ''
  type: SignUp
  url: https://www.volticshipping.com/customs-sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.volticshipping.com/customs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VolticShipping
- group: operate
  title: ''
  type: Support
  url: https://www.volticshipping.com/contact
coverage:
  checked: '2026-12-24'
  detail: Voltic is a ship-retrofit, liner and customs-brokerage company whose Squarespace site (home, services, customs, sitemap) names no API, developer docs or integration, and api.volticshipping.com plus the VolticShipping GitHub org carry no contract.
  evidence:
  - status: 200
    url: https://www.volticshipping.com/
  - status: 200
    url: https://www.volticshipping.com/sitemap.xml
  - status: 200
    url: https://www.volticshipping.com/customs
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Voltic (Voltic Shipping) is a Cambridge, Massachusetts maritime company backed by Y Combinator that retrofits conventional cargo ships with electric propulsion and autonomous capabilities, operates direct liner services on smaller vessels across inter-Americas trade lanes, and offers a customs brokerage service at a fixed per-filing price. It does not publish a public API, developer documentation or machine-readable contract.
image: http://static1.squarespace.com/static/66e1c393081ba744690ac718/t/66f153d780b48d7e7def85b3/1761121019836/Blue+logo+-+no+background.png?format=1500w
layout: provider
modified: '2026-12-24'
name: Voltic
nav: Providers
network: true
overview: 'Voltic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Maritime, Logistics, and Customs Brokerage.


  Voltic''s developer surface includes engineering blog, signup flow, pricing, support, and 6 more developer resources.'
plans:
- name: Voltic Plans Pricing
  plan_count: 1
  slug: voltic-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voltic Domain Security
  slug: voltic-domain-security
  summary_line: TLSv1.3 · HSTS
slug: voltic
tags:
- Company
- Shipping
- Maritime
- Logistics
- Customs Brokerage
- Decarbonization
- Electric Vessels
website: https://volticshipping.com/
---
