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
api_count: 1
apis:
- description: AI-powered concert booking brief engine
  name: Callboard API
  slug: callboard-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/callboard-fm/plans/callboard-fm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callboard-fm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callboard-fm/conformance/callboard-fm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callboard-fm-conformance.yml
- group: other
  href: https://artifacts.apis.io/callboard-fm/hosts/callboard-fm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callboard-fm-hosts.yml
- group: other
  href: https://artifacts.apis.io/callboard-fm/vendors/callboard-fm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callboard-fm-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.callboard.fm/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.callboard.fm/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.callboard.fm/pricing
- group: start
  title: ''
  type: Login
  url: https://www.callboard.fm/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.callboard.fm/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.callboard.fm/blog
- group: auth
  href: https://artifacts.apis.io/callboard-fm/security/callboard-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callboard-fm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callboard.fm/
- group: commercial
  href: https://artifacts.apis.io/callboard-fm/terms/callboard-fm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callboard-fm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callboard-fm/privacy/callboard-fm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callboard-fm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callboard-fm/eligibility/callboard-fm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callboard-fm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/callboard-fm/ai-preferences/callboard-fm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/callboard-fm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/callboard-fm/data-license/callboard-fm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callboard-fm-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.callboard.fm/openapi.json
  - status: 401
    url: https://api.callboard.fm/mcp
  - status: 200
    url: https://callboard.fm/
  reason: partner-login
  state: gated
created: '2026-11-03'
description: Callboard.fm provides booking intelligence for independent concert promoters, offering market fit scores, venue size estimates, ticket pricing, and risk flags for artists in specific cities. Users can input an artist and city to receive a concise brief that helps assess the viability of a concert, supported by data on over 340 markets and 8 million artists. The service aims to streamline decision‑making for promoters seeking to book shows efficiently and profitably.
image: https://www.callboard.fm/opengraph-image?1cf1a0ed2e5596d7
layout: provider
modified: '2026-11-03'
name: Callboard.fm
nav: Providers
network: true
overview: 'Callboard.fm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Concerts, Booking, Intelligence, and Promoters.


  Callboard.fm''s developer surface includes pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Callboard.fm Plans Pricing
  plan_count: 4
  slug: callboard-fm-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callboard-fm/callboard-fm-2026-12-08T195217.png
security:
- kind: domain-security
  name: Callboard.fm Domain Security
  slug: callboard-fm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: callboard-fm
tags:
- Music
- Concerts
- Booking
- Intelligence
- Promoters
website: https://callboard.fm/
---
