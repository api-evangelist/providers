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
- group: auth
  href: https://artifacts.apis.io/ingu/security/ingu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ingu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ingu.com
- group: company
  title: ''
  type: Blog
  url: https://ingu.com/news/
- group: operate
  title: ''
  type: Support
  url: https://ingu.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ingu.com/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ingu.com/privacy/
- group: other
  href: https://artifacts.apis.io/ingu/privacy/ingu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ingu-privacy-policy.yml
created: '2026-07-17'
description: INGU is a pipeline integrity technology company delivering inline inspection for oil & gas and water/wastewater pipelines through its Pipers multi-sensor free-floating inspection system paired with AI analytics and GIS-based pipeline viewer software. The platform performs leak detection, deposit and wall-condition assessment, and detection of gas pockets, magnetic features, bends, and hot taps across pipelines of any diameter or material. INGU has inspected over 900 pipelines for operators including Chevron, Shell, TotalEnergies, SUEZ, and Vale. Added to the API Evangelist network as a portfolio company of 500 Global; the company publishes no public API or developer surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ingu.png
layout: provider
modified: '2026-07-19'
name: INGU
nav: Providers
network: true
overview: 'INGU is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pipeline Integrity, Inline Inspection, Oil and Gas, and Water and Wastewater.


  INGU''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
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
screenshot: https://apis.io/screenshots/ingu/ingu-2026-07-25T222433.png
security:
- kind: domain-security
  name: INGU Domain Security
  slug: ingu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ingu
tags:
- Company
- Pipeline Integrity
- Inline Inspection
- Oil and Gas
- Water and Wastewater
- Leak Detection
- Industrial IoT
- GIS
website: https://ingu.com
---
