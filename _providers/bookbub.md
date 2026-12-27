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
  href: https://artifacts.apis.io/bookbub/security/bookbub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookbub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bookbub.com/home/
- group: start
  title: ''
  type: Portal
  url: https://www.bookbub.com/partners/overview
- group: company
  title: ''
  type: Blog
  url: https://www.bookbub.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.bookbub.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bookbub.com/partners/featured_deals
- group: start
  title: ''
  type: SignUp
  url: https://partners.bookbub.com/users/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bookbub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bookbub.com/privacy
- group: commercial
  href: https://artifacts.apis.io/bookbub/terms/bookbub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bookbub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bookbub/privacy/bookbub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bookbub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bookbub/eligibility/bookbub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bookbub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bookbub/ai-preferences/bookbub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bookbub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bookbub/data-license/bookbub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bookbub-data-license.yml
created: '2026-07-17'
description: BookBub is a book-discovery and ebook-deals platform that connects a membership of over 10 million power readers with limited-time discounted ebooks, new releases, and preorders across major retailers (Kindle, Apple Books, Barnes & Noble, Kobo, Google Play) in the US, UK, Canada, and Australia. For readers it curates personalized daily deal alerts and recommendations; for authors and publishers it operates a partner side offering Featured Deals promotions, BookBub Ads (a self-serve display advertising platform), preorder and new-release alerts, author profiles, and free marketing tools, all managed through the Partner Dashboard. BookBub is backed by Bloomberg Beta. No public developer API is currently published; partner tooling is delivered through the web dashboard rather than a documented API surface.
image: https://www.bookbub.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Bookbub
nav: Providers
network: true
overview: 'Bookbub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Books, Publishing, Ebooks, and Reading.


  Bookbub''s developer surface includes developer portal, engineering blog, support, pricing, signup flow, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.64
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bookbub/bookbub-2026-07-25T203608.png
security:
- kind: domain-security
  name: Bookbub Domain Security
  slug: bookbub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bookbub
tags:
- Company
- Books
- Publishing
- Ebooks
- Reading
- Book Discovery
- Author Marketing
- Advertising
- Media
- Consumer
website: https://www.bookbub.com/home/
---
