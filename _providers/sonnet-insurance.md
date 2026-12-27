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
  href: https://artifacts.apis.io/sonnet-insurance/security/sonnet-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonnet-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonnet.ca/
- group: company
  title: ''
  type: About
  url: https://www.sonnet.ca/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.sonnet.ca/blog
- group: company
  title: ''
  type: Partnerships
  url: https://www.sonnet.ca/partnerships
- group: start
  title: ''
  type: Login
  url: https://www.sonnet.ca/account-log-in
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonnet-insurance
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sonnetinsurance
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/sonnetinsurance/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/sonnetinsurance
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCEOXIbT5710DW8JhHfD_qhw
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@sonnetinsurance
- group: operate
  title: ''
  type: Support
  url: https://www.sonnet.ca/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.sonnet.ca/faqs
- group: start
  title: ''
  type: SignUp
  url: https://www.sonnet.ca/get-a-quote
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonnet.ca/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonnet.ca/privacy
- group: other
  title: ''
  type: Accessibility
  url: https://www.sonnet.ca/accessibility
- group: company
  title: ''
  type: News
  url: https://www.sonnet.ca/news
- group: company
  title: ''
  type: Careers
  url: https://www.sonnet.ca/join-us
- group: company
  title: ''
  type: Newsletter
  url: https://www.sonnet.ca/newsletter
- group: other
  title: ''
  type: Sitemap
  url: https://www.sonnet.ca/sitemap.xml
- group: agent
  href: https://artifacts.apis.io/sonnet-insurance/llms/sonnet-insurance-llms.txt
  title: llms.txt published by Sonnet Insurance
  type: LLMsTxt
  url: llms/sonnet-insurance-llms.txt
- group: other
  href: https://artifacts.apis.io/sonnet-insurance/llms/sonnet-insurance-llms.txt
  title: AI usage directives declared in Sonnet's llms.txt
  type: ContentSignal
  url: llms/sonnet-insurance-llms.txt
- group: other
  href: https://artifacts.apis.io/sonnet-insurance/endpoints/sonnet-insurance-observed-endpoints.yml
  title: Observed undocumented first-party endpoints (not a published API)
  type: EndpointInventory
  url: endpoints/sonnet-insurance-observed-endpoints.yml
- group: agent
  href: https://artifacts.apis.io/sonnet-insurance/well-known/sonnet-insurance-well-known.yml
  title: /.well-known/ probe record - nothing served
  type: WellKnownProbe
  url: well-known/sonnet-insurance-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/sonnet-insurance/terms/sonnet-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonnet-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonnet-insurance/privacy/sonnet-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonnet-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sonnet-insurance/eligibility/sonnet-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonnet-insurance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sonnet-insurance/ai-preferences/sonnet-insurance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sonnet-insurance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sonnet-insurance/data-license/sonnet-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sonnet-insurance-data-license.yml
created: '2026-07-25'
description: Sonnet Insurance is a Canadian direct-to-consumer digital property and casualty insurer launched in 2016 and a member of the Definity family of companies, underwriting its own auto, home, condo, tenant, landlord and pet policies through Sonnet Insurance Company. It sells auto, home, condo, tenant and landlord coverage in Ontario, Quebec, New Brunswick, Nova Scotia and Prince Edward Island, and home-only coverage in British Columbia and Alberta, positioning itself as "Canada's original digital-first home and auto insurance company" with a fully online quote-and-buy flow and licensed agents for support. Sonnet is an explicit direct writer -- its own FAQ states that "a third party -- even a licensed broker -- cannot purchase a Sonnet policy on your behalf" -- so it operates no broker or agency distribution channel and therefore no ACORD/AL3 agency-download path. Its API posture is closed -- no developer, developers, docs or api subdomain resolves in DNS, every first-party developer
  path probed returns HTTP 404, and no OpenAPI, Swagger, GraphQL, Postman collection, webhook catalog or partner technical onboarding surface is published. The only third-party integrations Sonnet describes -- the Kanetix.ca (RATESDOTCA) quote-and-buy partnership and the Sonnet Connect brand referral program -- are privately negotiated commercial arrangements with no public technical documentation. Two machine-readable surfaces do exist and are captured here. Sonnet serves a real llms.txt at www.sonnet.ca/llms.txt that declares per-agent AI-Training, AI-Generation, AI-Summarization and AI-Crawling directives (Allow for OpenAI, Google-DeepMind and Anthropic) alongside a curated reference-content index -- an AI consent signal rather than an API contract. And the secure.sonnet.ca quote-and-buy application is driven by an undocumented first-party REST/JSON surface under /api/v1 covering quoting, binding, policy servicing, payments and identity; it is observable from Sonnet's own public JavaScript
  bundle but carries no documentation, no specification and no third-party terms of use, so it is recorded as observed evidence, not as an integratable API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Sonnet Insurance
nav: Providers
network: true
overview: 'Sonnet Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Property and Casualty, Auto Insurance, and Home Insurance.


  Sonnet Insurance''s developer surface includes engineering blog, YouTube channel, support, FAQ, signup flow, product news, and 25 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sonnet-insurance/sonnet-insurance-2026-09-02T160220.png
security:
- kind: domain-security
  name: Sonnet Insurance Domain Security
  slug: sonnet-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sonnet-insurance
tags:
- Insurance
- Canada
- Property and Casualty
- Auto Insurance
- Home Insurance
- Insurtech
- Direct to Consumer
- Underwriting
- Claims
website: https://www.sonnet.ca/
---
