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
  href: https://artifacts.apis.io/remedial-health/security/remedial-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remedial-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remedial.health
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@remedialhealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remedial.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remedial.health/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/remedial-health/terms/remedial-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remedial-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remedial-health/privacy/remedial-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remedial-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/remedial-health/eligibility/remedial-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/remedial-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/remedial-health/ai-preferences/remedial-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/remedial-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/remedial-health/data-license/remedial-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remedial-health-data-license.yml
created: '2026-07-17'
description: 'Remedial Health is a Nigeria-based healthtech company digitizing pharmaceutical procurement and pharmacy operations across Africa. Its platform connects retail pharmacies, hospitals, clinics, health insurers/HMOs, and pharmaceutical manufacturers through a set of products: Remedial Store (a digital marketplace for pharmacies to procure inventory), Remedial RX (daily pharmacy operations and inventory tooling), Remedial Buy Now-Pay Later (inventory financing), the Remedial Benefits Manager (clinical pharmacy services and medication delivery for insurers), Remedial Market Access (distribution reach for manufacturers), and Remedial Intelligence (supply-chain data insights). The company is backed by QED Investors and reaches its customers primarily through Android and iOS mobile apps. As of this enrichment pass Remedial Health publishes no public API, developer portal, or documentation host; this profile captures its identity, legal, and domain-security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remedial-health.png
layout: provider
modified: '2026-07-21'
name: Remedial Health
nav: Providers
network: true
overview: 'Remedial Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Pharmacy, Pharmaceutical Procurement, and Supply Chain.


  Remedial Health''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remedial-health/remedial-health-2026-09-02T153333.png
security:
- kind: domain-security
  name: Remedial Health Domain Security
  slug: remedial-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: remedial-health
tags:
- Company
- Health Tech
- Pharmacy
- Pharmaceutical Procurement
- Supply Chain
- Healthcare
- Fintech
- Africa
- Nigeria
website: https://www.remedial.health
---
