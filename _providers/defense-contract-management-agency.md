---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
collections:
- collection_type: open
  name: API Collection
  slug: open-defense-contract-management-agency
common:
- group: commercial
  href: https://artifacts.apis.io/defense-contract-management-agency/plans/defense-contract-management-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-contract-management-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-contract-management-agency/rate-limits/defense-contract-management-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-contract-management-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-contract-management-agency/finops/defense-contract-management-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-contract-management-agency-finops.yml
- group: agent
  href: https://artifacts.apis.io/defense-contract-management-agency/llms/defense-contract-management-agency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defense-contract-management-agency-llms.txt
- group: auth
  href: https://artifacts.apis.io/defense-contract-management-agency/security/defense-contract-management-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-contract-management-agency-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dcma
- group: company
  title: ''
  type: Website
  url: https://www.dcma.mil
- group: company
  title: ''
  type: About
  url: https://www.dcma.mil/About-Us/
- group: company
  title: ''
  type: News
  url: https://www.dcma.mil/News/
- group: other
  title: ''
  type: Acquisition Policy and Innovation
  url: https://www.acq.osd.mil/asda/dpc/api/data-analytics.html
created: '2024-12-03'
description: The Defense Contract Management Agency (DCMA) is the Department of Defense component that works directly with defense suppliers to help ensure that DoD, federal, and allied government supplies and services are delivered on time, at projected cost, and meet performance requirements. DCMA performs contract administration, quality assurance, and earned value management oversight, but does not currently expose a public developer API.
finops:
- has_sources: false
  method: generated
  name: Defense Contract Management Agency Finops
  primary_unit: ''
  service_category: API
  slug: defense-contract-management-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-contract-management-agency.png
layout: provider
modified: '2026-09-07'
name: Defense Contract Management Agency
nav: Providers
network: true
overview: 'Defense Contract Management Agency is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Defense, Department of Defense, Contract Management, and Acquisition.


  Defense Contract Management Agency''s developer surface includes product news and 9 more developer resources.'
plans:
- name: Defense Contract Management Agency Plans Pricing
  plan_count: 0
  slug: defense-contract-management-agency-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Defense Contract Management Agency Rate Limits
  slug: defense-contract-management-agency-rate-limits
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.21
  coverage:
    artifact_dirs: 10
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-contract-management-agency/defense-contract-management-agency-2026-06-20T175824.png
security:
- kind: domain-security
  name: Defense Contract Management Agency Domain Security
  slug: defense-contract-management-agency-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: defense-contract-management-agency
tags:
- Federal Government
- Defense
- Department of Defense
- Contract Management
- Acquisition
- Earned Value Management
website: https://www.dcma.mil
---
