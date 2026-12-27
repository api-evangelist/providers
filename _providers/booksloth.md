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
- group: other
  href: https://artifacts.apis.io/booksloth/hosts/booksloth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/booksloth-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/booksloth
- group: auth
  href: https://artifacts.apis.io/booksloth/security/booksloth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booksloth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.booksloth.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@booksloth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.booksloth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.booksloth.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/booksloth/terms/booksloth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/booksloth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/booksloth/privacy/booksloth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/booksloth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/booksloth/eligibility/booksloth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/booksloth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/booksloth/data-license/booksloth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/booksloth-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.booksloth.com/
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Booksloth is a community-driven platform that connects readers through personalized book recommendations, book clubs, and a store offering curated selections. Users can join the BookSloth app to track their reading history, discover new titles, and engage with fellow book enthusiasts. The service provides a blog, mobile apps for iPhone and Android, and integrates social media channels to foster a vibrant literary community. Founded in 2018, BookSloth aims to make reading a shared, enjoyable experience for all.
layout: provider
modified: '2026-10-12'
name: Booksloth
nav: Providers
network: true
overview: 'Booksloth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Book, Community, Reading, and App.


  Booksloth''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/booksloth/booksloth-2026-11-03T122227.png
security:
- kind: domain-security
  name: Booksloth Domain Security
  slug: booksloth-domain-security
  summary_line: TLSv1.3
slug: booksloth
tags:
- Company
- Book
- Community
- Reading
- App
website: https://www.booksloth.com/
---
