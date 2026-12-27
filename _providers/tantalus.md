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
- group: company
  title: ''
  type: Website
  url: https://www.tantalus.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tantalus.com/technical-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tantalus.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.tantalus.com/about/newsroom/
- group: auth
  href: https://artifacts.apis.io/tantalus/security/tantalus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tantalus-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tantalus/privacy/tantalus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tantalus-privacy-policy.yml
created: '2026-07-17'
description: 'Tantalus Systems (TSX: GRID; OTCQX: TGMPF) is a technology company that has served public power utilities and electric cooperatives for over 35 years, modernizing electrical distribution grids through data-centric solutions. Its Tantalus Grid Modernization Platform (TGMP) unifies intelligence across the distribution grid, connecting metering, load and DER management, grid automation, and data management across both legacy and modern infrastructure. Product lines include TRUConnect advanced metering infrastructure (AMI), TRUFlex load and DER management, TRUGrid automation analytics, TRUSync grid data management, and the TRUSense behind-the-meter gateway. Tantalus does not currently publish a public developer API, OpenAPI specification, or developer portal; integration with back-end utility software is delivered through standard data formats and handled via its technical support and integration teams.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tantalus.png
layout: provider
modified: '2026-07-21'
name: Tantalus
nav: Providers
network: true
overview: 'Tantalus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Grid, Utilities, Advanced Metering Infrastructure, and Grid Modernization.


  Tantalus'' developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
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
screenshot: https://apis.io/screenshots/tantalus/tantalus-2026-09-02T162524.png
security:
- kind: domain-security
  name: Tantalus Domain Security
  slug: tantalus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tantalus
tags:
- Company
- Smart Grid
- Utilities
- Advanced Metering Infrastructure
- Grid Modernization
- Energy
- Distributed Energy Resources
- Electric Utilities
website: https://www.tantalus.com/
---
