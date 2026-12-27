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
  href: https://artifacts.apis.io/durchblicker/well-known/durchblicker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/durchblicker-well-known.yml
- group: other
  href: https://artifacts.apis.io/durchblicker/hosts/durchblicker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/durchblicker-hosts.yml
- group: other
  href: https://artifacts.apis.io/durchblicker/vendors/durchblicker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/durchblicker-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://durchblicker.at/anbieter/telefonundinternet/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/durchblicker
- group: auth
  href: https://artifacts.apis.io/durchblicker/security/durchblicker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/durchblicker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://durchblicker.at
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://durchblicker.at/impressum
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://partner.durchblicker.at/api/mcp
  - status: 200
    url: https://durchblicker.at
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Durchblicker is an Austrian online platform that helps consumers compare and select insurance, electricity, gas, credit, internet and mobile phone tariffs. The site offers a wide range of comparison tools for auto, motorcycle, household, home, travel, legal protection, life, accident, liability, pet, e‑bike, bicycle, and health insurance, as well as energy providers and various loan products. Users can get personalized offers, read guides, and submit claims directly through the portal, simplifying the process of finding the best deals across multiple financial and utility services.
image: https://durchblicker.at/res/img/og/savings-slogan/extended.png
layout: provider
modified: '2026-11-06'
name: Durchblicker
nav: Providers
network: true
overview: 'Durchblicker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Finance, Comparison, and Austria.


  Durchblicker''s developer surface includes support and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 16.6
      score: 12.3
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.44
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Durchblicker Domain Security
  slug: durchblicker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: durchblicker
tags:
- Company
- Insurance
- Finance
- Comparison
- Austria
website: https://durchblicker.at
---
