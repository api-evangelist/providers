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
  url: https://superfuel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superfuel.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superfuel.io/getting-started/index.md
- group: agent
  href: https://artifacts.apis.io/superfuel-ai/llms/superfuel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superfuel-ai-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://superfuel.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://superfuel.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.superfuel.io/start
- group: start
  title: ''
  type: Login
  url: https://app.superfuel.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superfuel.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superfuel.io/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@superfuel.io
- group: auth
  href: https://artifacts.apis.io/superfuel-ai/security/superfuel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superfuel-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/superfuel-ai/terms/superfuel-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superfuel-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superfuel-ai/privacy/superfuel-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superfuel-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superfuel-ai/eligibility/superfuel-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superfuel-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superfuel-ai/ai-preferences/superfuel-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superfuel-ai-ai-preferences.yml
created: '2026-07-17'
description: 'Superfuel is an AI agent for Amazon sellers that reads competitor data, customer reviews, brand analytics, and product features, then writes and measures optimized product listings — most notably Amazon titles and the new 125-character Item Highlights field. Sellers connect their Amazon Seller Central account and run pre-built or custom Workflows (schedulable, with execution traces) that automate repetitive catalog and market-analysis tasks, while a measurement system isolates a change''s real impact on CTR, sessions, and conversion by stripping out price, ad spend, seasonality, and deals. Superfuel is an end-user SaaS product (credit-metered plans) rather than a developer API provider; it publishes product documentation on Mintlify but no first-party public REST API. Backed by Accel; sector: ecommerce.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superfuel-ai.png
layout: provider
modified: '2026-07-21'
name: Superfuel AI
nav: Providers
network: true
overview: 'Superfuel AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Amazon, Amazon Sellers, and Listing Optimization.


  Superfuel AI''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 18.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superfuel-ai/superfuel-ai-2026-09-02T161230.png
security:
- kind: domain-security
  name: Superfuel AI Domain Security
  slug: superfuel-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: superfuel-ai
tags:
- Company
- E-Commerce
- Amazon
- Amazon Sellers
- Listing Optimization
- AI Agents
- Workflows
- Software-as-a-Service
website: https://superfuel.io/
---
