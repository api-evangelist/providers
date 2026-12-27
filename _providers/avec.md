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
  href: https://artifacts.apis.io/avec/security/avec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avec.ai
- group: start
  title: ''
  type: SignUp
  url: https://avec.ai/download
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avec.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avec.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:hi@avec.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avec-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/avec
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@avec-ai
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/avecemail/
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/avec-ai-email-for-gmail/id6742199038
- group: commercial
  href: https://artifacts.apis.io/avec/terms/avec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avec/privacy/avec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avec/eligibility/avec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avec-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avec/ai-preferences/avec-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avec-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avec/data-license/avec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avec-data-license.yml
created: '2026-07-17'
description: Avec is a free, AI-powered email application for Gmail, built by Nearly Extraterrestrial Technology, Inc. The iOS app prioritizes a user's inbox and surfaces important messages one at a time in a card-based interface, learning individual preferences over time so the most relevant email rises to the top. Users swipe to mark messages done or save them for later, compose replies by voice in their own writing style, receive smart notifications with email summaries, and search their mailbox with natural-language AI. Founded in 2024 by CEO Jonathan Unikowski and backed at seed stage by Bloomberg Beta and Lightspeed Venture Partners, Avec is a consumer productivity product rather than an API provider - it exposes no public developer API, SDK, or documentation surface at this time.
image: https://avec.ai/opengraph-image.png
layout: provider
modified: '2026-07-18'
name: Avec
nav: Providers
network: true
overview: 'Avec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Productivity, Artificial Intelligence, and Gmail.


  Avec''s developer surface includes signup flow, support, YouTube channel, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.39
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avec/avec-2026-07-25T201914.png
security:
- kind: domain-security
  name: Avec Domain Security
  slug: avec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: avec
tags:
- Company
- Email
- Productivity
- Artificial Intelligence
- Gmail
- Email Management
- Consumer Applications
- iOS
website: https://www.avec.ai
---
