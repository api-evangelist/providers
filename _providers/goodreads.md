---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.goodreads.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.goodreads.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://help.goodreads.com/s/article/Does-Goodreads-support-the-use-of-APIs
- group: operate
  title: ''
  type: Support
  url: https://help.goodreads.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.goodreads.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.goodreads.com/user/sign_up
- group: start
  title: ''
  type: Login
  url: https://www.goodreads.com/user/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodreads.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodreads.com/about/privacy
- group: auth
  href: https://artifacts.apis.io/goodreads/authentication/goodreads-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodreads-authentication.yml
- group: agent
  href: https://artifacts.apis.io/goodreads/well-known/goodreads-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodreads-well-known.yml
- group: design
  href: https://artifacts.apis.io/goodreads/lifecycle/goodreads-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goodreads-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.goodreads.com/s/article/Does-Goodreads-support-the-use-of-APIs
- group: design
  href: https://artifacts.apis.io/goodreads/conformance/goodreads-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodreads-conformance.yml
- group: auth
  href: https://artifacts.apis.io/goodreads/security/goodreads-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodreads-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/goodreads/llms/goodreads-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodreads-llms.txt
- group: commercial
  href: https://artifacts.apis.io/goodreads/terms/goodreads-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodreads-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodreads/privacy/goodreads-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodreads-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodreads/eligibility/goodreads-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodreads-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodreads/ai-preferences/goodreads-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodreads-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goodreads/data-license/goodreads-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodreads-data-license.yml
created: '2026-07-17'
description: Goodreads is the world's largest site for readers and book recommendations, where members catalog and shelve books, rate and review them, track their reading progress, join reader groups, and receive personalized recommendations. Owned by Amazon since 2013, it originated as a portfolio company of True Ventures. Goodreads formerly operated a public developer API (XML over HTTP, authenticated with a developer key and OAuth 1.0a) that powered many third-party reading apps, but on 2020-12-08 it stopped issuing new developer keys and began retiring the program; there is no current public API. Goodreads still exposes a live OpenID Connect discovery document for account sign-in. This profile is enriched by the API Evangelist pipeline.
image: https://s.gr-assets.com/assets/icons/goodreads_icon_100x100-4a7d81b31d932cfc0be621ee15a14e70.png
layout: provider
modified: '2026-07-19'
name: Goodreads
nav: Providers
network: true
overview: 'Goodreads is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Books, Reading, and Social Network.


  Goodreads'' developer surface includes API reference, documentation, support, engineering blog, signup flow, authentication, and 15 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 24.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 25.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodreads/goodreads-2026-07-25T220056.png
security:
- kind: authentication
  name: Goodreads Authentication
  slug: goodreads-authentication
  summary_line: openIdConnect/oauth1 · 3 schemes
- kind: domain-security
  name: Goodreads Domain Security
  slug: goodreads-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodreads
tags:
- Company
- Consumer
- Books
- Reading
- Social Network
- Recommendations
- Reviews
- Amazon
website: https://www.goodreads.com/
---
