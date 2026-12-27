---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: OmniaGeo.ai SaaS Backend API providing citation optimization services
  name: Citead API
  slug: citead-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/citead-com/plans/citead-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citead-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/citead-com/llms/citead-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citead-com-llms.txt
- group: other
  href: https://artifacts.apis.io/citead-com/hosts/citead-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citead-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://citead.com/login
- group: company
  title: ''
  type: Blog
  url: https://citead.com/blog
- group: auth
  href: https://artifacts.apis.io/citead-com/security/citead-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citead-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citead.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://citead.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citead.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citead.com/privacy
- group: commercial
  href: https://artifacts.apis.io/citead-com/terms/citead-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citead-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citead-com/privacy/citead-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citead-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citead-com/eligibility/citead-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citead-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citead-com/ai-preferences/citead-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citead-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citead-com/data-license/citead-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citead-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: Root endpoint returns JSON metadata but no OpenAPI/AsyncAPI/GraphQL spec is available
  evidence:
  - status: 200
    url: https://api.citead.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Citead provides a Generative Engine Optimization (GEO) SaaS platform that evaluates web content for citation by AI models. Users paste a URL and receive a score across five criteria, with actionable recommendations to improve AI retrievability. The service offers tiered pricing, operates in French and English, and targets content creators, marketers, and SEO professionals seeking better visibility in ChatGPT, Perplexity, and Google AI Overviews.
layout: provider
modified: '2026-11-03'
name: Citead
nav: Providers
network: true
overview: 'Citead is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, SEO, Content Optimization, and Generative.


  Citead''s developer surface includes engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Citead Plans Pricing
  plan_count: 2
  slug: citead-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 20.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.12
  coverage:
    artifact_dirs: 15
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Citead Domain Security
  slug: citead-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: citead-com
tags:
- Company
- Artificial Intelligence
- SEO
- Content Optimization
- Generative
website: https://citead.com/
---
