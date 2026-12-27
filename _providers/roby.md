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
  href: https://artifacts.apis.io/roby/security/roby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tellroby.com/
- group: start
  title: ''
  type: Login
  url: https://bms.tellroby.com/dealer/login
- group: operate
  title: ''
  type: Support
  url: https://tellroby.com/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tellroby.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tellroby.com/privacy-policy.html
- group: commercial
  href: https://artifacts.apis.io/roby/terms/roby-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roby-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roby/privacy/roby-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roby-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roby/eligibility/roby-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roby-eligibility.yml
created: '2026-07-17'
description: Roby (Imageous, Inc.) is a Seattle-based building-management software company whose HVAC automation product connects room and space calendars with a building's BMS (building management system) to automatically switch HVAC to an unoccupied/energy-saving mode when spaces are not in use, delivering measured energy savings and extended equipment lifetime for K-12, higher-education, and office facilities without added staff effort. Roby is deployed through building system integrators (ATS, Climatec, Syserco, ABM Systems, Oprizon, NSF-E) and also offers Receptionist and Helpdesk workplace applications. The product uses Auth0-managed authentication with token-based, SSL-only API access, but does not currently publish a public developer API, OpenAPI specification, SDKs, or developer portal. Surfaced as a Techstars portfolio company and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roby.png
layout: provider
modified: '2026-07-21'
name: Roby
nav: Providers
network: true
overview: 'Roby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HVAC, Building Management, Energy Efficiency, and Automation.


  Roby''s developer surface includes support and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roby/roby-2026-09-02T154021.png
security:
- kind: domain-security
  name: Roby Domain Security
  slug: roby-domain-security
  summary_line: TLSv1.3
slug: roby
tags:
- Company
- HVAC
- Building Management
- Energy Efficiency
- Automation
- Facilities
- Sustainability
- Workplace
website: https://tellroby.com/
---
