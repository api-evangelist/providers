---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/eplane/llms/eplane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eplane-llms.txt
- group: other
  href: https://artifacts.apis.io/eplane/hosts/eplane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eplane-hosts.yml
- group: other
  href: https://artifacts.apis.io/eplane/vendors/eplane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eplane-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eplane/security/eplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eplane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eplane.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.eplane.ai/news
- group: operate
  title: ''
  type: Support
  url: https://www.eplane.ai/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eplane.ai/about
coverage:
  checked: '2026-10-29'
  detail: The provider's website returns HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files were found at common spec endpoints.
  evidence:
  - status: 200
    url: https://www.eplane.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: ePlane is an Indian aerospace startup developing compact electric vertical take‑off and landing (eVTOL) aircraft for air‑ambulance, air‑taxi, and air‑cargo services. Their flagship e200X platform offers a 3‑passenger cabin, 110 km range, 250 km/h cruise speed, and zero‑emission operation from existing helipads. Founded in 2019 within the IIT Madras incubation cell, ePlane holds a global patent portfolio and has secured DGCA Type Certification approval, positioning it as a leading player in the emerging urban air mobility market.
image: https://www.eplane.ai/opengraph-image.jpg?opengraph-image.0znny89ak1hwz.jpg
layout: provider
modified: '2026-10-29'
name: ePlane
nav: Providers
network: true
overview: 'ePlane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, eVTOL, Air Taxi, and Air Ambulance.


  ePlane''s developer surface includes engineering blog, support, getting-started guide, and 5 more developer resources.'
plans:
- name: ePlane Plans Pricing
  plan_count: 0
  slug: eplane-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: ePlane Rate Limits
  slug: eplane-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 23
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eplane/eplane-2026-11-03T131604.png
security:
- kind: authentication
  name: ePlane Authentication
  slug: eplane-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ePlane Domain Security
  slug: eplane-domain-security
  summary_line: TLSv1.3 · HSTS
slug: eplane
tags:
- Company
- Aviation
- eVTOL
- Air Taxi
- Air Ambulance
- Air Cargo
website: https://www.eplane.ai/
---
