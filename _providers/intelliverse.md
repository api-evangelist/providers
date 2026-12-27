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
- group: other
  href: https://artifacts.apis.io/intelliverse/hosts/intelliverse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intelliverse-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.intelliverse.com/support/index.shtml
- group: company
  title: ''
  type: Newsroom
  url: https://www.intelliverse.com/news/index.shtml
- group: auth
  href: https://artifacts.apis.io/intelliverse/security/intelliverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelliverse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intelliverse.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.intelliverse.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.intelliverse.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intelliverse.com/privacy.shtml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intelliverse.com/terms/index.shtml
coverage:
  checked: '2026-12-04'
  detail: API root returns a JSP page with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.intelliverse.com/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Intelliverse provides cloud‑based telephony and sales‑enablement software, including a Salesforce‑integrated sales dialer, email tracking, voice messaging, outbound blast messaging, contact‑center solutions, live answering with a virtual receptionist, and managed appointment setting. Its platform, the Intelliverse Open Network (ION), offers APIs for making and receiving calls and other telephony functions. The company targets businesses seeking to improve customer experiences and sales productivity.
layout: provider
modified: '2026-12-04'
name: Intelliverse
nav: Providers
network: true
overview: 'Intelliverse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telephony, Sales Dialer, Email Tracker, Voice Messaging, and Contact Center.


  Intelliverse''s developer surface includes support, documentation, engineering blog, and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intelliverse/intelliverse-2026-12-08T220925.png
security:
- kind: domain-security
  name: Intelliverse Domain Security
  slug: intelliverse-domain-security
  summary_line: TLSv1.2 · DMARC
slug: intelliverse
tags:
- Telephony
- Sales Dialer
- Email Tracker
- Voice Messaging
- Contact Center
- Live Answering
- Appointment-Setting
website: https://www.intelliverse.com
---
