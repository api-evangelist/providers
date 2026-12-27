---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Singularity Agentic Access
  operation_count: 9
  slug: singularity-energy-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.singularity.energy
  baseurl_source: declared
  description: The Emissions API from Singularity — 3 operation(s) for emissions.
  name: Singularity Emissions API
  slug: singularity-energy-emissions-api
- baseURL: https://api.singularity.energy
  baseurl_source: declared
  description: The Events API from Singularity — 4 operation(s) for events.
  name: Singularity Events API
  slug: singularity-energy-events-api
- baseURL: https://api.singularity.energy
  baseurl_source: declared
  description: The Interchange API from Singularity — 2 operation(s) for interchange.
  name: Singularity Interchange API
  slug: singularity-energy-interchange-api
artifact_total: 14
collections:
- collection_type: open
  name: Singularity Grid Carbon Emissions API
  slug: open-singularity-energy-emissions-api
- collection_type: open
  name: Singularity Grid Carbon Emissions Events API
  slug: open-singularity-energy-events-api
- collection_type: open
  name: Singularity Grid Carbon Emissions Interchange API
  slug: open-singularity-energy-interchange-api
- collection_type: open
  name: Singularity Grid Carbon API
  slug: open-singularity-energy
common:
- group: other
  href: https://artifacts.apis.io/singularity-energy/capabilities/singularity-energy-capability-edges.yml
  title: Singularity Business Capability Map
  type: CapabilityMap
  url: capabilities/singularity-energy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/singularity-energy/agentic-access/singularity-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/singularity-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/singularity-energy/security/singularity-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singularity-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/singularity-energy/authentication/singularity-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/singularity-energy-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/singularity-energy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/singularity-energy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/singularity-energy
- group: company
  title: ''
  type: Website
  url: https://www.singularity.energy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.singularity.energy
- group: commercial
  href: https://artifacts.apis.io/singularity-energy/plans/singularity-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/singularity-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/singularity-energy/rate-limits/singularity-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/singularity-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/singularity-energy/finops/singularity-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/singularity-energy-finops.yml
created: '2026-06-21'
description: Singularity Energy is a Boston-based grid decarbonization data company. Its Grid Carbon API delivers hourly, location-specific electricity emissions intelligence - generated, consumed, and marginal carbon intensity, fuel mix, generation events, interchange, and 48-hour emissions forecasts across ISOs and balancing authorities in the U.S. and Canada.
finops:
- has_sources: true
  method: generated
  name: Singularity Finops
  primary_unit: ''
  service_category: Analytics
  slug: singularity-energy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/singularity-energy.png
layout: provider
modified: '2026-06-21'
name: Singularity
nav: Providers
network: true
overview: 'Singularity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Emissions API, Events API, and Interchange API. Tagged areas include Energy, Carbon Emissions, Grid, Sustainability, and Carbon Intensity.


  The Singularity catalog on APIs.io includes 1 Spectral governance ruleset.


  Singularity''s developer surface includes authentication, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Singularity Plans Pricing
  plan_count: 3
  slug: singularity-energy-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Singularity Rate Limits
  slug: singularity-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Singularity API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: singularity-energy-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/singularity-energy/singularity-energy-2026-09-02T155609.png
security:
- kind: authentication
  name: Singularity Authentication
  slug: singularity-energy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Singularity Domain Security
  slug: singularity-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: singularity-energy
tags:
- Energy
- Carbon Emissions
- Grid
- Sustainability
- Carbon Intensity
website: https://www.singularity.energy
---
