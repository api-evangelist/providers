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
api_count: 1
apis:
- description: API for Volley voice‑powered games platform, documented at the developer portal.
  name: Volley Games API
  slug: volley-games-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/volleythat-com/llms/volleythat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volleythat-com-llms.txt
- group: other
  href: https://artifacts.apis.io/volleythat-com/hosts/volleythat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/volleythat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/volleythat-com/vendors/volleythat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/volleythat-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weekend.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.weekend.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weekend.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.weekend.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.weekend.com/blog
- group: auth
  href: https://artifacts.apis.io/volleythat-com/security/volleythat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volleythat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weekend.com/volleygames
- group: commercial
  href: https://artifacts.apis.io/volleythat-com/terms/volleythat-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/volleythat-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/volleythat-com/eligibility/volleythat-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/volleythat-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/volleythat-com/ai-preferences/volleythat-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/volleythat-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/volleythat-com/data-license/volleythat-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/volleythat-com-data-license.yml
coverage:
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.weekend.com/volleygames
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Volley develops voice‑powered games for smart TVs and voice assistants, bringing interactive family entertainment like Jeopardy! and Wheel of Fortune to living‑room screens. The platform enables users to play games aloud, turning TV time into together time with friends and family. It partners with major TV manufacturers and voice platforms to deliver seamless experiences.
layout: provider
modified: '2026-10-29'
name: Volley
nav: Providers
network: true
overview: 'Volley is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Gaming, Smart TV, and Entertainment.


  Volley''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 17.9
      score: 9.6
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/volleythat-com/volleythat-com-2026-11-03T145914.png
security:
- kind: domain-security
  name: Volley Domain Security
  slug: volleythat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: volleythat-com
tags:
- Company
- Voice AI
- Gaming
- Smart TV
- Entertainment
website: https://www.weekend.com/volleygames
---
