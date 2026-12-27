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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/yoonaai/plans/yoonaai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yoonaai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.yoona.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yoona.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://design.yoona.ai/
- group: start
  title: ''
  type: Login
  url: https://design.yoona.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yoona.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://www.yoona.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.yoona.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yoona-ai
- group: auth
  href: https://artifacts.apis.io/yoonaai/security/yoonaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoonaai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/yoonaai/terms/yoonaai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yoonaai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yoonaai/eligibility/yoonaai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yoonaai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/yoonaai/data-license/yoonaai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yoonaai-data-license.yml
created: '2026-07-17'
description: Yoona.ai is an enterprise agentic-AI platform for product innovation, originally built for the fashion industry. It creates an adaptive "Enterprise Twin" of a brand by connecting PLM, ERP, e-commerce and market data into a single intelligence layer, then uses AI agents to autonomously generate product designs, optimize assortments and validate sell-through. Capabilities include text-to-image and sketch-to-design generation, trend and data analysis, and a Sales Confidence Algorithm. Integration with a customer's stack (Shopify to SAP) is offered via a flexible REST/GraphQL API, but that API is delivered as an Enterprise-tier custom integration — there is no public self-serve API, developer portal, or OpenAPI specification published as of this enrichment pass. Backed by Techstars.
image: http://static1.squarespace.com/static/5ff6cc37e6d81d46bdda981e/t/606c50663e6a781170e9345e/1617711206172/Yoona-Ai-Logo-Social-Media-Profile.png?format=1500w
layout: provider
modified: '2026-07-21'
name: Yoona.ai
nav: Providers
network: true
overview: 'Yoona.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fashion, Product Design, and Generative AI.


  Yoona.ai''s developer surface includes pricing, signup flow, engineering blog, support, and 9 more developer resources.'
plans:
- name: Yoona.ai Plans Pricing
  plan_count: 4
  slug: yoonaai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 17.9
      score: 7.6
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yoonaai/yoonaai-2026-09-02T171315.png
security:
- kind: domain-security
  name: Yoona.ai Domain Security
  slug: yoonaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yoonaai
tags:
- Company
- Artificial Intelligence
- Fashion
- Product Design
- Generative AI
- E-Commerce
- Retail
- PLM
website: https://www.yoona.ai/
---
