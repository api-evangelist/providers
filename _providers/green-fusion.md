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
  href: https://artifacts.apis.io/green-fusion/security/green-fusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-fusion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://green-fusion.de
- group: start
  title: ''
  type: Login
  url: https://control.green-fusion.de/
- group: company
  title: ''
  type: Blog
  url: https://green-fusion.de/aktuelles/news-blog
- group: operate
  title: ''
  type: Support
  url: https://green-fusion.de/uber-uns/kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://green-fusion.de/datenschutz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/green-fusion-gmbh/
- group: other
  href: https://artifacts.apis.io/green-fusion/privacy/green-fusion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/green-fusion-privacy-policy.yml
created: '2026-07-17'
description: 'Green Fusion GmbH is a Berlin-based climate-energy software company that provides an intelligent 360-degree energy management platform for the residential real estate sector (Wohnungswirtschaft). Its software digitizes and optimizes building heating systems: "Der Energiespar-Pilot" delivers digital boiler-room management and optimized operation of conventional heat sources (gas, oil, district heating, CHP/BHKW), while its AI platform for sector coupling (Sektorkopplung) integrates heat pumps, PV systems, storage, and grid connectivity for intelligent monitoring and control. The platform is TUV-certified under GEG section 71a. Green Fusion is backed by HV Capital and surfaced in the API Evangelist network as a climate-energy provider; it operates a customer control platform (control.green-fusion.de) but publishes no public developer API at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/green-fusion.png
layout: provider
modified: '2026-07-19'
name: Green Fusion
nav: Providers
network: true
overview: 'Green Fusion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Energy, Energy Management, Heating, and Building Automation.


  Green Fusion''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.67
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/green-fusion/green-fusion-2026-07-25T220305.png
security:
- kind: domain-security
  name: Green Fusion Domain Security
  slug: green-fusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: green-fusion
tags:
- Company
- Climate Energy
- Energy Management
- Heating
- Building Automation
- Sustainability
- Germany
- IoT
website: https://green-fusion.de
---
