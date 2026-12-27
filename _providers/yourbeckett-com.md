---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Your Beckett provides a platform for managing notes, tasks, calendars, recipes, projects, and people with AI assistance.
  name: Your Beckett API
  slug: your-beckett-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/yourbeckett-com/plans/yourbeckett-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yourbeckett-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/yourbeckett-com/llms/yourbeckett-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yourbeckett-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/yourbeckett-com/well-known/yourbeckett-com-yourbeckett-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yourbeckett-com-yourbeckett-security.txt
- group: auth
  href: https://artifacts.apis.io/yourbeckett-com/well-known/yourbeckett-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yourbeckett-com-security.txt
- group: agent
  href: https://artifacts.apis.io/yourbeckett-com/well-known/yourbeckett-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yourbeckett-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yourbeckett-com/hosts/yourbeckett-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yourbeckett-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yourbeckett-com/vendors/yourbeckett-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yourbeckett-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.yourbeckett.com/security/
- group: start
  title: ''
  type: Login
  url: https://app.yourbeckett.com/auth/login
- group: auth
  href: https://artifacts.apis.io/yourbeckett-com/security/yourbeckett-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yourbeckett-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yourbeckett-com/security/yourbeckett-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourbeckett-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yourbeckett.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.yourbeckett.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yourbeckett.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yourbeckett.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.yourbeckett.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yourbeckett.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.yourbeckett.com/get/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.yourbeckett.com/mcp
  - status: 200
    url: https://yourbeckett.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Beckett AI provides an organization app that consolidates notes, tasks, calendars, recipes, projects, and people into a single platform. Available on iPhone, iPad, Android, Mac, Windows, and the web, it offers AI‑assisted assistance via Claude, ChatGPT, and Muse, enabling users to capture ideas, plan projects, and manage daily life. The service emphasizes privacy, with no ads and encrypted data, and offers a free‑week trial without requiring a payment method.
image: https://www.yourbeckett.com/og/default.png
layout: provider
modified: '2026-11-28'
name: Beckett AI
nav: Providers
network: true
overview: 'Beckett AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Organization and Calendar.


  Beckett AI''s developer surface includes documentation, support, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: Beckett AI Plans Pricing
  plan_count: 3
  slug: yourbeckett-com-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 25.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beckett AI Domain Security
  slug: yourbeckett-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Beckett AI Vulnerability Disclosure
  slug: yourbeckett-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yourbeckett-com
tags:
- Organization
- Calendar
website: https://yourbeckett.com/
---
