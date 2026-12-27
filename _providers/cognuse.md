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
  href: https://artifacts.apis.io/cognuse/security/cognuse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognuse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://cognuse.com
- group: operate
  title: ''
  type: Support
  url: http://cognuse.com/contact-us/
- group: start
  title: ''
  type: Login
  url: http://cognuse.com/login/
created: '2026-07-17'
description: Cognuse is a digital health company offering a comprehensive rehabilitation platform for the continuum of care. Its CoNurse product is a guidelines adherence and management system that empowers clinicians, caregivers, and family members across the ICU, inpatient rehabilitation, and outpatient / chronic-disease-management settings. Capabilities include patient and family ICU dashboards, interactive diagnostic and procedural content, therapy and virtual exercises, actionable clinical-guideline creation and management, continuous patient education, automated discharge documentation, an interactive day planner, and progress visualization and analytics. Based in San Diego, California, and backed by 500 Global. This profile was surfaced from a VC portfolio and enriched by the API Evangelist pipeline; Cognuse publishes a company/marketing site but no public developer or API surface at this time.
image: http://cognuse.com/wp-content/uploads/2015/10/cognuse.png
layout: provider
modified: '2026-07-18'
name: Cognuse
nav: Providers
network: true
overview: 'Cognuse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Rehabilitation, and Patient Engagement.


  Cognuse''s developer surface includes support and 3 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.23
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cognuse/cognuse-2026-07-25T210012.png
security:
- kind: domain-security
  name: Cognuse Domain Security
  slug: cognuse-domain-security
  summary_line: no transport/DNS hardening detected
slug: cognuse
tags:
- Company
- Healthcare
- Digital Health
- Rehabilitation
- Patient Engagement
- Care Continuum
- Clinical Guidelines
- Chronic Disease Management
website: http://cognuse.com
---
