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
- group: auth
  href: https://artifacts.apis.io/enpal/security/enpal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enpal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enpal.de
- group: company
  title: ''
  type: Blog
  url: https://www.enpal.de/magazin
- group: operate
  title: ''
  type: Support
  url: https://www.enpal.de/kontakt
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.enpal.de/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enpal.de/info/datenschutz
- group: start
  title: ''
  type: Login
  url: https://portal.enpal.de
- group: other
  href: https://artifacts.apis.io/enpal/privacy/enpal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enpal-privacy-policy.yml
created: '2026-07-17'
description: Enpal is a Berlin-based residential clean-energy company and one of Germany's market leaders in home solar. It sells and finances complete home energy systems — rooftop solar PV, battery storage, air-to-water heat pumps, EV wallbox chargers, and a dynamic electricity tariff — orchestrated by its Enpal.One+ smart energy-management platform, with flexible purchase and zero-down financing options. Enpal serves over 130,000 German households and operates business (business.enpal.de) and installer partner (enpal.pro) channels alongside its consumer offering. Backed by HV Capital and the SoftBank Vision Fund. This API Evangelist profile was created from a VC-portfolio lead; Enpal publishes a consumer website and customer portal but no public developer API surface at the time of enrichment.
image: https://www.enpal.de/favicon.ico
layout: provider
modified: '2026-07-19'
name: Enpal
nav: Providers
network: true
overview: 'Enpal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Energy, Solar, Renewable Energy, and Battery Storage.


  Enpal''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enpal/enpal-2026-07-25T213414.png
security:
- kind: domain-security
  name: Enpal Domain Security
  slug: enpal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: enpal
tags:
- Company
- Climate Energy
- Solar
- Renewable Energy
- Battery Storage
- Heat Pumps
- EV Charging
- Energy Management
- Germany
website: https://www.enpal.de
---
