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
  - '{''url'': ''https://testfairy.com'', ''status'': 301, ''note'': ''declared website redirects to https://saucelabs.com/products/testfairy-sauce-labs — a different registrable domain (testfairy.com -> saucelabs.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing TestFairy projects, builds, testers, tester groups, sites, webhooks, permissions, feedback, and audit trails. Authenticated with HTTP Basic (email:api-key) or OIDC bearer tokens.
  name: TestFairy REST API
  slug: testfairy-rest-api
artifact_total: 8
asyncapis:
- description: ''
  name: Testfairy Webhooks Asyncapi
  slug: testfairy-webhooks-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/testfairy/plans/testfairy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testfairy-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://saucelabs.com/resources/blog
- group: company
  title: ''
  type: Website
  url: https://testfairy.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.saucelabs.com/testfairy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saucelabs.com/testfairy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.saucelabs.com/testfairy/api-reference/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.saucelabs.com/testfairy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/testfairy
- group: start
  title: ''
  type: SignUp
  url: https://app.testfairy.com/login
- group: start
  title: ''
  type: Login
  url: https://app.testfairy.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://saucelabs.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saucelabs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saucelabs.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.saucelabs.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.saucelabs.com/
- group: auth
  href: https://artifacts.apis.io/testfairy/authentication/testfairy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testfairy-authentication.yml
- group: build
  href: https://artifacts.apis.io/testfairy/packages/testfairy-packages.yml
  title: ''
  type: Packages
  url: packages/testfairy-packages.yml
- group: build
  href: https://artifacts.apis.io/testfairy/packages/testfairy-packages.yml
  title: ''
  type: SDKs
  url: packages/testfairy-packages.yml
- group: build
  href: https://artifacts.apis.io/testfairy/cli/testfairy-cli.yml
  title: ''
  type: CLI
  url: cli/testfairy-cli.yml
- group: agent
  href: https://artifacts.apis.io/testfairy/mcp/testfairy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/testfairy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/testfairy/llms/testfairy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/testfairy-llms.txt
- group: design
  href: https://artifacts.apis.io/testfairy/conventions/testfairy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/testfairy-conventions.yml
- group: design
  href: https://artifacts.apis.io/testfairy/lifecycle/testfairy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/testfairy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/testfairy/lifecycle/testfairy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/testfairy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/testfairy/changelog/testfairy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/testfairy-changelog.yml
- group: design
  href: https://artifacts.apis.io/testfairy/errors/testfairy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/testfairy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/testfairy/conformance/testfairy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/testfairy-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.saucelabs.com/
- group: auth
  href: https://artifacts.apis.io/testfairy/security/testfairy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/testfairy-trust-center.yml
- group: design
  href: https://artifacts.apis.io/testfairy/data-model/testfairy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/testfairy-data-model.yml
- group: design
  href: https://artifacts.apis.io/testfairy/asyncapi/testfairy-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/testfairy-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/testfairy/asyncapi/testfairy-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/testfairy-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/testfairy/well-known/testfairy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/testfairy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/testfairy/security/testfairy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testfairy-domain-security.yml
- group: other
  href: https://artifacts.apis.io/testfairy/compliance/testfairy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/testfairy-compliance.yml
created: '2026-07-17'
description: TestFairy is a mobile app testing and distribution platform, now part of Sauce Labs, that lets teams upload iOS and Android builds, distribute them to beta testers, and record video sessions of testers using the app alongside device logs, crash reports, and CPU/memory/network telemetry for debugging. It exposes a REST API for managing projects, builds, testers, tester groups, sites, webhooks, and audit trails, plus a separate Upload API for pushing APK/AAB/IPA packages and symbol files from CI. Native SDKs (iOS, Android) and cross-platform wrappers (React Native, Flutter, Cordova, Unity, Xamarin, NativeScript) instrument apps, and command-line uploaders integrate with Jenkins, fastlane, Travis, and CircleCI. Authentication is HTTP Basic (email + API key) or OIDC bearer tokens.
finops:
- has_sources: true
  method: derived
  name: TestFairy Finops
  primary_unit: month, billed annually
  service_category: ''
  slug: testfairy-finops
  template: false
image: https://raw.githubusercontent.com/api-evangelist/testfairy/main/testfairy.png
layout: provider
modified: '2026-10-06'
name: TestFairy
nav: Providers
network: true
overview: 'TestFairy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Testing, App Distribution, and Beta Testing.


  The TestFairy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TestFairy''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, support, and 28 more developer resources.'
plans:
- name: TestFairy Plans Pricing
  plan_count: 7
  slug: testfairy-plans-pricing
- name: TestFairy Price Estimates
  plan_count: 0
  slug: testfairy-price-estimates
random_paper: 27
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 56.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 58.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/testfairy/testfairy-2026-08-17T082325.png
security:
- kind: authentication
  name: TestFairy Authentication
  slug: testfairy-authentication
  summary_line: http/bearer/apiKey · 3 schemes
- kind: domain-security
  name: TestFairy Domain Security
  slug: testfairy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TestFairy Trust Center
  slug: testfairy-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 42001, GDPR, CCPA, CSA, FSQS (EMEA financial services)
slug: testfairy
tags:
- Company
- Mobile
- Testing
- App Distribution
- Beta Testing
- Quality Assurance
- Developer Tools
- Session Recording
- Crash Reporting
- DevOps
website: https://testfairy.com
---
