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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/servicebox-io/plans/servicebox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servicebox-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/servicebox-io/llms/servicebox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servicebox-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/servicebox-io/well-known/servicebox-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/servicebox-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/servicebox-io/hosts/servicebox-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servicebox-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/servicebox-io/vendors/servicebox-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/servicebox-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/servicebox-io/security/servicebox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicebox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servicebox.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.servicebox.io/dashboard
- group: start
  title: ''
  type: Login
  url: https://servicebox.io/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://servicebox.io/pricing
- group: start
  title: ''
  type: Sandbox
  url: https://servicebox.io/apis/gold?tab=playground
- group: start
  title: ''
  type: SignUp
  url: https://servicebox.io/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://servicebox.io/status
- group: operate
  title: ''
  type: Support
  url: https://servicebox.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://servicebox.io/terms
- group: commercial
  href: https://artifacts.apis.io/servicebox-io/terms/servicebox-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/servicebox-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/servicebox-io/eligibility/servicebox-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/servicebox-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/servicebox-io/data-license/servicebox-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/servicebox-io-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: API reference page https://servicebox.io/apis returned 404, indicating no public developer documentation.
  evidence:
  - status: 404
    url: https://servicebox.io/apis
  reason: no-developer-program
  state: none
created: '2026-10-31'
description: ServiceBox.io provides a suite of APIs delivering global and local data for Europe and Turkey, covering markets, weather, geography, and more. The platform offers developers easy access to real-time and historical datasets, with comprehensive documentation, sandbox environments, and flexible pricing plans, enabling integration into applications across industries.
image: https://servicebox.io/og/servicebox-tr.png
layout: provider
modified: '2026-10-31'
name: servicebox-io
nav: Providers
network: true
overview: 'servicebox-io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Europe, and Turkey.


  servicebox-io''s developer surface includes engineering blog, pricing, sandbox, signup flow, support, and 13 more developer resources.'
plans:
- name: servicebox-io Plans Pricing
  plan_count: 4
  slug: servicebox-io-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 21.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.1
  coverage:
    artifact_dirs: 13
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/servicebox-io/servicebox-io-2026-11-03T143048.png
security:
- kind: domain-security
  name: servicebox-io Domain Security
  slug: servicebox-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: servicebox-io
tags:
- Company
- Data
- Europe
- Turkey
website: https://servicebox.io/
---
