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
  url: https://carnotfleet.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carnotfleet.com/termsofuse.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carnotfleet.com/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carnotfleet
- group: auth
  href: https://artifacts.apis.io/carnot-fleet/security/carnot-fleet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carnot-fleet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/carnot-fleet/terms/carnot-fleet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carnot-fleet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carnot-fleet/privacy/carnot-fleet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carnot-fleet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carnot-fleet/eligibility/carnot-fleet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carnot-fleet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/carnot-fleet/data-license/carnot-fleet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carnot-fleet-data-license.yml
created: '2026-07-17'
description: Carnot Fleet (Carnotfleet) is a Seoul-based cold-chain technology company that converts non-refrigerated vehicles into temperature-controlled units in under 30 minutes using modular insulation panels and proprietary solid-state thermoelectric heat pumps, spanning frozen, chilled, and ambient ranges with humidity control. Its Adaptive Thermal Control System (ATCS) is an AI-based autonomous control platform delivering cloud-connected temperature monitoring at 10-second intervals. Carnot Fleet surfaces its capabilities through the CF Mobile Application, the CF Portal, and CF APIs that let customers integrate the ATCS into existing logistics solutions to detect, analyze, prevent, and discover cold-chain data points and reduce post-harvest to pre-retail loss across the supply chain.
image: https://carnotfleet.com/CarnotFleet_opengraph.jpg
layout: provider
modified: '2026-07-18'
name: Carnot Fleet
nav: Providers
network: true
overview: Carnot Fleet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cold Chain, Logistics, Supply Chain, and Refrigeration.
random_paper: 20
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carnot-fleet/carnot-fleet-2026-07-25T204630.png
security:
- kind: domain-security
  name: Carnot Fleet Domain Security
  slug: carnot-fleet-domain-security
  summary_line: TLSv1.3
slug: carnot-fleet
tags:
- Company
- Cold Chain
- Logistics
- Supply Chain
- Refrigeration
- Temperature Monitoring
- IoT
- Fleet Management
- Hardware
website: https://carnotfleet.com
---
