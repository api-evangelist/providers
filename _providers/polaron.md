---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://polaron.ai
- group: other
  title: ''
  type: Platform
  url: https://polaron.ai/platform
- group: company
  title: ''
  type: About
  url: https://polaron.ai/about-us
- group: company
  title: ''
  type: Blog
  url: https://polaron.ai/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Polaron-AI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polaron.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polaron.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:info@polaron.ai
- group: start
  title: ''
  type: Login
  url: https://app.polaron.ai
- group: auth
  href: https://artifacts.apis.io/polaron/security/polaron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polaron-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/polaron/llms/polaron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polaron-llms.txt
- group: commercial
  href: https://artifacts.apis.io/polaron/plans/polaron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polaron-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/polaron/rate-limits/polaron-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polaron-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polaron/terms/polaron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polaron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polaron/privacy/polaron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polaron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polaron/eligibility/polaron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polaron-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/polaron/ai-preferences/polaron-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/polaron-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/polaron/data-license/polaron-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polaron-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Polaron ships no developer surface at all on its marketing site — the 22-URL sitemap has no /developers, /docs or /pricing entry — and the product's own backend at https://app.polaron.ai/api/ answers every path, including /api/openapi.json and /api/docs, with a blanket HTTP 401 {"detail":"Unauthorized"}, so the contract is reachable only with an active tenant account.
  evidence:
  - status: 401
    url: https://app.polaron.ai/api/openapi.json
  - status: 401
    url: https://app.polaron.ai/api/docs
  - status: 404
    url: https://www.polaron.ai/pricing
  - status: 404
    url: https://polaron.ai/.well-known/security.txt
  - status: 200
    url: https://api.github.com/orgs/Polaron-AI
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'Polaron is a London-based AI software company that builds "the intelligence layer for materials science." Its platform applies machine learning to microscopy and image data to automate microstructure analysis, connecting process, structure, and performance so materials engineering teams can characterise, design, and manufacture materials faster and with less uncertainty. The platform centers on three core model families: Segmentation (identifying and measuring microstructural features), Reconstruction (converting 2D micrographs into 3D representations), and Design (optimising microstructural parameters). It is applied across batteries, metals and alloys, composites, ceramics, additive manufacturing, and pharmaceuticals, spanning R&D, quality and qualification, and modelling and simulation workflows. Polaron is backed by Speedinvest and research institutions including Imperial College London, Manchester, Oxford, and Cambridge.'
image: https://cdn.prod.website-files.com/66dacfc633b8a155263481fd/69813922f2dab1f63b99d94c_Frame%201707484013.png
layout: provider
modified: '2026-08-17'
name: Polaron
nav: Providers
network: true
overview: 'Polaron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Materials Science, Artificial Intelligence, Machine Learning, and Microscopy.


  Polaron''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: Polaron Plans Pricing
  plan_count: 0
  slug: polaron-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Polaron Rate Limits
  slug: polaron-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 14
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polaron/polaron-2026-09-02T151642.png
security:
- kind: domain-security
  name: Polaron Domain Security
  slug: polaron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polaron
tags:
- Company
- Materials Science
- Artificial Intelligence
- Machine Learning
- Microscopy
- Microstructure
- Batteries
- 3D Printing
- Deep Tech
- Simulation
website: https://polaron.ai
---
