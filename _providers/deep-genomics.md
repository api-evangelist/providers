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
  href: https://artifacts.apis.io/deep-genomics/security/deep-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deep-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.deepgenomics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.deepgenomics.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deepgenomics.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/deep-genomics/privacy/deep-genomics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deep-genomics-privacy-policy.yml
created: '2026-07-17'
description: Deep Genomics is an AI-driven genetic medicines platform company based in Toronto, Canada. It uses biological foundation models (its BioFM Platform) and lab-integrated AI workflows to discover and develop RNA-based genetic medicines, combining AI model development, high-throughput screening technologies, and information systems to accelerate drug discovery and advance new treatments. Founded by deep learning researcher Brendan Frey, the company is backed by investors including Bloomberg Beta and SoftBank Vision Fund. It surfaces no public developer API, portal, or documentation at this time; this profile tracks the company in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deep-genomics.png
layout: provider
modified: '2026-07-18'
name: Deep Genomics
nav: Providers
network: true
overview: 'Deep Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Genomics, Biotechnology, and Drug Discovery.


  Deep Genomics'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deep-genomics/deep-genomics-2026-07-25T211539.png
security:
- kind: domain-security
  name: Deep Genomics Domain Security
  slug: deep-genomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deep-genomics
tags:
- Company
- Artificial Intelligence
- Genomics
- Biotechnology
- Drug Discovery
- Genetic Medicine
- Healthcare
- Machine Learning
website: http://www.deepgenomics.com/
---
