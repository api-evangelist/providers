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
  href: https://artifacts.apis.io/eduadvisor/security/eduadvisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eduadvisor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eduadvisor.my
- group: company
  title: ''
  type: Blog
  url: https://eduadvisor.my/articles
- group: operate
  title: ''
  type: Support
  url: https://eduadvisor.my/help-centre
- group: operate
  title: ''
  type: HelpCenter
  url: https://eduadvisor.my/help-centre
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eduadvisor.my/privacy-statement
- group: start
  title: ''
  type: Login
  url: https://eduadvisor.my/login
- group: other
  href: https://artifacts.apis.io/eduadvisor/privacy/eduadvisor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eduadvisor-privacy-policy.yml
created: '2026-07-17'
description: EduAdvisor is a Malaysian education platform that helps students compare, plan and apply for tertiary education. It provides course and university comparison tools, scholarship matching, study-abroad guidance, and free education counseling, working directly with 100+ universities and colleges in Malaysia and abroad to streamline applications for prospective students. The company was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. EduAdvisor currently operates as a consumer-facing WordPress web platform with no public developer program, API, or documentation surface at the time of this enrichment pass.
image: https://cdn.eduadvisor.my/general/meta_images/2022-11-07/eduadvisor-hompage-meta-1667806091.webp
layout: provider
modified: '2026-07-19'
name: EduAdvisor
nav: Providers
network: true
overview: 'EduAdvisor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Higher Education, and Student Services.


  EduAdvisor''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eduadvisor/eduadvisor-2026-07-25T212904.png
security:
- kind: domain-security
  name: EduAdvisor Domain Security
  slug: eduadvisor-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: eduadvisor
tags:
- Company
- Education
- EdTech
- Higher Education
- Student Services
- Scholarships
- Malaysia
- University Admissions
website: https://eduadvisor.my
---
