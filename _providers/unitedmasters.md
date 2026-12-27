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
- group: auth
  href: https://artifacts.apis.io/unitedmasters/security/unitedmasters-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unitedmasters-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://unitedmasters.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/unitedmasters/security/unitedmasters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitedmasters-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitedmasters.com
- group: operate
  title: ''
  type: Support
  url: https://support.unitedmasters.com
- group: company
  title: ''
  type: Blog
  url: https://news.unitedmasters.com
- group: commercial
  title: ''
  type: Pricing
  url: https://unitedmasters.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://unitedmasters.com/join/s/account-info
- group: start
  title: ''
  type: Login
  url: https://unitedmasters.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unitedmasters.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unitedmasters.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tommyboytech
- group: agent
  href: https://artifacts.apis.io/unitedmasters/well-known/unitedmasters-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unitedmasters-well-known.yml
- group: auth
  href: https://artifacts.apis.io/unitedmasters/well-known/unitedmasters-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unitedmasters-security.txt
- group: agent
  href: https://artifacts.apis.io/unitedmasters/llms/unitedmasters-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitedmasters-llms.txt
- group: commercial
  href: https://artifacts.apis.io/unitedmasters/terms/unitedmasters-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unitedmasters-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unitedmasters/privacy/unitedmasters-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unitedmasters-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unitedmasters/eligibility/unitedmasters-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unitedmasters-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unitedmasters/ai-preferences/unitedmasters-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unitedmasters-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unitedmasters/data-license/unitedmasters-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unitedmasters-data-license.yml
created: '2026-07-17'
description: UnitedMasters is an independent music distribution platform founded by Steve Stoute in 2017 and backed by Alphabet, Andreessen Horowitz (a16z), and Apple. Artists distribute music to 150+ streaming services while keeping full ownership of their master recordings, with real-time royalty payouts, Blueprint AI artist development tools, analytics, and brand and sync licensing partnerships with the NBA, ESPN, TikTok, and other major brands. UnitedMasters does not currently publish a public developer API, SDKs, or API documentation.
image: https://avatars.githubusercontent.com/u/26073772
layout: provider
modified: '2026-07-21'
name: UnitedMasters
nav: Providers
network: true
overview: 'UnitedMasters is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Music Distribution, Streaming, Royalties, and Creator Economy.


  UnitedMasters'' developer surface includes support, engineering blog, pricing, signup flow, and 16 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.24
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unitedmasters/unitedmasters-2026-09-02T164922.png
security:
- kind: domain-security
  name: UnitedMasters Domain Security
  slug: unitedmasters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UnitedMasters Vulnerability Disclosure
  slug: unitedmasters-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unitedmasters
tags:
- Music
- Music Distribution
- Streaming
- Royalties
- Creator Economy
- Entertainment
- Media
website: https://unitedmasters.com
---
