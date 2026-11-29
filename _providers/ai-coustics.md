---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Real-time speech-enhancement SDK (Quail, Rook, Quail VAD, Quail Voice Focus, Tyto) with a JWT token-minting API for client authentication. Delivered as native language bindings.
  name: ai-coustics SDK
  slug: ai-coustics-sdk
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/ai-coustics/plans/ai-coustics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-coustics-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://ai-coustics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ai-coustics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ai-coustics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ai-coustics.com/reference/sdk/models
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ai-coustics.com/models/get-started/sdk-quickstart
- group: company
  title: ''
  type: Blog
  url: https://ai-coustics.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ai-coustics
- group: commercial
  title: ''
  type: Pricing
  url: https://ai-coustics.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://developers.ai-coustics.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-coustics.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-coustics.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ai-coustics.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ai-coustics.com/models/older-models/deprecated-models
- group: operate
  href: https://artifacts.apis.io/ai-coustics/changelog/ai-coustics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ai-coustics-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ai-coustics/authentication/ai-coustics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ai-coustics-authentication.yml
- group: build
  href: https://artifacts.apis.io/ai-coustics/packages/ai-coustics-packages.yml
  title: ''
  type: Packages
  url: packages/ai-coustics-packages.yml
- group: build
  href: https://artifacts.apis.io/ai-coustics/packages/ai-coustics-packages.yml
  title: ''
  type: SDKs
  url: packages/ai-coustics-packages.yml
- group: agent
  href: https://artifacts.apis.io/ai-coustics/llms/ai-coustics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-coustics-llms.txt
- group: design
  href: https://artifacts.apis.io/ai-coustics/lifecycle/ai-coustics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ai-coustics-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/ai-coustics/sandbox/ai-coustics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ai-coustics-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ai-coustics/conventions/ai-coustics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ai-coustics-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ai-coustics/security/ai-coustics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-coustics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ai-coustics/terms/ai-coustics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-coustics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-coustics/privacy/ai-coustics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-coustics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-coustics/eligibility/ai-coustics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-coustics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-coustics/ai-preferences/ai-coustics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-coustics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ai-coustics/data-license/ai-coustics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-coustics-data-license.yml
created: '2026-07-17'
description: ai-coustics is a Berlin-based audio-intelligence company providing a real-time speech-enhancement SDK for Voice AI systems. Its Quail, Rook, Quail VAD, Quail Voice Focus, and Tyto models remove background noise, isolate the primary speaker, detect voice activity, and score audio risk to make automatic speech recognition (ASR) more accurate and voice-activity detection steadier in the real world. The SDK runs on the proprietary AirTen CPU-first inference runtime (no GPU, no ONNX dependency) with sub-30ms latency, and ships official bindings for Python, Rust, Node.js, C, C++, and WebAssembly, plus LiveKit and Pipecat integrations. Authentication uses self-service license keys or short-lived JWTs; a legacy REST API was sunset in favor of the SDK. Backed by Partech.
finops:
- has_sources: true
  method: derived
  name: ai-coustics Finops
  primary_unit: subscription
  service_category: ''
  slug: ai-coustics-finops
  template: false
image: https://framerusercontent.com/images/1bJnBz9PHkEocX9YfiBn69WgGao.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.ai-coustics.com over HTTP; 3 tools listed.
  name: ai-coustics MCP Server
  slug: ai-coustics
modified: '2026-07-18'
name: ai-coustics
nav: Providers
network: true
overview: 'ai-coustics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Audio, Speech Enhancement, and Voice AI.


  ai-coustics'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 21 more developer resources.'
plans:
- name: ai-coustics Plans Pricing
  plan_count: 4
  slug: ai-coustics-plans-pricing
- name: ai-coustics Price Estimates
  plan_count: 0
  slug: ai-coustics-price-estimates
random_paper: 6
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 17.9
      score: 12.7
      weight: 0.15
    base: 42.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 41.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-coustics/ai-coustics-2026-07-25T195338.png
security:
- kind: authentication
  name: ai-coustics Authentication
  slug: ai-coustics-authentication
  summary_line: licenseKey/jwt/http-basic · 3 schemes
- kind: domain-security
  name: ai-coustics Domain Security
  slug: ai-coustics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ai-coustics
tags:
- Company
- Artificial Intelligence
- Audio
- Speech Enhancement
- Voice AI
- Speech Recognition
- SDK
- Real-Time
- Machine Learning
website: https://ai-coustics.com/
---
