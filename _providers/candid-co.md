---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.candidco.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.candidpro.com/ — a different registrable domain (candidco.com -> candidpro.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/candid-co/security/candid-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candid-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.candidco.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.candidco.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.candidco.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.candidco.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.candidco.com/contact
- group: commercial
  href: https://artifacts.apis.io/candid-co/terms/candid-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/candid-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/candid-co/privacy/candid-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/candid-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/candid-co/eligibility/candid-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/candid-co-eligibility.yml
created: '2026-07-17'
description: 'Candid Co. (candidco.com), operating today as CandidPro, is a New York-based dental-technology company that delivers custom clear aligners for teeth straightening. Founded in 2017 as a direct-to-consumer brand backed by Bessemer Venture Partners, Greycroft, and e.ventures, Candid pioneered at-home impression kits and remote monitoring, and has since pivoted to a dentist-directed model: aligners are prescribed and overseen by a licensed dentist with orthodontist support and convenient virtual visits (CandidMonitoring). Candid handles the clinical treatment plan, 3D-printed aligner manufacturing, and patient communication for crowding and common bite misalignments. This is a consumer/health brand with no public developer API; this profile captures its identity, domain security posture, and commercial link properties.'
image: https://cdn.prod.website-files.com/601a0e7f102ff5b24874c42b/690b7c3992c2b1e4202f8198_Patient-Home_Meta-Data-Image_1200x630.png
layout: provider
modified: '2026-07-18'
name: Candid Co.
nav: Providers
network: true
overview: 'Candid Co. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Clear Aligners, Orthodontics, and Dental.


  Candid Co.''s developer surface includes pricing, support, and 7 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/candid-co/candid-co-2026-07-25T204335.png
security:
- kind: domain-security
  name: Candid Co. Domain Security
  slug: candid-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: candid-co
tags:
- Company
- Consumer
- Clear Aligners
- Orthodontics
- Dental
- Teledentistry
- Consumer Health
- Direct to Consumer
website: https://www.candidco.com/
---
