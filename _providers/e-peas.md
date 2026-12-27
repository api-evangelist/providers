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
- group: company
  title: ''
  type: Website
  url: https://e-peas.com/
- group: operate
  title: ''
  type: Support
  url: https://e-peas.com/support/
- group: company
  title: ''
  type: Blog
  url: https://e-peas.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://e-peas.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://e-peas.com/terms-conditions
- group: auth
  href: https://artifacts.apis.io/e-peas/security/e-peas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/e-peas-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/e-peas/terms/e-peas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/e-peas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/e-peas/privacy/e-peas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/e-peas-privacy-policy.yml
created: '2026-07-17'
description: e-peas is a Belgian fabless semiconductor company founded in 2014 in Louvain-la-Neuve that designs power management integrated circuits (PMICs) for energy harvesting, enabling battery-free and battery-assisted IoT devices to power themselves from ambient energy. Its flagship Ambient Energy Manager (AEM) family harvests from photovoltaic (light), thermal, vibration/piezoelectric, radio-frequency, and hybrid multi-source inputs, and the company also develops ultra-low-power microcontrollers for autonomous data acquisition. e-peas positions itself as a pioneer of the "Ambient IoT" concept serving smart buildings, industrial IoT, consumer electronics, and wearables, with an ecosystem of 30+ partners including Panasonic, TDK, Vishay, and Silicon Labs. This is a hardware/silicon company that does not currently publish a public developer API, SDK, or API documentation.
image: https://e-peas.com/wp-content/uploads/2024/02/logo-container.svg
layout: provider
modified: '2026-07-18'
name: E-Peas
nav: Providers
network: true
overview: 'E-Peas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy Harvesting, Semiconductors, PMIC, and IoT.


  E-Peas'' developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 13.2
      score: 10.9
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/e-peas/e-peas-2026-07-25T212626.png
security:
- kind: domain-security
  name: E-Peas Domain Security
  slug: e-peas-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: e-peas
tags:
- Company
- Energy Harvesting
- Semiconductors
- PMIC
- IoT
- Ambient IoT
- Power Management
- Microcontrollers
- Industrial IoT
- Sustainability
website: https://e-peas.com/
---
