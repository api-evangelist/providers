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
- group: auth
  href: https://artifacts.apis.io/zaapi/security/zaapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zaapi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zaapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.zaapi.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.zaapi.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.zaapi.com/register
- group: start
  title: ''
  type: Login
  url: https://app.zaapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zaapi.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zaapi.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/zaapi/terms/zaapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zaapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zaapi/privacy/zaapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zaapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zaapi/eligibility/zaapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zaapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zaapi/ai-preferences/zaapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zaapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zaapi/data-license/zaapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zaapi-data-license.yml
created: '2026-07-17'
description: Zaapi is an all-in-one conversational AI and chat-commerce platform built for Southeast Asia's micro, small, and medium-sized e-commerce sellers. Founded in 2021 by Wilfried Buiron and launched in Thailand, Zaapi unifies customer conversations from Facebook, Instagram, LINE, WhatsApp, TikTok Shop, Shopee, Lazada, email, and a seller's own website into a single shared inbox, then layers AI agents, automations, broadcast campaigns, and analytics on top to turn those channels into revenue. It is backed by Partech, Global Founders Capital, and Flourish Ventures. As of this profile Zaapi exposes no public developer API, OpenAPI specification, SDK, or developer portal; webhook connectivity was signalled on the product roadmap but is not yet published.
image: https://cdn.prod.website-files.com/641814af0ec494592ec981d5/6808a3131f4cb51289af07e1_Logo-Zaapi-Primary-1.91_1.png
layout: provider
modified: '2026-07-21'
name: Zaapi
nav: Providers
network: true
overview: 'Zaapi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Conversational AI, Chat Commerce, and Customer Communication.


  Zaapi''s developer surface includes pricing, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 17.9
      score: 11.9
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zaapi/zaapi-2026-09-02T171424.png
security:
- kind: domain-security
  name: Zaapi Domain Security
  slug: zaapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zaapi
tags:
- Company
- Applicative Saas
- Conversational AI
- Chat Commerce
- Customer Communication
- E-Commerce
- Omnichannel Messaging
- Southeast Asia
- Small Business
website: https://www.zaapi.com/
---
