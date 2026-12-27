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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Fideo''s real-time REST API for identity verification, fraud risk scoring, and identity intelligence. Two endpoints share a common multi-field request schema: POST /verify runs a comprehensive suite of'
  name: Fideo Verify & Signals API
  slug: fideo-verify-signals-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fideo.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fideo.ai/blog/feed/
- group: auth
  href: https://artifacts.apis.io/fideo/security/fideo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fideo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fideo.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fideo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fideo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fideo.ai/docs/verify
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fideo.ai/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.fideo.ai/tryverify/
- group: operate
  title: ''
  type: Support
  url: https://www.fideo.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.fideo.ai/resources/
- group: agent
  href: https://artifacts.apis.io/fideo/llms/fideo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fideo-llms.txt
- group: operate
  href: https://artifacts.apis.io/fideo/changelog/fideo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fideo-changelog.yml
- group: design
  href: https://artifacts.apis.io/fideo/lifecycle/fideo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fideo-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fideo/authentication/fideo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fideo-authentication.yml
- group: design
  href: https://artifacts.apis.io/fideo/conformance/fideo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fideo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fideo/conformance/fideo-conformance.yml
  title: ''
  type: Compliance
  url: conformance/fideo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fideo/well-known/fideo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fideo-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fideo.ai/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fideo.ai/privacy/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fideointelligence
- group: commercial
  href: https://artifacts.apis.io/fideo/terms/fideo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fideo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fideo/privacy/fideo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fideo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fideo/eligibility/fideo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fideo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fideo/ai-preferences/fideo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fideo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fideo/data-license/fideo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fideo-data-license.yml
created: '2026-07-17'
description: Fideo Intelligence is a Denver-based identity intelligence and fraud-prevention platform, spun out of FullContact in 2024 and backed by Foundry Group, Baird Capital, and Blue Note Ventures. Fideo turns fragmented personal identifiers — email, phone, SSN, name, postal address, IP address, and social handles — into real-time fraud and identity-verification signals drawn from an identity graph spanning billions of identities. Its two products, Verify (a single-call, real-time identity-verification and risk-scoring API that runs dozens of checks across breach, sanctions/watchlist, email, phone, location, device, and synthetic-identity dimensions) and Signals (modular identity-intelligence bundles that enrich existing fraud models), serve banks, credit unions, neobanks, fintechs, payments companies, and financial-crime and compliance teams for KYC, AML, onboarding, account-takeover, and payment-fraud use cases. The REST API is served at https://api.fideo.ai with bearer API-key authentication
  and JSON payloads, and is documented on a ReadMe developer hub.
image: https://www.fideo.ai/wp-content/uploads/2024/10/preview-thumb-fideo-1200px.png
layout: provider
modified: '2026-10-06'
name: Fideo
nav: Providers
network: true
overview: 'Fideo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Identity Verification, Fraud Prevention, and Identity Intelligence.


  Fideo''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, changelog, and 19 more developer resources.'
random_paper: 39
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fideo/fideo-2026-07-25T214416.png
security:
- kind: authentication
  name: Fideo Authentication
  slug: fideo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fideo Domain Security
  slug: fideo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fideo
tags:
- Company
- Artificial Intelligence
- Identity Verification
- Fraud Prevention
- Identity Intelligence
- KYC
- AML
- Financial Crime
- Compliance
- Fintech
- Sanctions Screening
- Risk Scoring
website: https://www.fideo.ai
---
