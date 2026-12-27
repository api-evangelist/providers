---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Form-encoded REST API for phone verification and OTP: issue a session token, normalize a phone number, send a pincode over SMS or voice, and verify the user-entered code. Responses carry status plus p'
  name: RingCaptcha Verification API
  slug: ringcaptcha-verification-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://ringcaptcha.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://my.ringcaptcha.com/docs/web
- group: docs
  title: ''
  type: Documentation
  url: https://my.ringcaptcha.com/docs/web
- group: docs
  title: ''
  type: APIReference
  url: https://ringcaptcha.notion.site/Dev-Docs-e2af75c9765349848ad53c8601a8217f
- group: company
  title: ''
  type: Blog
  url: https://blog.ringcaptcha.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ringcaptcha
- group: commercial
  title: ''
  type: Pricing
  url: https://ringcaptcha.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://my.ringcaptcha.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:hello@ringcaptcha.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ringcaptcha.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ringcaptcha.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/thrivecom/authentication/thrivecom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thrivecom-authentication.yml
- group: design
  href: https://artifacts.apis.io/thrivecom/errors/thrivecom-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/thrivecom-error-codes.yml
- group: design
  href: https://artifacts.apis.io/thrivecom/conventions/thrivecom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thrivecom-conventions.yml
- group: build
  href: https://artifacts.apis.io/thrivecom/packages/thrivecom-packages.yml
  title: ''
  type: Packages
  url: packages/thrivecom-packages.yml
- group: build
  href: https://artifacts.apis.io/thrivecom/packages/thrivecom-packages.yml
  title: ''
  type: SDKs
  url: packages/thrivecom-packages.yml
- group: agent
  href: https://artifacts.apis.io/thrivecom/mcp/thrivecom-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/thrivecom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thrivecom/llms/thrivecom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thrivecom-llms.txt
- group: agent
  href: https://artifacts.apis.io/thrivecom/well-known/thrivecom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thrivecom-well-known.yml
- group: auth
  href: https://artifacts.apis.io/thrivecom/security/thrivecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrivecom-domain-security.yml
- group: design
  href: https://artifacts.apis.io/thrivecom/data-model/thrivecom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thrivecom-data-model.yml
- group: design
  href: https://artifacts.apis.io/thrivecom/conformance/thrivecom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thrivecom-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ringcaptcha.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/thrivecom/terms/thrivecom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thrivecom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thrivecom/eligibility/thrivecom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thrivecom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thrivecom/ai-preferences/thrivecom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thrivecom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thrivecom/data-license/thrivecom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thrivecom-data-license.yml
created: '2026-07-17'
description: RingCaptcha, operated by ThriveCom, is a phone-verification and two-factor authentication (2FA) platform that helps businesses confirm real users and block fraud. It delivers one-time passcodes over SMS, voice, WhatsApp and missed-call (Blink) verification, normalizes and validates phone numbers to E.164, and returns fraud, carrier and device metadata to filter fake signups, bots and spam leads. Developers integrate through a simple form-encoded REST API at api.ringcaptcha.com, authenticated with per-application api_key, secret_key and app_key credentials, plus official client SDKs for Node.js, Python, PHP, Ruby, C#, Android, iOS and WordPress. RingCaptcha was surfaced as a 500 Global portfolio company and profiled through the API Evangelist enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thrivecom.png
layout: provider
modified: '2026-07-21'
name: RingCaptcha (ThriveCom)
nav: Providers
network: true
overview: 'RingCaptcha (ThriveCom) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Two-Factor Authentication, Phone Verification, One-Time Passcode, and SMS.


  RingCaptcha (ThriveCom)''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, support, authentication, and 20 more developer resources.'
random_paper: 17
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    base: 29.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.21
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 50.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 29.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thrivecom/thrivecom-2026-09-02T163635.png
security:
- kind: authentication
  name: RingCaptcha (ThriveCom) Authentication
  slug: thrivecom-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: RingCaptcha (ThriveCom) Domain Security
  slug: thrivecom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thrivecom
tags:
- Company
- Two-Factor Authentication
- Phone Verification
- One-Time Passcode
- SMS
- Voice
- Fraud Prevention
- Identity Verification
- Authentication
website: https://ringcaptcha.com
---
