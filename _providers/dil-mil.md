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
  href: https://artifacts.apis.io/dil-mil/security/dil-mil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dil-mil-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dil-mil/llms/dil-mil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dil-mil-llms.txt
- group: company
  title: ''
  type: Website
  url: https://dilmil.co
- group: operate
  title: ''
  type: Support
  url: https://dilmil.helpshift.com/hc/en/3-dil-mil/
- group: company
  title: ''
  type: Blog
  url: https://dilmil.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dilmil.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dilmil.co/privacy-policy
- group: company
  title: ''
  type: About
  url: https://dilmil.co/about
- group: company
  title: ''
  type: Careers
  url: https://dilmil.co/careers
- group: commercial
  href: https://artifacts.apis.io/dil-mil/terms/dil-mil-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dil-mil-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dil-mil/privacy/dil-mil-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dil-mil-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dil-mil/eligibility/dil-mil-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dil-mil-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dil-mil/ai-preferences/dil-mil-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dil-mil-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dil-mil/data-license/dil-mil-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dil-mil-data-license.yml
created: '2026-07-17'
description: Dil Mil is a South Asian dating and matchmaking platform built to help singles find meaningful, culturally-grounded connections. Its mobile app offers matching algorithms, interest-based community chat rooms, global matching that reaches beyond geography, and a VIP Elite membership tier with premium features such as unlimited likes, rewind, and advanced filtering. The company markets itself under the tagline "Find Something Real" and highlights thousands of documented success stories among South Asian singles worldwide. Dil Mil is a consumer mobile application with no public developer or API surface; it was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for tracking.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dil-mil.png
layout: provider
modified: '2026-07-18'
name: Dil Mil
nav: Providers
network: true
overview: 'Dil Mil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dating, Social, Matchmaking, and South Asian.


  Dil Mil''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/dil-mil/dil-mil-2026-07-25T212033.png
security:
- kind: domain-security
  name: Dil Mil Domain Security
  slug: dil-mil-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dil-mil
tags:
- Company
- Dating
- Social
- Matchmaking
- South Asian
- Mobile App
- Consumer
website: https://dilmil.co
---
