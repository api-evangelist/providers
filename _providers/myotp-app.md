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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OTP Verification service API providing endpoints for SMS, WhatsApp and Telegram 2FA.
  name: MyOTP API
  slug: myotp-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/myotp-app/plans/myotp-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myotp-app-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://myotp.app/security/
- group: auth
  href: https://artifacts.apis.io/myotp-app/security/myotp-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/myotp-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myotp-app/authentication/myotp-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myotp-app-authentication.yml
- group: agent
  href: https://artifacts.apis.io/myotp-app/llms/myotp-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myotp-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/myotp-app/well-known/myotp-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myotp-app-security.txt
- group: agent
  href: https://artifacts.apis.io/myotp-app/well-known/myotp-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myotp-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/myotp-app/hosts/myotp-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myotp-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/myotp-app/packages/myotp-app-packages.yml
  title: ''
  type: SDKs
  url: packages/myotp-app-packages.yml
- group: build
  href: https://artifacts.apis.io/myotp-app/packages/myotp-app-packages.yml
  title: ''
  type: Packages
  url: packages/myotp-app-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://myotp.app/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myotp.app/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://myotp.app/pricing/
- group: company
  title: ''
  type: Blog
  url: https://myotp.app/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.myotp.app</code
- group: docs
  title: ''
  type: APIReference
  url: https://myotp.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/myotp-app/security/myotp-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/myotp-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/myotp-app/security/myotp-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myotp-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myotp-app/security/myotp-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myotp-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myotp.app/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI or other machine‑readable contract found at common spec URLs on the provider's domain.
  evidence:
  - status: 404
    url: https://myotp.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: BroadNet Technologies LLC offers MyOTP.App, a multi‑channel OTP verification service supporting SMS, WhatsApp and Telegram. It enables developers to add two‑factor authentication quickly with automatic fallback, trial credits, and a free starter tier. The platform emphasizes security, fraud minimization, and easy integration for apps seeking robust user verification.
image: https://i0.wp.com/myotp.app/wp-content/uploads/2026/09/myotp-og-1200x630-1.png?fit=1200%2C630&ssl=1
layout: provider
modified: '2026-11-18'
name: BroadNet Technologies LLC
nav: Providers
network: true
overview: 'BroadNet Technologies LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include OTP, Two-Factor Authentication, SMS, WhatsApp, and Telegram.


  BroadNet Technologies LLC''s developer surface includes authentication, signup flow, pricing, engineering blog, API reference, and 15 more developer resources.'
plans:
- name: BroadNet Technologies LLC Plans Pricing
  plan_count: 3
  slug: myotp-app-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 20.4
      score: 24.3
      weight: 0.15
    base: 28.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BroadNet Technologies LLC Authentication
  slug: myotp-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BroadNet Technologies LLC Domain Security
  slug: myotp-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BroadNet Technologies LLC Vulnerability Disclosure
  slug: myotp-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: BroadNet Technologies LLC Trust Center
  slug: myotp-app-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR
slug: myotp-app
tags:
- OTP
- Two-Factor Authentication
- SMS
- WhatsApp
- Telegram
- Security
website: https://myotp.app/
---
