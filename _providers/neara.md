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
  href: https://artifacts.apis.io/neara/security/neara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neara.com
- group: operate
  title: Knowledge Base
  type: Support
  url: https://knowledge.neara.com/en/
- group: start
  title: ''
  type: Login
  url: https://app.neara.com/
- group: start
  title: Get a Demo
  type: SignUp
  url: https://neara.com/get-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neara.com/company/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neara.com/company/terms-of-service/
- group: company
  title: ''
  type: Careers
  url: https://neara.com/company/careers
- group: agent
  href: https://artifacts.apis.io/neara/llms/neara-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neara-llms.txt
- group: build
  title: Neara-Software
  type: GitHubOrganization
  url: https://github.com/Neara-Software
- group: company
  title: Thought Leadership
  type: Blog
  url: https://neara.com/resources/thought-leadership
- group: commercial
  href: https://artifacts.apis.io/neara/terms/neara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neara/privacy/neara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neara-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/neara/data-license/neara-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neara-data-license.yml
created: '2026-07-17'
description: Neara is a physics-enabled digital twin platform for electric utilities and network operators. It builds a single, physics-accurate 3D model of a utility's entire network from LiDAR, GIS, and imagery, then runs engineering-grade simulations across vegetation management, wildfire and flood mitigation, severe-weather response, clearance and conductor-clash analysis, pole utilization and FEA, asset inspection and lifecycle management, and transmission and distribution network design. Utilities use Neara to plan, harden, and operate their grids at scale — forecasting and backcasting resilience, prioritizing risk, and optimizing capital spend across millions of assets. Founded in Australia, Neara operates regionally across ANZ, the USA, and Europe.
image: https://neara.com/apple-touch-icon.png
layout: provider
modified: '2026-07-20'
name: Neara
nav: Providers
network: true
overview: 'Neara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Utilities, Energy, Digital Twin, and Electric Grid.


  Neara''s developer surface includes support, signup flow, engineering blog, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neara/neara-2026-08-07T184759.png
security:
- kind: domain-security
  name: Neara Domain Security
  slug: neara-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neara
tags:
- Company
- Utilities
- Energy
- Digital Twin
- Electric Grid
- LiDAR
- GIS
- Simulation
- Wildfire Mitigation
- Vegetation Management
- Asset Management
- Infrastructure
website: https://neara.com
---
