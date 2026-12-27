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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://blindmate.app
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@jasmine_blindmate
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blindmate.de/app-privacy-en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blindmate.de/app-agb-en
- group: operate
  title: ''
  type: Support
  url: mailto:team@blindmate.de
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/de/app/blindmate-friends-dating/id1547219764
- group: auth
  title: ''
  type: Security
  url: https://blindmate.de/hacker-policies/
- group: auth
  href: https://artifacts.apis.io/blindmate/security/blindmate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blindmate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blindmate/security/blindmate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blindmate-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/blindmate/terms/blindmate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blindmate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blindmate/privacy/blindmate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blindmate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blindmate/eligibility/blindmate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blindmate-eligibility.yml
created: '2026-07-17'
description: 'Blindmate is a friend-based dating app that inverts the swipe model: instead of writing their own profile, a single person''s friends answer questions about them, and matches are made through character-first "Blindchats" that surface compatibility before appearance. Founded in Germany and available on iOS and Android in German, English, and Spanish, the app reports over one million users and positions itself around trust, reduced harassment, data privacy, and green-energy infrastructure. Blindmate is a Speedinvest portfolio company; it is a consumer mobile product and publishes no public developer API, so this profile captures its web, security, and policy surface rather than API artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blindmate.png
layout: provider
modified: '2026-07-18'
name: Blindmate
nav: Providers
network: true
overview: 'Blindmate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dating, Social, Matchmaking, and Mobile App.


  Blindmate''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 15.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.63
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blindmate/blindmate-2026-07-25T203331.png
security:
- kind: domain-security
  name: Blindmate Domain Security
  slug: blindmate-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Blindmate Vulnerability Disclosure
  slug: blindmate-vulnerability-disclosure
  summary_line: contact published
slug: blindmate
tags:
- Company
- Dating
- Social
- Matchmaking
- Mobile App
- Consumer
- Privacy
website: https://blindmate.app
---
