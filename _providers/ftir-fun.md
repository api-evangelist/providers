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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API and MCP for FTIR spectrum search, analysis, and tools.
  name: FTIR.fun API
  slug: ftir-fun-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ftir-fun/plans/ftir-fun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ftir-fun-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ftir-fun/well-known/ftir-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ftir-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/ftir-fun/hosts/ftir-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ftir-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/ftir-fun/vendors/ftir-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ftir-fun-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ftir-fun/security/ftir-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ftir-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ftir.fun/
- group: docs
  title: ''
  type: Documentation
  url: https://ftir.fun/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://ftir.fun/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ftir.fun/online-analysis/
- group: commercial
  title: ''
  type: Pricing
  url: https://ftir.fun/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ftir.fun/terms_conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ftir.fun/privacy_policy/
- group: operate
  title: ''
  type: Support
  url: https://ftir.fun/contact/
coverage:
  checked: '2026-11-09'
  detail: API documentation page renders via JavaScript and blocks direct spec fetches, providing only HTML UI.
  evidence:
  - status: 200
    url: https://ftir.fun/api-docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FTIR.fun provides an online platform for free and paid FTIR and infrared spectrum search, analysis, and AI-driven interpretation. It hosts a library of over 320,000 reference spectra, offers tools to extract data from images, and supplies REST API and MCP endpoints for integration with LIMS, ELN, and custom software. The service emphasizes data privacy, with free searches contributing to the public library and paid analyses remaining private.
image: https://ftir.fun/static/ftirfun/images/ftirfun-logo-preview.57056ba78d99.png
layout: provider
modified: '2026-11-08'
name: FTIR.fun
nav: Providers
network: true
overview: 'FTIR.fun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Spectroscopy, FTIR, Artificial Intelligence, and Data.


  FTIR.fun''s developer surface includes documentation, API reference, getting-started guide, pricing, support, and 8 more developer resources.'
plans:
- name: FTIR.fun Plans Pricing
  plan_count: 3
  slug: ftir-fun-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FTIR.fun Domain Security
  slug: ftir-fun-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ftir-fun
tags:
- Spectroscopy
- FTIR
- Artificial Intelligence
- Data
website: https://ftir.fun/
---
