---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/velvet/security/velvet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velvet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/velvet/llms/velvet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/velvet-llms.txt
- group: operate
  title: ''
  type: Support
  url: mailto:support@velvet.video
- group: company
  title: ''
  type: Website
  url: https://velvetlab.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://velvetlab.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://velvetlab.ai/terms.html
- group: start
  title: ''
  type: Login
  url: https://velvetlab.ai/dashboard
- group: commercial
  href: https://artifacts.apis.io/velvet/terms/velvet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/velvet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/velvet/privacy/velvet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/velvet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/velvet/eligibility/velvet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/velvet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/velvet/ai-preferences/velvet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/velvet-ai-preferences.yml
created: '2026-07-17'
description: Velvet is a multimodal AI model R&D company (the "multimodal data lab") based in San Francisco and backed by Y Combinator's Fall 2025 batch. It partners with frontier AI labs and enterprises to build state-of-the-art video datasets and evaluation frameworks that improve models' spatial reasoning and interactive, low-latency capabilities. Velvet operates an invite-only platform for sourcing and contributing multimodal training data, with contributor payouts via Stripe and Wise. It was founded by Lucas Mantovani (CEO, formerly video data at Meta FAIR) and Lucas Tucker (CTO, formerly Adobe). As of this enrichment pass the company publishes no public API, developer documentation, or SDK.
image: https://velvetlab.ai/logos/LOGO_UPSCALED.png
layout: provider
modified: '2026-07-21'
name: Velvet
nav: Providers
network: true
overview: 'Velvet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Multimodal AI, Machine Learning, and Datasets.


  Velvet''s developer surface includes support and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/velvet/velvet-2026-09-02T165623.png
security:
- kind: domain-security
  name: Velvet Domain Security
  slug: velvet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: velvet
tags:
- Company
- Artificial Intelligence
- Multimodal AI
- Machine Learning
- Datasets
- Model Evaluation
- Video
- World Models
- Y Combinator
website: https://velvetlab.ai
---
