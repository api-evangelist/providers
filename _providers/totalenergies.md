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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/totalenergies/security/totalenergies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/totalenergies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/totalenergies/security/totalenergies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/totalenergies-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TotalEnergies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/totalenergies
- group: company
  title: ''
  type: Website
  url: https://totalenergies.com/
- group: company
  title: ''
  type: News
  url: https://totalenergies.com/news
- group: company
  title: ''
  type: Investors
  url: https://totalenergies.com/investors
- group: company
  title: ''
  type: Careers
  url: https://careers.totalenergies.com/
- group: other
  title: ''
  type: Sustainability
  url: https://totalenergies.com/sustainability
- group: other
  title: ''
  type: Electricity
  url: https://totalenergies.com/expertise/power-renewables
- group: other
  title: ''
  type: Charging
  url: https://services.totalenergies.fr/particuliers/electricite-renouvelable/borne-recharge
created: '2026-05-05'
description: A French multinational integrated energy company operating across oil, natural gas, and low-carbon electricity. One of the largest energy companies in the world with significant investments in solar, wind, and battery storage.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/totalenergies.png
layout: provider
modified: '2026-05-16'
name: TotalEnergies
nav: Providers
network: true
overview: 'TotalEnergies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, Renewables, Electricity, and Charging.


  TotalEnergies'' developer surface includes product news and 10 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 6.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.57
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/totalenergies/totalenergies-2026-06-20T195501.png
security:
- kind: domain-security
  name: TotalEnergies Domain Security
  slug: totalenergies-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TotalEnergies Vulnerability Disclosure
  slug: totalenergies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: totalenergies
tags:
- Energy
- Oil and Gas
- Renewables
- Electricity
- Charging
website: https://totalenergies.com/
---
