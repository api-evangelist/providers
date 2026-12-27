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
  url: http://www.lumity.com/
- group: company
  title: ''
  type: Blog
  url: https://lumity.com/lumity-blog
- group: start
  title: ''
  type: Login
  url: https://er-portal.lumity.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aleragroup.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aleragroup.com/terms
- group: auth
  href: https://artifacts.apis.io/lumity/security/lumity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumity-domain-security.yml
created: '2026-07-17'
description: 'Lumity is a digital employee benefits broker (part of Alera Group) that acts as an extension of HR teams, combining benefits-administration technology with dedicated benefits experts. Its platform centralizes plan management, eligibility, employee enrollment (web and mobile), renewal strategy and negotiation, year-round employee support, PEO migration, and reporting/analytics with cost forecasting. Lumity markets outcomes such as average cost savings through smarter plan selection and per-employee annual savings. It surfaced in the API Evangelist network as a portfolio company of Threshold Ventures (fintech). Enrichment found no first-party public API, developer portal, or specifications: the employer login portal (er-portal.lumity.com) redirects to the third-party PlanYear platform, and legal pages are served under Alera Group.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lumity.png
layout: provider
modified: '2026-07-20'
name: Lumity
nav: Providers
network: true
overview: 'Lumity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Employee Benefits, Insurance, and Benefits Administration.


  Lumity''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumity/lumity-2026-07-25T225719.png
security:
- kind: domain-security
  name: Lumity Domain Security
  slug: lumity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumity
tags:
- Company
- Fintech
- Employee Benefits
- Insurance
- Benefits Administration
- Human Resources
- Insurtech
website: http://www.lumity.com/
---
