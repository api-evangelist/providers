---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ArabyBot Agentic Access
  operation_count: 5
  slug: arabybot-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- description: ArabyBot WhatsApp OTP API for sending and verifying one‑time codes over WhatsApp.
  name: WhatsApp OTP API
  slug: whatsapp-otp-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/arabybot-com/agentic-access/arabybot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arabybot-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arabybot-com/plans/arabybot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arabybot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arabybot-com/rules/arabybot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/arabybot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/arabybot-com/vocabulary/arabybot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arabybot-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/arabybot-com/authentication/arabybot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arabybot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/arabybot-com/conformance/arabybot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arabybot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arabybot-com/llms/arabybot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arabybot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/arabybot-com/well-known/arabybot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arabybot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/arabybot-com/hosts/arabybot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arabybot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/arabybot-com/vendors/arabybot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arabybot-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/arabybot-com/packages/arabybot-com-packages.yml
  title: ''
  type: Packages
  url: packages/arabybot-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.arabybot.com/home/terms_use
- group: auth
  title: ''
  type: Security
  url: https://arabybot.com/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@arabybot/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.arabybot.com/home/privacy_policy
- group: start
  title: ''
  type: Login
  url: https://app.arabybot.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://arabybot.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://arabybot.com/guides/auto-comment-bot
- group: auth
  href: https://artifacts.apis.io/arabybot-com/security/arabybot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arabybot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arabybot.com
- group: docs
  title: ''
  type: Documentation
  url: https://arabybot.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://arabybot.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://arabybot.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://arabybot.com/openapi.json
  - status: 403
    url: https://api.arabybot.com/mcp
  - status: 401
    url: https://app.arabybot.com/mcp
  - status: 200
    url: https://arabybot.com
  reason: partner-login
  state: gated
created: '2026-12-07'
description: ArabyBot provides an Arabic-first omnichannel messaging platform that integrates WhatsApp, Instagram, Facebook Messenger, and TikTok, powered by AI agents. The service offers chatbot automation, AI-driven advertising, OTP verification, and a unified inbox for businesses across the Middle East and North Africa. It includes e‑commerce integration, customizable templates, and analytics, enabling merchants to sell and support customers directly within chat apps. Official Meta Business Partner, ArabyBot targets enterprises seeking localized conversational commerce solutions.
image: https://arabybot.com/assets/img/og-custom.1200.jpg?v=1791495556
layout: provider
modified: '2026-12-07'
name: ArabyBot
nav: Providers
network: true
overview: 'ArabyBot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Artificial Intelligence, WhatsApp, Instagram, and Facebook Messenger.


  The ArabyBot catalog on APIs.io includes 1 Spectral governance ruleset.


  ArabyBot''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: ArabyBot Plans Pricing
  plan_count: 5
  slug: arabybot-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: ArabyBot API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: arabybot-com-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 35.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arabybot-com/arabybot-com-2026-12-08T192709.png
security:
- kind: authentication
  name: ArabyBot Authentication
  slug: arabybot-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ArabyBot Domain Security
  slug: arabybot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arabybot-com
tags:
- Messaging
- Artificial Intelligence
- WhatsApp
- Instagram
- Facebook Messenger
- TikTok
- E-Commerce
website: https://arabybot.com
---
