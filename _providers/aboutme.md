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
  url: https://about.me
- group: commercial
  title: ''
  type: Pricing
  url: https://about.me/pricing
- group: start
  title: ''
  type: SignUp
  url: https://about.me/signup/start
- group: start
  title: ''
  type: Login
  url: https://about.me/login
- group: operate
  title: ''
  type: Support
  url: https://support.about.me/
- group: company
  title: ''
  type: Blog
  url: https://blog.about.me/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.me/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.me/privacy
- group: auth
  href: https://artifacts.apis.io/aboutme/security/aboutme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aboutme-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aboutme/terms/aboutme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aboutme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aboutme/privacy/aboutme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aboutme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aboutme/eligibility/aboutme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aboutme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aboutme/ai-preferences/aboutme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aboutme-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aboutme/data-license/aboutme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aboutme-data-license.yml
created: '2026-07-17'
description: About.me is a personal homepage and online-identity platform that lets anyone create a free, one-page website in minutes to showcase their work, links, bio, and story on a claimable about.me/username profile page. Founded in 2009 and acquired by Vistaprint (Cimpress) in 2013, the service has evolved to add an AI "Virtual Twin" that lets visitors chat with an AI version of the page owner to answer questions, capture leads into a CRM, and schedule appointments automatically. About.me offers free, Standard, and Pro tiers with custom-domain connection, portfolio media, Google Analytics, and branding controls. It does not currently expose a public developer API.
image: https://about.me/s3/h/z/social.2ec36ec3.png
layout: provider
modified: '2026-07-17'
name: About.me
nav: Providers
network: true
overview: 'About.me is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Website, Online Identity, Profile Page, and Personal Branding.


  About.me''s developer surface includes pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.53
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aboutme/aboutme-2026-07-25T181403.png
security:
- kind: domain-security
  name: About.me Domain Security
  slug: aboutme-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: aboutme
tags:
- Company
- Personal Website
- Online Identity
- Profile Page
- Personal Branding
- Website Builder
- Landing Pages
- Portfolio
- Artificial Intelligence
- Lead Capture
website: https://about.me
---
