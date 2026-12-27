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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AdCreator AI provides advertising creative generation via its Shopify app.
  name: AdCreator AI API
  slug: adcreator-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/adcreator-ai-com/plans/adcreator-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adcreator-ai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adcreator-ai-com/llms/adcreator-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adcreator-ai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/adcreator-ai-com/a2a/adcreator-ai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adcreator-ai-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/adcreator-ai-com/hosts/adcreator-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adcreator-ai-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adcreator-ai.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://adcreator-ai.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adcreator-ai.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://adcreator-ai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://adcreator-ai.com/blog
- group: auth
  href: https://artifacts.apis.io/adcreator-ai-com/security/adcreator-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adcreator-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adcreator-ai.com/
- group: commercial
  href: https://artifacts.apis.io/adcreator-ai-com/terms/adcreator-ai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adcreator-ai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adcreator-ai-com/privacy/adcreator-ai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adcreator-ai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adcreator-ai-com/eligibility/adcreator-ai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adcreator-ai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adcreator-ai-com/ai-preferences/adcreator-ai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adcreator-ai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adcreator-ai-com/data-license/adcreator-ai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adcreator-ai-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Pricing page provides API info but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://adcreator-ai.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AdCreator AI is a Shopify app that uses artificial intelligence to generate advertising creatives for Facebook, Instagram, TikTok, and Google from product photos in about 60 seconds. It offers a free tier, a trial, and paid plans with multiple ad variants, and includes a tariff calculator for import duties. The platform also provides real‑time rate alerts via email, Slack, or webhook, and features tools like headline generation, ad rewriting, and brand voice assistance.
image: https://adcreator-ai.com/public/og-image.png
layout: provider
modified: '2026-10-31'
name: AdCreator AI
nav: Providers
network: true
overview: 'AdCreator AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Shopify, Marketing, and E-Commerce.


  AdCreator AI''s developer surface includes signup flow, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: AdCreator AI Plans Pricing
  plan_count: 4
  slug: adcreator-ai-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 22.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/adcreator-ai-com/adcreator-ai-com-2026-12-08T091050.png
security:
- kind: domain-security
  name: AdCreator AI Domain Security
  slug: adcreator-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: adcreator-ai-com
tags:
- Advertising
- Artificial Intelligence
- Shopify
- Marketing
- E-Commerce
- Company
website: https://adcreator-ai.com/
---
