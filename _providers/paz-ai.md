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
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 2.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/paz-ai/plans/paz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paz-ai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.paz.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.paz.ai/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/paz-ai/security/paz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paz.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://paz.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://paz.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paz.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paz.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/paz-ai/terms/paz-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paz-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paz-ai/privacy/paz-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paz-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paz-ai/eligibility/paz-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paz-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paz-ai/ai-preferences/paz-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paz-ai-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://paz.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Paz.ai is an AI commerce platform that helps merchants win visibility and sales across AI shopping channels such as ChatGPT, Google AI Mode, and Perplexity. It runs three autonomous agents — a Monitor agent that benchmarks catalog performance across AI channels, an Optimizer agent that enriches product titles, attributes, and structured data, and a Distributor agent that publishes AI-optimized feeds to agentic commerce endpoints — producing an AI-optimized copy of a product catalog without modifying the live store. It integrates with Shopify, Adobe Commerce, and Salesforce Commerce, plus CSV and a custom API on enterprise plans. Backed by Mayfield.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paz-ai.png
layout: provider
modified: '2026-10-06'
name: Paz Ai
nav: Providers
network: true
overview: 'Paz Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Commerce, E-Commerce, and Agentic Commerce.


  Paz Ai''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Paz Ai Plans Pricing
  plan_count: 2
  slug: paz-ai-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.6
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
screenshot: https://apis.io/screenshots/paz-ai/paz-ai-2026-08-07T191709.png
security:
- kind: domain-security
  name: Paz Ai Domain Security
  slug: paz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paz-ai
tags:
- Company
- Artificial Intelligence
- Commerce
- E-Commerce
- Agentic Commerce
- Product Feeds
- AI Search
- Retail
website: https://paz.ai
---
