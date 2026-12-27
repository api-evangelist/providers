---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/7cups/security/7cups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7cups-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/7cups/llms/7cups-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/7cups-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.7cups.com/
- group: company
  title: ''
  type: About
  url: https://www.7cups.com/about/
- group: operate
  title: ''
  type: Support
  url: https://help.7cups.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://www.7cups.com/community/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.7cups.com/Documents/PrivacyPolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.7cups.com/Documents/TermsOfService/
- group: start
  title: ''
  type: SignUp
  url: https://www.7cups.com/online-therapy/signup/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/7Cups
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.7cups.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.7cups.com/upgrade/
- group: auth
  href: https://artifacts.apis.io/7cups/security/7cups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7cups-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://help.7cups.com/hc/en-us/articles/360026079134-How-Much-Does-7-Cups-Online-Therapy-Cost
- group: other
  title: Solutions for Organizations
  type: Solutions
  url: https://www.7cups.com/solutions/
- group: auth
  href: https://artifacts.apis.io/7cups/security/7cups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7cups-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/7cups/terms/7cups-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/7cups-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/7cups/privacy/7cups-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/7cups-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/7cups/eligibility/7cups-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/7cups-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/7cups/ai-preferences/7cups-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/7cups-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/7cups/data-license/7cups-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/7cups-data-license.yml
created: '2026-07-17'
description: 7 Cups (7cups.com) is an on-demand emotional health and online therapy service founded in 2013 and backed by Y Combinator. It connects people seeking support with a network of trained volunteer listeners for free, anonymous one-on-one chat, and matches members with licensed therapists and social workers for paid online therapy delivered by messaging, audio, or video. The platform also runs peer community forums, group support chat rooms, and self-help "growth path" content. 7 Cups operates across 189 countries in 140 languages with hundreds of thousands of trained listeners. It is a consumer web and mobile product rather than an API-first developer platform; this profile is maintained in the API Evangelist network as a company record and carries no public API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/7cups.png
layout: provider
modified: '2026-08-08'
name: 7 Cups
nav: Providers
network: true
overview: '7 Cups is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Online Therapy, Emotional Support, and Counseling.


  7 Cups'' developer surface includes support, signup flow, pricing, and 18 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.95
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/7cups/7cups-2026-10-11T134454.png
security:
- kind: domain-security
  name: 7 Cups Domain Security
  slug: 7cups-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: 7cups
tags:
- Company
- Mental Health
- Online Therapy
- Emotional Support
- Counseling
- Healthcare
- Wellness
- Community
website: https://www.7cups.com/
---
