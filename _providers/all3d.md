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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/all3d/plans/all3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/all3d-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.all3d.ai/feed/
- group: company
  title: ''
  type: Website
  url: https://www.all3d.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://all3d.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://all3d.ai/how-all3d-works
- group: operate
  title: ''
  type: Support
  url: https://all3d.ai/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://app.all3d.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://all3d.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://all3d.ai/privacy
- group: agent
  href: https://artifacts.apis.io/all3d/llms/all3d-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/all3d-llms.txt
- group: auth
  href: https://artifacts.apis.io/all3d/security/all3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/all3d-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/all3d/terms/all3d-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/all3d-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/all3d/privacy/all3d-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/all3d-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/all3d/eligibility/all3d-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/all3d-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/all3d/ai-preferences/all3d-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/all3d-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/all3d/data-license/all3d-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/all3d-data-license.yml
created: '2026-07-17'
description: ALL3D, Inc. is a San Francisco AI-powered visual content platform that replaces traditional product photography for ecommerce brands and agencies. Users upload a product photo and its real-world dimensions, build a scene from inspiration images and props, and generate 4K studio and lifestyle images, influencer/UGC-style video, editable 3D models, 360-degree spins, product configurators, and AR "view in room" experiences accurate to real-world scale. Additional tools cover magic erase, item replacement, scale adjustment, bulk generation across hundreds of SKUs, team review/approval workflows, and direct publishing to Shopify and Amazon. Enterprise plans add API access and managed services. Surfaced as a portfolio company of Bullpen Capital and enriched into the API Evangelist network.
image: https://all3d.ai/favicon.png
layout: provider
modified: '2026-10-06'
name: All3D
nav: Providers
network: true
overview: 'All3D is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, 3D, E-Commerce, and Product Imagery.


  All3D''s developer surface includes pricing, getting-started guide, support, signup flow, and 12 more developer resources.'
plans:
- name: All3D Plans Pricing
  plan_count: 5
  slug: all3d-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 17.9
      score: 7.3
      weight: 0.15
    base: 22.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/all3d/all3d-2026-07-25T195641.png
security:
- kind: domain-security
  name: All3D Domain Security
  slug: all3d-domain-security
  summary_line: TLSv1.3
slug: all3d
tags:
- Company
- Artificial Intelligence
- 3D
- E-Commerce
- Product Imagery
- Visualization
- Generative AI
- Augmented Reality
- Retail
- Video Generation
website: https://www.all3d.ai
---
