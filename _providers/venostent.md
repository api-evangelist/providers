---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://venostent.com
- group: company
  title: ''
  type: About
  url: https://venostent.com/company
- group: company
  title: News & Press
  type: Blog
  url: https://venostent.com/press
- group: operate
  title: Contact
  type: Support
  url: mailto:info@venostent.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/venostent
- group: auth
  href: https://artifacts.apis.io/venostent/security/venostent-domain-security.yml
  title: Domain Security (TLS/HSTS/DNS)
  type: DomainSecurity
  url: security/venostent-domain-security.yml
created: '2026-07-17'
description: VenoStent is a clinical-stage medical device company based in Houston, Texas, developing SelfWrap, a bioabsorbable perivascular wrap designed to reduce arteriovenous (AV) access-site failures in chronic kidney disease patients requiring hemodialysis. The company combines biomedical engineering, materials science, and medical 3D printing to improve the maturation and durability of dialysis access, where an estimated 50-60% of access sites fail within the first year. SelfWrap holds FDA Breakthrough Device Designation (2022) and is being evaluated in a 200-subject US clinical trial. VenoStent is backed by Norwest Venture Partners, IAG Capital, and Y Combinator, with additional support from the NSF and NIH. This is a medical device / healthcare company with no public API or developer surface; profiled in the API Evangelist network for portfolio and market context.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/venostent.png
layout: provider
modified: '2026-07-21'
name: Venostent
nav: Providers
network: true
overview: 'Venostent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Technology, Healthcare, and Dialysis.


  Venostent''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/venostent/venostent-2026-09-02T165642.png
security:
- kind: domain-security
  name: Venostent Domain Security
  slug: venostent-domain-security
  summary_line: TLSv1.3 · HSTS
slug: venostent
tags:
- Company
- Medical Devices
- Medical Technology
- Healthcare
- Dialysis
- Vascular Access
- Nephrology
- Bioabsorbable Implants
website: https://venostent.com
---
