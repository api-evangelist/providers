---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/otprun-com/plans/otprun-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otprun-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/otprun-com/conventions/otprun-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/otprun-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/otprun-com/conventions/otprun-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/otprun-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/otprun-com/llms/otprun-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otprun-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/otprun-com/well-known/otprun-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/otprun-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/otprun-com/hosts/otprun-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otprun-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/otprun-com/vendors/otprun-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/otprun-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://otprun.com/status
- group: start
  title: ''
  type: Login
  url: https://otprun.com/app/login
- group: auth
  href: https://artifacts.apis.io/otprun-com/security/otprun-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otprun-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otprun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://otprun.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://otprun.com/whatsapp-api
- group: start
  title: ''
  type: GettingStarted
  url: https://otprun.com/whatsapp-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://otprun.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otprun.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otprun.com/privacy
- group: commercial
  href: https://artifacts.apis.io/otprun-com/terms/otprun-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/otprun-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/otprun-com/privacy/otprun-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/otprun-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/otprun-com/eligibility/otprun-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/otprun-com-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://otprun.com/openapi.json
  - status: 401
    url: https://otprun.com/mcp
  - status: 200
    url: https://otprun.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: OTP Run provides a WhatsApp API service that lets businesses and developers send unlimited messages from their own phone number using AI assistants. The platform offers features like automated reminders, sign‑in codes, and AI‑driven conversations, all managed via a web dashboard without per‑message fees. It integrates with popular AI models such as ChatGPT and Claude, and includes pricing tiers, documentation, and a developer portal for easy integration.
image: https://otprun.com/og/home-en.jpg
layout: provider
modified: '2026-10-30'
name: otprun-com
nav: Providers
network: true
overview: 'otprun-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, WhatsApp, Artificial Intelligence, and Software-as-a-Service.


  otprun-com''s developer surface includes documentation, API reference, getting-started guide, pricing, and 16 more developer resources.'
plans:
- name: otprun-com Plans Pricing
  plan_count: 4
  slug: otprun-com-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 27.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/otprun-com/otprun-com-2026-11-03T140753.png
security:
- kind: domain-security
  name: otprun-com Domain Security
  slug: otprun-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: otprun-com
tags:
- Company
- Messaging
- WhatsApp
- Artificial Intelligence
- Software-as-a-Service
website: https://otprun.com/
---
