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
- group: company
  title: ''
  type: Website
  url: https://pigeonly.com
- group: commercial
  title: ''
  type: Pricing
  url: https://pigeonly.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pigeonly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pigeonly.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://pigeonly.com/blog
- group: operate
  title: ''
  type: Support
  url: https://pigeonly.com/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://pigeonly.com/how-it-works
- group: start
  title: ''
  type: SignUp
  url: https://pigeon.ly/search
- group: start
  title: ''
  type: Login
  url: https://pigeon.ly/login
- group: auth
  href: https://artifacts.apis.io/pigeonly/security/pigeonly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pigeonly-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pigeonly/terms/pigeonly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pigeonly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pigeonly/privacy/pigeonly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pigeonly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pigeonly/eligibility/pigeonly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pigeonly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pigeonly/data-license/pigeonly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pigeonly-data-license.yml
created: '2026-07-17'
description: Pigeonly is an inmate-communication service that helps families and friends stay connected with incarcerated loved ones across more than 4,000 correctional facilities in the United States. Through its website and mobile apps, users can send photos, letters, postcards, greeting cards, and printed articles, and set up more affordable prison phone calls, all in a few clicks. Backed by 500 Global, Pigeonly is a consumer-facing platform; as of this enrichment pass it publishes no public API, developer portal, developer documentation, OAuth surface, or machine-readable specifications, so this profile captures its identity, public web properties, and probed domain-security posture rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pigeonly.png
layout: provider
modified: '2026-07-20'
name: Pigeonly
nav: Providers
network: true
overview: 'Pigeonly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Inmate Communication, Corrections, Prison Calls, and Photo Sharing.


  Pigeonly''s developer surface includes pricing, engineering blog, support, getting-started guide, signup flow, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pigeonly/pigeonly-2026-09-02T151242.png
security:
- kind: domain-security
  name: Pigeonly Domain Security
  slug: pigeonly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pigeonly
tags:
- Company
- Inmate Communication
- Corrections
- Prison Calls
- Photo Sharing
- Mail
- Consumer
- Communications
website: https://pigeonly.com
---
