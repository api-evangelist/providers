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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: wss://api.sanaslt.com/v3/stream
  baseurl_source: declared
  description: 'Real-time speech-to-speech translation over a single persistent WebSocket connection, supporting consecutive and simultaneous modes. Authenticated with a JWT bearer token or API key passed as a query '
  name: Sanas Stream API
  slug: sanas-stream-api
- description: Server-side C++17 and Python SDK for real-time speech enhancement, accent translation, and language translation. Applications initialize the SDK with an API key, create an audio processor for a chosen
  name: Sanas Speech AI SDK
  slug: sanas-speech-ai-sdk
artifact_total: 9
asyncapis:
- description: 'Real-time speech-to-speech translation over a single persistent WebSocket connection. Supports consecutive and simultaneous modes. Modeled by API Evangelist from the published Sanas WebSocket API and '
  name: Sanas Stream API
  slug: sanas-stream-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/sanas/plans/sanas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sanas-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://sanas.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sanas.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sanas.ai
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sanas.ai/API-Reference/Overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sanas.ai/Docs/Getting-Started/Quick-Start
- group: company
  title: ''
  type: Blog
  url: https://sanas.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://support.sanas.ai/support/home
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.sanas.ai/Docs/Resources/Pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.sanas.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sanas.ai/legal-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sanas.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sanas.ai
- group: auth
  title: ''
  type: Compliance
  url: https://developer.sanas.ai/Docs/Enterprise/Compliance-and-Data-Residency
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.sanas.ai/Docs/Resources/Changelog
- group: agent
  href: https://artifacts.apis.io/sanas/llms/sanas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sanas-llms.txt
- group: build
  href: https://artifacts.apis.io/sanas/packages/sanas-packages.yml
  title: ''
  type: Packages
  url: packages/sanas-packages.yml
- group: build
  href: https://artifacts.apis.io/sanas/packages/sanas-packages.yml
  title: ''
  type: SDKs
  url: packages/sanas-packages.yml
- group: auth
  href: https://artifacts.apis.io/sanas/authentication/sanas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sanas-authentication.yml
- group: design
  href: https://artifacts.apis.io/sanas/conventions/sanas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sanas-conventions.yml
- group: design
  href: https://artifacts.apis.io/sanas/conformance/sanas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sanas-conformance.yml
- group: design
  href: https://artifacts.apis.io/sanas/lifecycle/sanas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sanas-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sanas/lifecycle/sanas-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sanas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sanas/errors/sanas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sanas-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/sanas/changelog/sanas-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/sanas-changelog.yml
- group: docs
  href: https://artifacts.apis.io/sanas/asyncapi/sanas-stream-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sanas-stream-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/sanas/security/sanas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanas-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sanas/terms/sanas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sanas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sanas/privacy/sanas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sanas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sanas/compliance/sanas-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sanas-compliance.yml
- group: other
  href: https://artifacts.apis.io/sanas/eligibility/sanas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sanas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sanas/ai-preferences/sanas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sanas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sanas/data-license/sanas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sanas-data-license.yml
created: '2026-07-17'
description: Sanas is a real-time speech AI platform that removes communication barriers through accent translation, language translation, speech enhancement, and speech intelligence. Its developer platform exposes these capabilities as a server-side SDK (C++17 and Python) plus a persistent WebSocket Stream API for real-time speech-to-speech translation, letting teams add real-time speech processing to voice-agent and contact-center pipelines they already run. Models are billed per minute and run on Sanas Cloud or self-hosted infrastructure, serving healthcare, financial services, retail, travel, and telecommunications customers.
finops:
- has_sources: true
  method: derived
  name: Sanas Finops
  primary_unit: minute
  service_category: ''
  slug: sanas-finops
  template: false
image: https://www.sanas.ai/static-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.sanas.ai over HTTP; 3 tools listed.
  name: Sanas MCP Server
  slug: sanas
modified: '2026-07-21'
name: Sanas
nav: Providers
network: true
overview: 'Sanas is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Stream API, and 1 more. Tagged areas include Company, Speech AI, Voice AI, Accent Translation, and Language Translation.


  The Sanas catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Sanas'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Sanas Plans Pricing
  plan_count: 4
  slug: sanas-plans-pricing
random_paper: 14
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 17.9
      score: 24.4
      weight: 0.15
    base: 53.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.1
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 42.7
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 54.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sanas/sanas-2026-08-17T081721.png
security:
- kind: authentication
  name: Sanas Authentication
  slug: sanas-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Sanas Domain Security
  slug: sanas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sanas Trust Center
  slug: sanas-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, HIPAA, GDPR, PCI DSS, CCPA
slug: sanas
tags:
- Company
- Speech AI
- Voice AI
- Accent Translation
- Language Translation
- Speech Enhancement
- Real-Time Audio
- SDK
- WebSocket
- Contact Center
- Real-Time
website: https://sanas.ai
---
