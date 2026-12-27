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
  href: https://artifacts.apis.io/beisen/security/beisen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beisen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beisen.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.italent.cn/
- group: build
  href: https://artifacts.apis.io/beisen/packages/beisen-packages.yml
  title: ''
  type: Packages
  url: packages/beisen-packages.yml
- group: build
  href: https://artifacts.apis.io/beisen/packages/beisen-packages.yml
  title: ''
  type: SDKs
  url: packages/beisen-packages.yml
- group: agent
  href: https://artifacts.apis.io/beisen/llms/beisen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beisen-llms.txt
created: '2026-07-17'
description: Beisen (北森) is a China-based enterprise software company and the country's largest cloud-native Human Capital Management (HCM) and talent-management SaaS provider, delivered through its iTalent platform. Its integrated suite spans recruiting and applicant tracking, talent assessment and psychometric testing, performance and goals (OKR), core HR and personnel records, compensation, learning and development, and succession planning for large enterprises. Beisen operates an Open Platform (open.italent.cn) that lets partners and customers integrate HR data and workflows into the iTalent ecosystem via web APIs. The company is publicly listed on the Hong Kong Stock Exchange (9669) and was surfaced to the API Evangelist network as a SoftBank Vision Fund portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beisen.png
layout: provider
modified: '2026-07-18'
name: Beisen
nav: Providers
network: true
overview: Beisen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Human Resources, HCM, and Talent Management.
random_paper: 30
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.31
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beisen/beisen-2026-07-25T202708.png
security:
- kind: domain-security
  name: Beisen Domain Security
  slug: beisen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beisen
tags:
- Company
- Enterprise
- Human Resources
- HCM
- Talent Management
- Recruiting
- Software-as-a-Service
- China
website: https://www.beisen.com/
---
