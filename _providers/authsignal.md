---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: Authsignal Agentic Access
  operation_count: 26
  slug: authsignal-agentic-access
  summary_line: 26 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Server-to-server REST API used to track user actions, evaluate the rules engine, mint short-lived URLs for the pre-built authentication UI, issue client tokens, validate challenge results, and manage '
  name: Authsignal Server API
  slug: server-api
- description: Browser / device-facing REST API for fully custom authentication UIs. Supports passkeys, authenticator apps, SMS / WhatsApp OTP, email OTP, magic links, and push challenges. Authenticated with short-l
  name: Authsignal Client API
  slug: client-api
- description: 'REST API for tenant-level configuration: actions and rules, theme and branding, and other tenant settings. Authenticated with a separate management API key.'
  name: Authsignal Management API
  slug: management-api
- description: Outbound webhooks delivering authentication and enrollment events, enabling downstream systems to react to user lifecycle changes and challenge outcomes.
  name: Authsignal Webhooks
  slug: webhooks
- description: Official server-side SDK for Node.js / TypeScript wrapping the Server API.
  name: Authsignal Node.js SDK
  slug: sdk-node
- description: Official server-side Python SDK for the Authsignal Server API.
  name: Authsignal Python SDK
  slug: sdk-python
- description: Official Java / Kotlin SDK for the Authsignal Server API.
  name: Authsignal Java SDK
  slug: sdk-java
- description: Official C# / .NET SDK for the Authsignal Server API.
  name: Authsignal .NET SDK
  slug: sdk-dotnet
- description: Official Ruby SDK for the Authsignal Server API.
  name: Authsignal Ruby SDK
  slug: sdk-ruby
- description: Official PHP SDK for the Authsignal Server API.
  name: Authsignal PHP SDK
  slug: sdk-php
- description: Official Go SDK for the Authsignal Server API.
  name: Authsignal Go SDK
  slug: sdk-go
- description: JavaScript / TypeScript browser SDK wrapping the Client API and WebAuthn / passkey ceremonies for web applications.
  name: Authsignal Browser SDK
  slug: sdk-browser
- description: Native iOS (Swift) SDK for passkeys, push, and OTP challenges in iOS applications.
  name: Authsignal iOS SDK
  slug: sdk-ios
- description: Native Android (Kotlin) SDK for passkeys, push, and OTP challenges in Android applications.
  name: Authsignal Android SDK
  slug: sdk-android
- description: React Native wrapper around the iOS and Android SDKs.
  name: Authsignal React Native SDK
  slug: sdk-react-native
- description: Flutter (Dart) SDK wrapping the iOS and Android native SDKs.
  name: Authsignal Flutter SDK
  slug: sdk-flutter
- baseURL: https://api.authsignal.com
  baseurl_source: declared
  description: The Actions API from Authsignal — 3 operation(s) for actions.
  name: Authsignal Actions API
  slug: authsignal-actions-api
- baseURL: https://api.authsignal.com
  baseurl_source: declared
  description: The Authenticators API from Authsignal — 4 operation(s) for authenticators.
  name: Authsignal Authenticators API
  slug: authsignal-authenticators-api
- baseURL: https://api.authsignal.com
  baseurl_source: declared
  description: The Challenges API from Authsignal — 5 operation(s) for challenges.
  name: Authsignal Challenges API
  slug: authsignal-challenges-api
- baseURL: https://api.authsignal.com
  baseurl_source: declared
  description: The Devices API from Authsignal — 3 operation(s) for devices.
  name: Authsignal Devices API
  slug: authsignal-devices-api
- baseURL: https://api.authsignal.com
  baseurl_source: declared
  description: The Sessions API from Authsignal — 5 operation(s) for sessions.
  name: Authsignal Sessions API
  slug: authsignal-sessions-api
- baseURL: https://api.authsignal.com
  baseurl_source: declared
  description: The Users API from Authsignal — 2 operation(s) for users.
  name: Authsignal Users API
  slug: authsignal-users-api
artifact_total: 36
collections:
- collection_type: open
  name: Authsignal Server Actions API
  slug: open-authsignal-actions-api
- collection_type: open
  name: Authsignal Server Actions Authenticators API
  slug: open-authsignal-authenticators-api
- collection_type: open
  name: Authsignal Server Actions Challenges API
  slug: open-authsignal-challenges-api
- collection_type: open
  name: Authsignal Server Actions Devices API
  slug: open-authsignal-devices-api
- collection_type: open
  name: Authsignal Server Actions Sessions API
  slug: open-authsignal-sessions-api
- collection_type: open
  name: Authsignal Server Actions Users API
  slug: open-authsignal-users-api
- collection_type: open
  name: Authsignal Server API
  slug: open-authsignal
common:
- group: commercial
  href: https://artifacts.apis.io/authsignal/plans/authsignal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authsignal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/authsignal/rate-limits/authsignal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/authsignal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/authsignal/finops/authsignal-finops.yml
  title: ''
  type: FinOps
  url: finops/authsignal-finops.yml
- group: other
  href: https://artifacts.apis.io/authsignal/capabilities/authsignal-capability-edges.yml
  title: Authsignal Business Capability Map
  type: CapabilityMap
  url: capabilities/authsignal-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/authsignal/authsignal-node/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/authsignal/authsignal-node/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/authsignal/authsignal-node/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/authsignal/agentic-access/authsignal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authsignal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/authsignal/security/authsignal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authsignal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/authsignal/authentication/authsignal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authsignal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.authsignal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.authsignal.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/authsignal
- group: operate
  title: ''
  type: Status
  url: https://status.authsignal.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.authsignal.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.authsignal.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/authsignal
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.authsignal.com/llms.txt
created: '2026-05-23'
description: Authsignal is a passwordless, step-up, and risk-based authentication platform. The product wraps passkeys, authenticator apps (TOTP), SMS and WhatsApp OTP, email OTP and magic links, push notifications, biometrics (face / palm), and ID verification behind a unified Server API, Client API, and Management API. A no-code rules engine routes high-risk events through step-up challenges, and audit / observability surfaces every authentication attempt. Authsignal slots in front of existing identity providers (Cognito, Auth0, Azure AD B2C, Keycloak, IdentityServer, NextAuth.js) or works standalone.
finops:
- has_sources: false
  method: generated
  name: Authsignal Finops
  primary_unit: ''
  service_category: API
  slug: authsignal-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/authsignal.png
layout: provider
modified: '2026-05-23'
name: Authsignal
nav: Providers
network: true
overview: 'Authsignal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Actions API, Authenticators API, Challenges API, and 19 more. Tagged areas include Authentication, Passkeys, MFA, Step-Up, and Passwordless.


  The Authsignal catalog on APIs.io includes 1 Spectral governance ruleset.


  Authsignal''s developer surface includes authentication, documentation, GitHub presence, status page, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Authsignal Plans Pricing
  plan_count: 1
  slug: authsignal-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Authsignal Rate Limits
  slug: authsignal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Authsignal API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: authsignal-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 17.9
      score: 6.4
      weight: 0.15
    - against: base
      contribution: -0.82
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.92
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 53.1
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 25.0
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authsignal/authsignal-2026-06-20T172610.png
security:
- kind: authentication
  name: Authsignal Authentication
  slug: authsignal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Authsignal Domain Security
  slug: authsignal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: authsignal
tags:
- Authentication
- Passkeys
- MFA
- Step-Up
- Passwordless
- Risk Management
- Biometrics
- Identity Verification
website: https://www.authsignal.com/
---
