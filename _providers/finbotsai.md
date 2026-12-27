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
  url: https://www.finbots.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.finbots.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finbots.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finbots.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finbots-ai-pte-ltd/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/finbotsai
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/FinbotsArtificialIntelligence/
- group: auth
  href: https://artifacts.apis.io/finbotsai/security/finbotsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finbotsai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/finbotsai/llms/finbotsai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finbotsai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/finbotsai/terms/finbotsai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finbotsai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finbotsai/privacy/finbotsai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finbotsai-privacy-policy.yml
created: '2026-07-17'
description: Finbots.AI (finbots.ai) is a Singapore-headquartered fintech offering CreditX, a no-code, AI-powered credit risk platform that lets banks and lenders build, validate, and deploy application, behavioural, and collection scorecards in hours instead of months. Its proprietary, explainable machine-learning models power real-time lending decisions in under 0.03 seconds, and the platform adds a Decision Engine (business rules), propensity modelling, and managed data services. Backed by Accel, finbots.ai serves retail banking, SME lending, and credit-card clients across APAC and MEA markets, and was among the first fintechs to complete Singapore's AI Verify AI-governance testing framework. No public self-service developer API is published; API integration is enterprise and sales-gated.
image: https://www.finbots.ai/wp-content/uploads/2025/01/WC-Copy-of-CreditX-Website-2025-4.png
layout: provider
modified: '2026-07-19'
name: Finbots.AI
nav: Providers
network: true
overview: 'Finbots.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Credit Risk, Credit Scoring, and Fintech.


  Finbots.AI''s developer surface includes support and 10 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.4
      score: 0.9
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finbotsai/finbotsai-2026-07-25T214511.png
security:
- kind: domain-security
  name: Finbots.AI Domain Security
  slug: finbotsai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: finbotsai
tags:
- Company
- Artificial Intelligence
- Credit Risk
- Credit Scoring
- Fintech
- Lending
- Banking
- Machine Learning
- Risk Management
- Singapore
website: https://www.finbots.ai/
---
