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
  url: https://bluefever.com/
- group: company
  title: ''
  type: About
  url: https://bluefever.com/about
- group: company
  title: ''
  type: Blog
  url: https://bluefever.com/social-wellness-blog
- group: operate
  title: ''
  type: Support
  url: https://bluefever.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluefever.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bluefever.com/terms
- group: auth
  href: https://artifacts.apis.io/blue-fever/security/blue-fever-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-fever-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/blue-fever/terms/blue-fever-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blue-fever-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blue-fever/privacy/blue-fever-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blue-fever-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blue-fever/eligibility/blue-fever-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blue-fever-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blue-fever/data-license/blue-fever-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blue-fever-data-license.yml
created: '2026-07-17'
description: Blue Fever is a social and mental-health app for young people that pairs a judgment-free peer community with "Blue," an AI emotional-support companion, under the tagline "A place to feel seen, not be seen." Users share thoughts, moods, and creative expression and receive support from both community members and the AI companion, alongside curated wellness resources and crisis support. The app is available on iOS and Android, has been featured as an Apple App of the Day, and carries a 4.6 App Store rating. The company was surfaced as a Techstars portfolio company and added to the API Evangelist network; it is a consumer application with no public developer API, SDK, or documentation surface at this time.
image: https://images.squarespace-cdn.com/content/v1/5ec2d07f2c4cbc5165c94ceb/1622167439393-6SIUT445PWZY4T1JTI91/logo-blue.png?format=1500w
layout: provider
modified: '2026-07-18'
name: Blue Fever
nav: Providers
network: true
overview: 'Blue Fever is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Social, Wellness, and Artificial Intelligence.


  Blue Fever''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blue-fever/blue-fever-2026-07-25T203427.png
security:
- kind: domain-security
  name: Blue Fever Domain Security
  slug: blue-fever-domain-security
  summary_line: TLSv1.3 · HSTS
slug: blue-fever
tags:
- Company
- Mental Health
- Social
- Wellness
- Artificial Intelligence
- Consumer App
- Teens
- Emotional Support
website: https://bluefever.com/
---
