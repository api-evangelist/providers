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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mojave-energy-systems/well-known/mojave-energy-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mojave-energy-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/mojave-energy-systems/hosts/mojave-energy-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mojave-energy-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/mojave-energy-systems/vendors/mojave-energy-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mojave-energy-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mojavehvac.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://mojavehvac.com/support/training-sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mojavehvac.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://mojavehvac.com/press/mojave-is-taking-orders/
- group: other
  title: ''
  type: Leadership
  url: https://mojavehvac.com/leadership/
- group: auth
  href: https://artifacts.apis.io/mojave-energy-systems/security/mojave-energy-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojave-energy-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mojavehvac.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mojavehvac.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Mojave Energy Systems designs and manufactures advanced humidity‑first HVAC solutions for commercial and industrial applications. Their technology leverages liquid desiccant dehumidification to improve indoor air quality, reduce energy consumption, and protect sensitive equipment in data centers, hospitals, and manufacturing facilities. The company provides a portfolio of products, including the ArctiDry DX and ArctiDry Hydro systems, along with performance tools and a network of certified representatives.
image: https://mojavehvac.com/wp-content/uploads/2023/08/Mojave-Logos-03-e1693077656531.png
layout: provider
modified: '2026-12-16'
name: Mojave Energy Systems
nav: Providers
network: true
overview: 'Mojave Energy Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HVAC, Dehumidification, Industrial, and Data Center.


  Mojave Energy Systems'' developer surface includes support and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mojave Energy Systems Domain Security
  slug: mojave-energy-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mojave-energy-systems
tags:
- Company
- HVAC
- Dehumidification
- Industrial
- Data Center
website: https://mojavehvac.com/
---
