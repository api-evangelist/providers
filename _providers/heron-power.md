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
  href: https://artifacts.apis.io/heron-power/security/heron-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heron-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heronpower.com
- group: company
  title: ''
  type: Blog
  url: https://heronpower.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heronpower.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heronpower.com/legal/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/heron-power/terms/heron-power-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heron-power-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heron-power/privacy/heron-power-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heron-power-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heron-power/eligibility/heron-power-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heron-power-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heron-power/ai-preferences/heron-power-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heron-power-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heron-power/data-license/heron-power-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heron-power-data-license.yml
created: '2026-07-17'
description: 'Heron Power is an industrial power-electronics company modernizing the electrical grid with solid-state transformers and integrated power conversion systems. Founded by former Tesla executive Drew Baglino, the company builds Heron Link products that combine a solid-state transformer with a power supply or inverter for two markets: data centers (AI and hyperscale power delivery, including 800 VDC datacenter architectures) and solar-and-storage renewable energy systems. Heron Power targets the grid infrastructure bottlenecks of the clean-energy transition, replacing century-old passive transformer technology with dense, controllable, software-defined power hardware. The company is backed by Andreessen Horowitz (a16z) and Breakthrough Energy. Heron Power is a hardware and infrastructure company and does not currently publish a public API, developer portal, or SDKs; this profile is maintained in the API Evangelist network for company intelligence.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heron-power.png
layout: provider
modified: '2026-07-19'
name: Heron Power
nav: Providers
network: true
overview: 'Heron Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power Electronics, Grid Infrastructure, and Solid-State Transformers.


  Heron Power''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heron-power/heron-power-2026-07-25T221034.png
security:
- kind: domain-security
  name: Heron Power Domain Security
  slug: heron-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heron-power
tags:
- Company
- Energy
- Power Electronics
- Grid Infrastructure
- Solid-State Transformers
- Data Center
- Renewable Energy
- Hardware
website: https://heronpower.com
---
