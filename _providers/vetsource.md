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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://vetsource.com/
- group: company
  title: ''
  type: About
  url: https://vetsource.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://vetsource.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://vetsource.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://vetsource.com/log-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.vetsource.com/m/4b45c75df5bb0014/original/Pet-Owner-Terms-of-Use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assets.vetsource.com/m/4333987cd01e2eaf/original/VFoC-Privacy-Policy.pdf
- group: auth
  href: https://artifacts.apis.io/vetsource/security/vetsource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetsource-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vetsource/terms/vetsource-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vetsource-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vetsource/privacy/vetsource-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vetsource-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vetsource/eligibility/vetsource-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vetsource-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vetsource/ai-preferences/vetsource-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vetsource-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vetsource/data-license/vetsource-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vetsource-data-license.yml
created: '2026-07-17'
description: VetSource is a veterinary technology and pharmacy company founded in 2008 that delivers a suite of pharmacy, technology, and business services for the pet health industry. Its offerings span home-delivery prescription management (an online pharmacy and prescription workflow that lets veterinary practices prescribe and fulfill medications with compliance and revenue tools), the Vet2Pet client-engagement platform (a custom-branded app connecting practices with pet owners for communication, reminders, loyalty, and telehealth), and data/analytics services that provide industry benchmarking and practice performance insights. VetSource serves veterinary practices and pet owners across North America. No public developer API, developer portal, or API documentation is published; this profile captures the company identity and probed domain-security posture.
image: https://vetsource.com/wp-content/uploads/2022/11/social_logo.png
layout: provider
modified: '2026-07-21'
name: VetSource
nav: Providers
network: true
overview: 'VetSource is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Veterinary, Pharmacy, and Pet Health.


  VetSource''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vetsource/vetsource-2026-09-02T165827.png
security:
- kind: domain-security
  name: VetSource Domain Security
  slug: vetsource-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vetsource
tags:
- Company
- Healthcare
- Veterinary
- Pharmacy
- Pet Health
- Practice Management
- Client Engagement
- Data Analytics
website: https://vetsource.com/
---
