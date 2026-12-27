---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pinger.com/feed/
- group: auth
  href: https://artifacts.apis.io/pinger/security/pinger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pinger.com/
- group: company
  title: ''
  type: About
  url: https://www.pinger.com/about/
- group: operate
  title: ''
  type: Support
  url: https://www.pinger.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.sideline.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pinger.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pinger.com/privacy-policy/
- group: other
  title: ''
  type: Product
  url: https://textfree.com/
- group: other
  title: ''
  type: Product
  url: https://www.sideline.com/
- group: other
  title: ''
  type: Product
  url: https://getindex.com/
- group: agent
  href: https://artifacts.apis.io/pinger/llms/pinger-sideline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinger-sideline-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pinger/plans/pinger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pinger/rate-limits/pinger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinger/terms/pinger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pinger-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pinger/privacy/pinger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pinger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pinger/eligibility/pinger-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pinger-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pinger/ai-preferences/pinger-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pinger-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pinger/data-license/pinger-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pinger-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Pinger ships only end-user apps (TextFree, Sideline, Index) - there is no developer site (developer.pinger.com and docs.pinger.com do not resolve in DNS), and api.pinger.com is a retired or private mobile-app backend that 302s its root to the marketing site and returns 410 Gone for every path probed.
  evidence:
  - status: 410
    url: https://api.pinger.com/v1/
  - status: 404
    url: https://www.pinger.com/openapi.json
  - status: 404
    url: https://www.pinger.com/.well-known/api-catalog
  - status: 200
    url: https://www.sideline.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Pinger, Inc. is a San Jose, California mobile communications company founded in 2005 by former Palm managers Greg Woock and Joe Sipher. It builds consumer and small-business calling and texting apps rather than developer infrastructure: TextFree (launched 2009, the original free texting and calling app with a free US phone number), Sideline (a second phone number for work and privacy, with team number sharing, spam filtering, auto-reply and voicemail transcription) and Index (a dedicated business line with auto-reply, scheduling, broadcast messaging and payment collection). Sideline and TextFree have together been used by more than 100 million people. Pinger publishes no public developer program, API reference, OpenAPI definition or SDK — its integrations run the other way, with Index consuming third-party calendar (Google, iCloud, Outlook) and payment (PayPal, Venmo, Square) services. The one machine-readable artifact it publishes is an llms.txt information sheet on the Sideline
  domain.'
image: https://www.pinger.com/wp-content/uploads/2021/11/pinger_new@2x-277x300.png
layout: provider
modified: '2026-10-06'
name: Pinger
nav: Providers
network: true
overview: 'Pinger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Telecommunications, Messaging, and SMS.


  Pinger''s developer surface includes support and 18 more developer resources.'
plans:
- name: Pinger Plans Pricing
  plan_count: 0
  slug: pinger-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Pinger Rate Limits
  slug: pinger-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pinger/pinger-2026-09-02T151301.png
security:
- kind: domain-security
  name: Pinger Domain Security
  slug: pinger-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pinger
tags:
- Company
- Communications
- Telecommunications
- Messaging
- SMS
- Voice
- Mobile App
- Phone Numbers
- Consumer Applications
- Small Business
website: https://www.pinger.com/
---
