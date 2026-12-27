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
  href: https://artifacts.apis.io/24symbols/security/24symbols-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/24symbols-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.24symbols.com
- group: operate
  title: ''
  type: Support
  url: https://www.24symbols.com/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.24symbols.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.24symbols.com/subscriptions
- group: start
  title: ''
  type: SignUp
  url: https://www.24symbols.com/users/sign_in
- group: start
  title: ''
  type: Login
  url: https://www.24symbols.com/users/sign_in
- group: company
  title: ''
  type: Blog
  url: https://www.24symbols.com/24stories/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.24symbols.com/license_agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.24symbols.com/privacy_policy
- group: commercial
  href: https://artifacts.apis.io/24symbols/terms/24symbols-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/24symbols-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/24symbols/privacy/24symbols-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/24symbols-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/24symbols/eligibility/24symbols-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/24symbols-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/24symbols/ai-preferences/24symbols-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/24symbols-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/24symbols/data-license/24symbols-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/24symbols-data-license.yml
created: '2026-07-17'
description: 24Symbols is a digital reading subscription service, often described as a "Spotify for books," giving readers unlimited access to a catalog of more than 500,000 e-books across Spanish, English, German, Italian, Portuguese, and French for a flat monthly fee. Founded in Madrid and backed by Seedcamp, the platform lets subscribers read on smartphones, tablets, e-readers, and the web, build personal bookshelves, track reading progress, and follow other readers and authors through its social reading community. Alongside its consumer premium plan, 24Symbols offers B2B "reading space" solutions that let hotels, telecoms, media outlets, educational institutions, and loyalty or employee programs license library access for their audiences. The company operates as a consumer- and business-facing subscription product and does not currently publish a public developer API, SDK, or partner integration surface; this profile captures its verifiable identity and public web properties.
image: https://24symbolsrepo.s3.amazonaws.com/general/images/24s_icon_256.png
layout: provider
modified: '2026-07-17'
name: 24Symbols
nav: Providers
network: true
overview: '24Symbols is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Books, Ebooks, Reading, and Digital Library.


  24Symbols'' developer surface includes support, pricing, signup flow, engineering blog, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 5.8
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/24symbols/24symbols-2026-07-25T181159.png
security:
- kind: domain-security
  name: 24Symbols Domain Security
  slug: 24symbols-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 24symbols
tags:
- Company
- Books
- Ebooks
- Reading
- Digital Library
- Subscription
- Media
- Publishing
- Entertainment
- Content
website: https://www.24symbols.com
---
