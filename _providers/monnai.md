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
- description: 'Real-time consumer-insights and decisioning API. Accepts consumer identifiers (phone, email, device, name, address) and returns enriched, AI-ready insights used for onboarding/KYC-AML, fraud and risk '
  name: Monnai Insights API
  slug: monnai-insights-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://monnai.com
- group: start
  title: ''
  type: Portal
  url: https://dev.monnai.com
- group: start
  title: ''
  type: SignUp
  url: https://www.monnai.com/get-started
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monnai/
- group: auth
  href: https://artifacts.apis.io/monnai/authentication/monnai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monnai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/monnai/security/monnai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monnai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/monnai/conformance/monnai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monnai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monnai/well-known/monnai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monnai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/monnai/llms/monnai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monnai-llms.txt
created: '2026-07-17'
description: Monnai is a global consumer-insights infrastructure company that delivers real-time, AI-ready data for decisioning across the entire customer lifecycle. Its Insights API unifies fragmented identity, device, phone, email, and behavioral signals from a proprietary data consortium into clean, contextual 360-degree profiles, enabling financial institutions, fintechs, ecommerce, and marketplaces to power acquisition, onboarding (KYC/AML), risk assessment and fraud detection, credit decisioning, and collections. Monnai provides localized coverage across 190+ countries with a privacy-first, encryption-backed approach. The API is secured with OAuth 2.0. Monnai is backed by 500 Global.
image: https://cdn.prod.website-files.com/675348f1c32d2b2d94ca4ff7/6779efb03e354eaf71050a44_apple-touch-icon%20(1).webp
layout: provider
modified: '2026-07-20'
name: Monnai
nav: Providers
network: true
overview: 'Monnai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Insights, Fintech, Financial Services, and Fraud Prevention.


  Monnai''s developer surface includes developer portal, signup flow, authentication, and 6 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 15.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monnai/monnai-2026-08-07T184208.png
security:
- kind: authentication
  name: Monnai Authentication
  slug: monnai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Monnai Domain Security
  slug: monnai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monnai
tags:
- Company
- Consumer Insights
- Fintech
- Financial Services
- Fraud Prevention
- Identity Verification
- KYC
- AML
- Credit Decisioning
- Risk Assessment
- Collection
- Emerging Markets
- Decisioning
- OAuth
- Authentication
website: https://monnai.com
---
