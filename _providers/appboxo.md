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
  - sandbox
  - '{''url'': ''https://appboxo.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.boxo.io/ — a different registrable domain (appboxo.com -> boxo.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: documented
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Appboxo Webhooks
  slug: appboxo-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/appboxo/security/appboxo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appboxo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appboxo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.boxo.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.boxo.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.boxo.io/MiniApp%20API%20Reference/APIReference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.boxo.io/host-apps/GettingStarted
- group: company
  title: ''
  type: Blog
  url: https://www.boxo.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Appboxo
- group: operate
  title: ''
  type: Support
  url: https://www.boxo.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.boxo.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boxo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boxo.io/privacy
- group: build
  href: https://artifacts.apis.io/appboxo/packages/appboxo-packages.yml
  title: ''
  type: Packages
  url: packages/appboxo-packages.yml
- group: build
  href: https://artifacts.apis.io/appboxo/packages/appboxo-packages.yml
  title: ''
  type: SDKs
  url: packages/appboxo-packages.yml
- group: agent
  href: https://artifacts.apis.io/appboxo/llms/appboxo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appboxo-llms.txt
- group: design
  href: https://artifacts.apis.io/appboxo/errors/appboxo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/appboxo-error-codes.yml
- group: auth
  href: https://artifacts.apis.io/appboxo/authentication/appboxo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appboxo-authentication.yml
- group: design
  href: https://artifacts.apis.io/appboxo/conventions/appboxo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appboxo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/appboxo/changelog/appboxo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appboxo-changelog.yml
- group: design
  href: https://artifacts.apis.io/appboxo/components/appboxo-components.yml
  title: ''
  type: Components
  url: components/appboxo-components.yml
- group: design
  href: https://artifacts.apis.io/appboxo/asyncapi/appboxo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/appboxo-webhooks.yml
- group: start
  href: https://artifacts.apis.io/appboxo/sandbox/appboxo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/appboxo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/appboxo/data-model/appboxo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appboxo-data-model.yml
- group: design
  href: https://artifacts.apis.io/appboxo/lifecycle/appboxo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appboxo-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/appboxo/terms/appboxo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appboxo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appboxo/privacy/appboxo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appboxo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appboxo/eligibility/appboxo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appboxo-eligibility.yml
created: '2026-07-17'
description: Appboxo (Boxo) is a superapp / miniapp platform that lets any mobile app embed third-party services as native-feeling miniapps through a single integration. It ships host-app SDKs for iOS, Android, Flutter, React Native, Expo and Capacitor plus a web JavaScript SDK bridge that exposes native UI (tab bar, navigation bar, action sheets, QR reader, maps) and device capabilities to web miniapps. The Boxo Platform provides server-to-server integrations — Boxo Connect (SSO / user authorization), Boxo Payments (in-app order payments with host-app callbacks), custom events, and configurable request signaturing (RSA2 / HMAC / ECDSA) — so a host app can launch new services (eSIM, marketplace, remittance, insurance, travel, loyalty) far faster than building them in-house. Appboxo is a portfolio company of 500 Global.
image: https://framerusercontent.com/assets/LHGWxAyjSr0ojCUUO5aqzWZOASs.png
layout: provider
modified: '2026-07-17'
name: Appboxo
nav: Providers
network: true
overview: 'Appboxo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Super App, Mini Apps, Mobile SDK, and Embedded Finance.


  The Appboxo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Appboxo''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 20 more developer resources.'
random_paper: 1
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 36.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.5
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 35.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appboxo/appboxo-2026-07-25T200739.png
security:
- kind: authentication
  name: Appboxo Authentication
  slug: appboxo-authentication
  summary_line: http-basic/bearer-token/oauth2-sso/request-signing · 6 schemes
- kind: domain-security
  name: Appboxo Domain Security
  slug: appboxo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appboxo
tags:
- Company
- Super App
- Mini Apps
- Mobile SDK
- Embedded Finance
- Payments
- SSO
- App Platform
- eSIM
- Developer Tools
website: https://appboxo.com
---
