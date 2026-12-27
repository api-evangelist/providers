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
  href: https://artifacts.apis.io/botika/plans/botika-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botika-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/botika/security/botika-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botika-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://botika.com
- group: commercial
  title: ''
  type: Pricing
  url: https://botika.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.botika.com/create
- group: company
  title: ''
  type: Blog
  url: https://botika.com/resources/thethread
- group: operate
  title: ''
  type: Support
  url: https://botika-io.crisp.help/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://botika.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://botika.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://botika.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/botika/terms/botika-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/botika-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/botika/privacy/botika-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botika-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/botika/eligibility/botika-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/botika-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/botika/ai-preferences/botika-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/botika-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/botika/data-license/botika-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/botika-data-license.yml
created: '2026-07-17'
description: Botika is an AI fashion-photography platform that helps online clothing and e-commerce brands replace traditional model photoshoots with generative AI. It turns flat-lay, mannequin, and basic on-model product photos into studio-quality images featuring fully AI-generated fashion models, poses, and on-brand backgrounds. Founded by Eran Dagan and Yarin Didi Meir and backed by an $8M seed round with participation from Seedcamp, Botika ships a web console, a native Shopify app, and an iOS app, cutting photoshoot costs by up to 90% and speeding time-to-market roughly 3x. A public API is on the company roadmap but is not yet released, so this profile currently captures company identity and public web properties rather than API artifacts.
image: https://cdn.prod.website-files.com/66fa67b1f207f846cd05b5a1/67a06455f82b2bd064ade29b_Botika_Logo_OpenGraph.png
layout: provider
modified: '2026-07-18'
name: Botika
nav: Providers
network: true
overview: 'Botika is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Fashion, and E-Commerce.


  Botika''s developer surface includes pricing, signup flow, engineering blog, support, and 11 more developer resources.'
plans:
- name: Botika Plans Pricing
  plan_count: 3
  slug: botika-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.0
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
screenshot: https://apis.io/screenshots/botika/botika-2026-07-25T203641.png
security:
- kind: domain-security
  name: Botika Domain Security
  slug: botika-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: botika
tags:
- Company
- Artificial Intelligence
- Generative AI
- Fashion
- E-Commerce
- Photography
- Computer Vision
- Retail
website: https://botika.com
---
