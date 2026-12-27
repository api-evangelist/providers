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
api_count: 1
apis:
- description: US Central Command (CENTCOM) does not offer a public developer API. Public information resources include press releases, news articles, official statements, and media content accessible through the of
  name: US Central Command
  slug: us-central-command
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/us-central-command/plans/us-central-command-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-central-command-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-central-command/rate-limits/us-central-command-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-central-command-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-central-command/finops/us-central-command-finops.yml
  title: ''
  type: FinOps
  url: finops/us-central-command-finops.yml
- group: auth
  href: https://artifacts.apis.io/us-central-command/security/us-central-command-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-central-command-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-central-command-uscentcom
created: '2024-12-03'
description: US Central Command (CENTCOM) is a unified combatant command of the United States Department of Defense responsible for overseeing American military operations across a region encompassing the Middle East, Central Asia, and parts of East Africa. Its primary mission is to ensure the security and stability of this strategic area by deterring and defeating threats from terrorist organizations, rogue states, and other adversaries. CENTCOM coordinates joint military operations and exercises, supports partner nation capacity building, and maintains operational readiness across its area of responsibility spanning 21 countries. Headquartered at MacDill Air Force Base in Tampa, Florida, CENTCOM does not currently offer a public developer API. Public information is accessible through its official media and press releases portal.
finops:
- has_sources: false
  method: generated
  name: US Central Command Finops
  primary_unit: request
  service_category: API
  slug: us-central-command-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-central-command.png
jsonld:
- class_count: 1
  name: Us Central Command Context
  property_count: 17
  slug: us-central-command-context
layout: provider
modified: '2026-05-03'
name: US Central Command
nav: Providers
network: true
overview: 'US Central Command is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Military, Department of Defense, and National Security.


  The US Central Command catalog on APIs.io includes 1 JSON-LD context.'
plans:
- name: US Central Command Plans Pricing
  plan_count: 3
  slug: us-central-command-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: US Central Command Rate Limits
  slug: us-central-command-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-central-command/us-central-command-2026-06-20T200558.png
security:
- kind: domain-security
  name: US Central Command Domain Security
  slug: us-central-command-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: us-central-command
tags:
- Federal Government
- Military
- Department of Defense
- National Security
---
