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
  url: https://qbiq.ai/
- group: start
  title: ''
  type: Login
  url: https://plan.qbiq.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.qbiq.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://qbiq.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qbiq.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qbiq.ai/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/qbiq/security/qbiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qbiq-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qbiq/terms/qbiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qbiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qbiq/privacy/qbiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qbiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qbiq/eligibility/qbiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qbiq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qbiq/ai-preferences/qbiq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qbiq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qbiq/data-license/qbiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qbiq-data-license.yml
created: '2026-07-17'
description: Qbiq is an AI-powered space planning and architectural visualization platform for real estate. It lets brokers, architects, developers, and space planners generate optimized 2D floor plans, photorealistic 3D renderings, virtual tours, Revit/CAD models, and quantity takeoffs from an uploaded space plan (CAD, PDF, or JPEG) in minutes. Qbiq automates test-fits and layout optimization for offices and commercial real estate, comparing multiple design options against program requirements. The company is backed by Insight Partners and was added to the API Evangelist network from a VC portfolio. As of this enrichment pass Qbiq operates a hosted web application (plan.qbiq.ai) and publishes no public API, developer portal, SDKs, or machine-readable specifications.
image: https://cdn.prod.website-files.com/67692a05930f9cc672e6320d/67f65c8677c29e606a3aba4c_og.png
layout: provider
modified: '2026-07-20'
name: Qbiq
nav: Providers
network: true
overview: 'Qbiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Architecture, Artificial Intelligence, and Space Planning.


  Qbiq''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.0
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
screenshot: https://apis.io/screenshots/qbiq/qbiq-2026-09-02T152421.png
security:
- kind: domain-security
  name: Qbiq Domain Security
  slug: qbiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qbiq
tags:
- Company
- Real Estate
- Architecture
- Artificial Intelligence
- Space Planning
- Construction
- Visualization
- PropTech
website: https://qbiq.ai/
---
