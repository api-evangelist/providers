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
  href: https://artifacts.apis.io/umoja/security/umoja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umoja-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.umoja-biopharma.com/
- group: company
  title: ''
  type: About
  url: https://www.umoja-biopharma.com/our-company/
- group: company
  title: ''
  type: Blog
  url: https://www.umoja-biopharma.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.umoja-biopharma.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.umoja-biopharma.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.umoja-biopharma.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.umoja-biopharma.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/umoja-biopharma/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/UmojaBiopharma
- group: other
  href: https://artifacts.apis.io/umoja/privacy/umoja-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/umoja-privacy-policy.yml
created: '2026-07-17'
description: Umoja Biopharma is a Seattle-based clinical-stage immuno-oncology company developing in vivo CAR T cell therapies for cancer. Its VivoVec lentiviral platform generates CAR T cells directly in a patient's body, removing the ex vivo manufacturing step of traditional cell therapy, and the company operates its own manufacturing facility in Louisville, Colorado. Its pipeline includes UB-VV111 (CD19), UB-VV400 (the industry's first known CD22-directed in vivo CAR T candidate, FDA IND clearance July 2026), and UB-VV500. Umoja is backed by investors including DCVC (DCVC Bio) and SoftBank Vision Fund 2. The company publishes no public developer API, OpenAPI, or developer portal; this profile captures the company identity and the security posture of its public web surface.
image: https://www.umoja-biopharma.com/wp-content/uploads/2022/08/UMOJA_Facebook.png
layout: provider
modified: '2026-07-21'
name: Umoja Biopharma
nav: Providers
network: true
overview: 'Umoja Biopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immunotherapy, CAR-T, and Cell Therapy.


  Umoja Biopharma''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.6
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
screenshot: https://apis.io/screenshots/umoja/umoja-2026-09-02T164814.png
security:
- kind: domain-security
  name: Umoja Biopharma Domain Security
  slug: umoja-domain-security
  summary_line: TLSv1.3 · DMARC
slug: umoja
tags:
- Company
- Biotechnology
- Immunotherapy
- CAR-T
- Cell Therapy
- Oncology
- Gene Therapy
- Healthcare
website: https://www.umoja-biopharma.com/
---
