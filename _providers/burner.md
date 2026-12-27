---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OAuth 2.0 REST API for programmatic access to Burner line management, messaging (SMS/MMS) and configuration, plus a webhook system for real-time event notifications. Requests use `Authorization: Beare'
  name: Burner API
  slug: burner-api
artifact_total: 4
asyncapis:
- description: ''
  name: Burner Webhooks
  slug: burner-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.burnerapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/adhoclabs/burner-app-starter-kit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adhoclabs
- group: company
  title: ''
  type: Blog
  url: https://www.burnerapp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.burnerapp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.burnerapp.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.burnerapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.burnerapp.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adhoclabs.co/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.burnerapp.com/
- group: agent
  href: https://artifacts.apis.io/burner/llms/burner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/burner-llms.txt
- group: build
  href: https://artifacts.apis.io/burner/packages/burner-packages.yml
  title: ''
  type: Packages
  url: packages/burner-packages.yml
- group: build
  href: https://artifacts.apis.io/burner/packages/burner-packages.yml
  title: ''
  type: SDKs
  url: packages/burner-packages.yml
- group: auth
  href: https://artifacts.apis.io/burner/authentication/burner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/burner-authentication.yml
- group: design
  href: https://artifacts.apis.io/burner/conventions/burner-conventions.yml
  title: ''
  type: Conventions
  url: conventions/burner-conventions.yml
- group: design
  href: https://artifacts.apis.io/burner/conformance/burner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/burner-conformance.yml
- group: design
  href: https://artifacts.apis.io/burner/lifecycle/burner-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/burner-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/burner/asyncapi/burner-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/burner-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/burner/mcp/burner-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/burner-mcp.yml
- group: auth
  href: https://artifacts.apis.io/burner/security/burner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burner-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/burner/terms/burner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/burner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/burner/privacy/burner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/burner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/burner/eligibility/burner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/burner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/burner/ai-preferences/burner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/burner-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/burner/data-license/burner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/burner-data-license.yml
created: '2026-07-17'
description: Burner is the original second-phone-number app from Ad Hoc Labs (founded 2012, Los Angeles), letting people create multiple temporary or permanent phone numbers on a single iOS or Android device for privacy, communication management, and boundary-setting. Burner supports voice calls, SMS and MMS over VoIP/PSTN, with spam blocking, voicemail transcription, auto-reply and multi-line management. For developers, Burner exposes an OAuth 2.0 REST API (api.burnerapp.com) for programmatic line management and messaging, a webhook system for real-time event notifications, and the open-source Burner App Starter Kit (BASK) for building Burner-integrated apps and bots such as Hostbot and Ghostbot.
image: https://cdn.prod.website-files.com/61a66db931b63404b86e2ae5/61c08c40a49820520cc24482_OpenGraph.jpg
layout: provider
modified: '2026-07-18'
name: Burner
nav: Providers
network: true
overview: 'Burner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Phone Numbers, SMS, MMS, and Voice.


  The Burner catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Burner''s developer surface includes documentation, engineering blog, pricing, support, authentication, and 20 more developer resources.'
random_paper: 14
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 39.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 39.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/burner/burner-2026-07-25T204111.png
security:
- kind: authentication
  name: Burner Authentication
  slug: burner-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Burner Domain Security
  slug: burner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: burner
tags:
- Company
- Phone Numbers
- SMS
- MMS
- Voice
- Messaging
- Telephony
- Privacy
- Communications
- Second Phone Number
- OAuth
- Webhook
- Authentication
website: https://www.burnerapp.com
---
