---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: General Dynamics Agentic Access
  operation_count: 3
  slug: general-dynamics-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.gdmissionsystems.com
  baseurl_source: declared
  description: Technology products operations
  name: General Dynamics Products API
  slug: general-dynamics-products-api
- baseURL: https://api.gdmissionsystems.com
  baseurl_source: declared
  description: Mission systems operations
  name: General Dynamics Systems API
  slug: general-dynamics-systems-api
artifact_total: 11
collections:
- collection_type: open
  name: General Dynamics Mission Systems API
  slug: open-general-dynamics-mission-systems-api
- collection_type: open
  name: General Dynamics Mission Systems Products API
  slug: open-general-dynamics-products-api
- collection_type: open
  name: General Dynamics Mission Products Systems API
  slug: open-general-dynamics-systems-api
common:
- group: commercial
  href: https://artifacts.apis.io/general-dynamics/plans/general-dynamics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/general-dynamics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/general-dynamics/rate-limits/general-dynamics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/general-dynamics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/general-dynamics/finops/general-dynamics-finops.yml
  title: ''
  type: FinOps
  url: finops/general-dynamics-finops.yml
- group: agent
  href: https://artifacts.apis.io/general-dynamics/agentic-access/general-dynamics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/general-dynamics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/general-dynamics/security/general-dynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-dynamics-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/general-dynamics
- group: company
  title: ''
  type: Website
  url: https://www.gd.com
- group: other
  title: ''
  type: Mission Systems
  url: https://gdmissionsystems.com
description: 'General Dynamics Corporation is a global aerospace and defense company headquartered in Reston, Virginia. The company operates across five business segments: Aerospace, Marine Systems, Combat Systems, Technologies, and Mission Systems, providing business aviation, ship construction, land combat vehicles, weapons systems, and technology products and services.'
finops:
- has_sources: true
  method: generated
  name: General Dynamics Finops
  primary_unit: ''
  service_category: Defense & Aerospace
  slug: general-dynamics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/general-dynamics.png
layout: provider
modified: '2026-05-19'
name: General Dynamics
nav: Providers
network: true
overview: 'General Dynamics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Products API and Systems API. Tagged areas include Aerospace, Defense, Mission Systems, Government, and Fortune 100.


  The General Dynamics catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: General Dynamics Plans Pricing
  plan_count: 1
  slug: general-dynamics-plans-pricing
press:
- date: ''
  title: GENERAL | definition in the Cambridge English Dictionary
  url: https://dictionary.cambridge.org/us/dictionary/english/general
- date: ''
  title: The General® Car Insurance | Get a Quote to Insure Your Car
  url: https://www.thegeneral.com/
- date: ''
  title: GENERAL Definition & Meaning
  url: https://www.merriam-webster.com/dictionary/general
- date: ''
  title: General (United States)
  url: https://en.wikipedia.org/wiki/General_(United_States)
- date: ''
  title: 'General Motors: Iconic Vehicles for Every Drive'
  url: https://www.gm.com/
random_paper: 35
rate_limits:
- limit_count: 1
  name: General Dynamics Rate Limits
  slug: general-dynamics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: General Dynamics API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: general-dynamics-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 23.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.75
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/general-dynamics/general-dynamics-2026-06-20T181724.png
security:
- kind: domain-security
  name: General Dynamics Domain Security
  slug: general-dynamics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: general-dynamics
tags:
- Aerospace
- Defense
- Mission Systems
- Government
- Fortune 100
website: https://www.gd.com
---
