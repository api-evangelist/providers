---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/type/plans/type-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/type-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/type/llms/type-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/type-llms.txt
- group: other
  href: https://artifacts.apis.io/type/hosts/type-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/type-hosts.yml
- group: auth
  href: https://artifacts.apis.io/type/security/type-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/type-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://type.ai
- group: company
  title: ''
  type: Blog
  url: https://blog.type.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://type.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://type.ai/login.html
- group: start
  title: ''
  type: SignUp
  url: https://type.ai/login.html?signup=true
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://type.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://type.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://blog.type.ai/faqs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/type-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/typedotai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@typedotai
coverage:
  checked: '2026-12-24'
  detail: Type.ai sells a web-only AI writing editor on credit-based subscriptions; its site, llms.txt, sitemap, pricing page and FAQ name no API, SDK, MCP server or developer docs, and /api and /docs return 404 while api.type.ai and docs.type.ai do not resolve.
  evidence:
  - status: 200
    url: https://type.ai/llms.txt
  - status: 404
    url: https://type.ai/api
  - status: 404
    url: https://type.ai/docs
  - status: 200
    url: https://blog.type.ai/faqs
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Type.ai (TypeAI Inc., Y Combinator Winter 2023, New York) is an AI-native storytelling studio: a long-form AI writing assistant and document editor for novelists, screenwriters and fiction authors that drafts, rewrites and edits books, stories and professional documents using third-party models from OpenAI and Anthropic, sold as credit-based subscription plans. Type.ai publishes no public developer API, SDK or MCP server; it is a web application only.'
image: https://cdn.prod.website-files.com/6552b89c2624b95125bb6da0/68f131b46e5c52b4d5696e56_TYPE-Icon-ShapesSm-W-256.png
layout: provider
modified: '2026-12-24'
name: Type.ai
nav: Providers
network: true
overview: 'Type.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Writing, Content Creation, and Generative AI.


  Type.ai''s developer surface includes engineering blog, pricing, signup flow, support, YouTube channel, and 10 more developer resources.'
plans:
- name: Type.ai Plans Pricing
  plan_count: 4
  slug: type-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Type.ai Domain Security
  slug: type-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: type
tags:
- Company
- Artificial Intelligence
- Writing
- Content Creation
- Generative AI
- Productivity
- Consumer
website: https://type.ai
---
