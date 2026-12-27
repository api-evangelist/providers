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
- group: company
  title: ''
  type: Website
  url: https://www.swisseducation.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swisseducation.com/en/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.swisseducation.com/en/news/
- group: auth
  href: https://artifacts.apis.io/swiss-education-group/security/swiss-education-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiss-education-group-domain-security.yml
- group: other
  href: https://artifacts.apis.io/swiss-education-group/privacy/swiss-education-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swiss-education-group-privacy-policy.yml
created: '2026-07-17'
description: Swiss Education Group (SEG) is a Montreux-based alliance of internationally celebrated hospitality, business, and culinary arts schools in Switzerland, comprising Cesar Ritz Colleges, Culinary Arts Academy Switzerland, Swiss Hotel Management School, and HIM Business School. Across five campuses it educates more than 6,000 students from over 110 nationalities in hospitality management, culinary arts, and business. It was surfaced as a portfolio company of idg-capital and added to the API Evangelist network for enrichment. As of this pass SEG publishes no public developer portal, API documentation, SDKs, or machine-readable API surface; this profile is maintained as a company/identity record rather than an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swiss-education-group.png
layout: provider
modified: '2026-07-21'
name: Swiss Education Group
nav: Providers
network: true
overview: 'Swiss Education Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, Hospitality, and Hotel Management.


  Swiss Education Group''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.97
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
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiss-education-group/swiss-education-group-2026-09-02T161421.png
security:
- kind: domain-security
  name: Swiss Education Group Domain Security
  slug: swiss-education-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiss-education-group
tags:
- Company
- Consumer
- Education
- Hospitality
- Hotel Management
- Culinary Arts
- Switzerland
website: https://www.swisseducation.com/en/
---
