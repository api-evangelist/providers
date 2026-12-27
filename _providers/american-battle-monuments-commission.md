---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/american-battle-monuments-commission/plans/american-battle-monuments-commission-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/american-battle-monuments-commission-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/american-battle-monuments-commission/rate-limits/american-battle-monuments-commission-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/american-battle-monuments-commission-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/american-battle-monuments-commission/finops/american-battle-monuments-commission-finops.yml
  title: ''
  type: FinOps
  url: finops/american-battle-monuments-commission-finops.yml
- group: auth
  href: https://artifacts.apis.io/american-battle-monuments-commission/security/american-battle-monuments-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/american-battle-monuments-commission-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usabmc
- group: company
  title: ''
  type: Website
  url: https://www.abmc.gov/
- group: start
  title: ''
  type: Portal
  url: https://weremember.abmc.gov/
created: '2024-11-21'
description: The American Battle Monuments Commission (ABMC), established by Congress in 1923, commemorates the service, achievements, and sacrifice of U.S. Armed Forces. ABMC administers and maintains 26 American military cemeteries and 31 memorials, monuments, and markers on foreign soil. The commission maintains a searchable database of more than 200,000 fallen service members buried or commemorated abroad, accessible via the We Remember burial search portal. ABMC is working on a data roadmap to provide open datasets on data.gov per the Foundations for Evidence-based Policymaking Act (2019).
features:
- description: Searchable database of more than 200,000 fallen service members buried or commemorated at ABMC cemeteries and memorials abroad, searchable by name and cemetery.
  name: Burial Search Database
- description: Database of U.S. servicemembers who lost their lives during World War II, accessible via the ABMC WWII Registry portal.
  name: World War II Registry
- description: Registry of U.S. servicemembers who gave their lives during the Korean War, searchable through the We Remember portal.
  name: Korean War Honor Roll
- description: Information about 26 American military cemeteries and 31 memorials, monuments, and markers on foreign soil including virtual 360-degree tours.
  name: Cemetery and Memorial Information
- description: ABMC is developing a data roadmap to provide access to datasets hosted on data.gov per the Foundations for Evidence-based Policymaking Act (2019), with a designated Chief Data Officer.
  name: Open Data Roadmap
finops:
- has_sources: false
  method: generated
  name: American Battle Monuments Commission Finops
  primary_unit: request
  service_category: API
  slug: american-battle-monuments-commission-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/american-battle-monuments-commission.png
layout: provider
modified: '2026-07-25'
name: American Battle Monuments Commission
nav: Providers
network: true
overview: 'American Battle Monuments Commission is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Military, Veterans, World War II, and Memorial.


  American Battle Monuments Commission''s developer surface includes developer portal and 6 more developer resources.'
plans:
- name: American Battle Monuments Commission Plans Pricing
  plan_count: 3
  slug: american-battle-monuments-commission-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: American Battle Monuments Commission Rate Limits
  slug: american-battle-monuments-commission-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/american-battle-monuments-commission/american-battle-monuments-commission-2026-06-20T171913.png
security:
- kind: domain-security
  name: American Battle Monuments Commission Domain Security
  slug: american-battle-monuments-commission-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: american-battle-monuments-commission
tags:
- Federal Government
- Military
- Veterans
- World War II
- Memorial
- Open Data
use_cases:
- description: Families and descendants search for fallen service members buried at ABMC cemeteries to locate burial information and plan visits.
  name: Family Research
- description: Historians, researchers, and educators access burial and memorial records for World War II, Korean War, and other conflicts.
  name: Historical Research
- description: ABMC administrators and partner organizations use cemetery and memorial data for ceremony planning and site maintenance.
  name: Memorial Planning
website: https://www.abmc.gov/
---
