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
  url: https://www.nplan.io
- group: company
  title: ''
  type: Blog
  url: https://www.nplan.io/blog-posts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nplan.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nplan.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nplan/
- group: auth
  href: https://artifacts.apis.io/nplan/security/nplan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nplan-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nplan/llms/nplan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nplan-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nplan/terms/nplan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nplan-terms-of-service.yml
created: '2026-07-17'
description: nPlan applies machine learning to construction project schedules to forecast and de-risk large capital projects. Trained on a large corpus of historical project schedules, its products (nPlan Insights Pro and nPlan Portfolio) analyze programme risk, benchmark schedules against similar projects, and surface the interventions most likely to keep delivery on time and on budget, with a Power BI integration for portfolio-level project controls. nPlan is a private enterprise SaaS company backed by GV (Google Ventures). As of this enrichment pass it exposes no public developer API, portal, or OpenAPI surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nplan.png
layout: provider
modified: '2026-07-20'
name: nPlan
nav: Providers
network: true
overview: 'nPlan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Construction, Artificial Intelligence, and Machine Learning.


  nPlan''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nplan/nplan-2026-08-07T185651.png
security:
- kind: domain-security
  name: nPlan Domain Security
  slug: nplan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nplan
tags:
- Company
- Enterprise
- Construction
- Artificial Intelligence
- Machine Learning
- Risk Management
- Project Controls
- Analytics
website: https://www.nplan.io
---
