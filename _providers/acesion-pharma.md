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
  href: https://artifacts.apis.io/acesion-pharma/security/acesion-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acesion-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acesionpharma.com/
- group: company
  title: ''
  type: Blog
  url: https://acesionpharma.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acesionpharma.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acesion-pharma/
coverage:
  checked: '2026-08-04'
  detail: clinical-stage pharmaceutical company; no public developer API surface
  migrated: true
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: Acesion Pharma is a clinical-stage pharmaceutical company based in Frederiksberg, Denmark, developing novel therapies for atrial fibrillation (AF), the most common cardiac arrhythmia. The company pioneers small-molecule SK ion channel inhibition as a differentiated mechanism to treat AF safely and effectively. Its lead program AP31969 entered Phase 2 clinical trials in January 2026, building on earlier work on the cardioversion candidate AP30663. Acesion Pharma is backed by venture investors including Canaan Partners. As a pharmaceutical R&D company it does not currently publish a public developer API, SDK, or API documentation; this profile captures its corporate identity and public web properties in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acesion-pharma.png
layout: provider
modified: '2026-07-17'
name: Acesion Pharma
nav: Providers
network: true
overview: 'Acesion Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Healthcare, and Life Sciences.


  Acesion Pharma''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/acesion-pharma/acesion-pharma-2026-07-25T181453.png
security:
- kind: domain-security
  name: Acesion Pharma Domain Security
  slug: acesion-pharma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acesion-pharma
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Healthcare
- Life Sciences
- Cardiology
- Atrial Fibrillation
- Drug Development
website: https://acesionpharma.com/
---
