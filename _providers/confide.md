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
  href: https://artifacts.apis.io/confide/security/confide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getconfide.com
- group: operate
  title: ''
  type: Support
  url: https://support.getconfide.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://getconfide.com/products
- group: start
  title: ''
  type: SignUp
  url: https://getconfide.com/download
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getconfide.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getconfide.com/privacy
- group: commercial
  href: https://artifacts.apis.io/confide/terms/confide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/confide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/confide/privacy/confide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/confide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/confide/eligibility/confide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/confide-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/confide/ai-preferences/confide-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/confide-ai-preferences.yml
created: '2026-07-17'
description: Confide is a confidential messaging application that lets people communicate digitally with the same level of privacy and security as the spoken word. Messages are end-to-end encrypted, ephemeral (they disappear after being read), and screenshot-protected so recipients cannot capture or forward them. Available on iPhone, iPad, Android, Mac, and Windows across 200+ countries and 15 languages, with a free tier for individuals and small groups and a Confide Plus subscription that unlocks unlimited attachments, message retraction, incognito mode, nicknames, and themes. Confide is a consumer product and does not currently publish a public developer API, SDK, or developer portal; this profile is maintained as a company record backed by GV in the API Evangelist network.
image: https://static.getconfide.com/media/full/confide-logo-dark.png
layout: provider
modified: '2026-07-18'
name: Confide *
nav: Providers
network: true
overview: 'Confide * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Messaging, Encryption, and Privacy.


  Confide *''s developer surface includes support, pricing, signup flow, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/confide/confide-2026-07-25T210247.png
security:
- kind: domain-security
  name: Confide * Domain Security
  slug: confide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: confide
tags:
- Company
- Consumer
- Messaging
- Encryption
- Privacy
- Security
- Mobile
- Communications
website: https://getconfide.com
---
