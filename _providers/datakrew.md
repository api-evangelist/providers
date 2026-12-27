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
  href: https://artifacts.apis.io/datakrew/security/datakrew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datakrew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datakrew.com
- group: company
  title: ''
  type: About
  url: https://api.datakrew.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://api.datakrew.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://api.datakrew.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.datakrew.com/teams-and-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.datakrew.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datakrew
- group: company
  title: ''
  type: Careers
  url: https://api.datakrew.com/careers/
- group: agent
  href: https://artifacts.apis.io/datakrew/llms/datakrew-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datakrew-llms.txt
created: '2026-07-17'
description: Datakrew is a Singapore-based deep-tech company, a spin-off from NTU Singapore supported by Enterprise Singapore, building EV battery intelligence, fleet management, and AI-driven telematics for logistics and delivery, public transport, vehicle OEMs, rental/leasing and shared mobility operators, and mining and construction fleets. Its integrated hardware, software, and AI stack spans the OxRed (MyFleet) fleet-management and intelligence platform, OxRed Lens camera-based visualization telematics, OxRed AutoCert automated certification and compliance, GuardianAI driver-safety and collision-warning analytics, the Ask OX natural-language fleet assistant, and the ITUS Max and ITUS AutoScan edge terminals for telemetry, CAN-bus integration, and vehicle diagnostics, all aimed at optimizing battery health, safety, and operational efficiency.
image: https://api.datakrew.com/wp-content/uploads/2026/05/datakrew-colored-logo.svg
layout: provider
modified: '2026-07-18'
name: Datakrew
nav: Providers
network: true
overview: 'Datakrew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Electric Vehicles, Battery Intelligence, and Fleet Management.


  Datakrew''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.0
  provenance: null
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
screenshot: https://apis.io/screenshots/datakrew/datakrew-2026-07-25T211338.png
security:
- kind: domain-security
  name: Datakrew Domain Security
  slug: datakrew-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datakrew
tags:
- Company
- Mobility
- Electric Vehicles
- Battery Intelligence
- Fleet Management
- Telematics
- IoT
- Artificial Intelligence
- Logistics
- Transportation
website: https://datakrew.com
---
