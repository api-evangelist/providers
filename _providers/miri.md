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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Server-side Miri API (API-key authenticated) plus the React Native Component SDK for embedding Miri's chat, goal-tracking, measurement, and admin surfaces, with configurable webhooks. Currently in alp
  name: Miri API
  slug: miri-api
artifact_total: 4
asyncapis:
- description: ''
  name: Miri Webhooks
  slug: miri-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/miri/security/miri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miri.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.miri.ai/developer/docs/alpha/main
- group: docs
  title: ''
  type: Documentation
  url: https://www.miri.ai/developer/docs/alpha/main
- group: start
  title: ''
  type: Portal
  url: https://miri.health
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.miri.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.miri.ai/terms
- group: operate
  title: ''
  type: Support
  url: mailto:support@miri.ai
- group: auth
  href: https://artifacts.apis.io/miri/authentication/miri-authentication.yml
  title: ''
  type: Authentication
  url: authentication/miri-authentication.yml
- group: design
  href: https://artifacts.apis.io/miri/asyncapi/miri-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/miri-webhooks.yml
- group: build
  href: https://artifacts.apis.io/miri/packages/miri-packages.yml
  title: ''
  type: Packages
  url: packages/miri-packages.yml
- group: build
  href: https://artifacts.apis.io/miri/packages/miri-packages.yml
  title: ''
  type: SDKs
  url: packages/miri-packages.yml
- group: design
  href: https://artifacts.apis.io/miri/components/miri-components.yml
  title: ''
  type: Components
  url: components/miri-components.yml
- group: design
  href: https://artifacts.apis.io/miri/conventions/miri-conventions.yml
  title: ''
  type: Conventions
  url: conventions/miri-conventions.yml
- group: agent
  href: https://artifacts.apis.io/miri/llms/miri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/miri-llms.txt
- group: commercial
  href: https://artifacts.apis.io/miri/terms/miri-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/miri-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/miri/privacy/miri-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/miri-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/miri/eligibility/miri-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/miri-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/miri/ai-preferences/miri-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/miri-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/miri/data-license/miri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/miri-data-license.yml
created: '2026-07-17'
description: Miri (Miri AI) is an AI-powered health and wellness engagement platform based in Oakland, California, that helps digital health, telehealth, GLP-1 and medical weight-loss, lab-diagnostics, and supplement companies increase patient retention and lifetime value. Miri sits between clinical touchpoints as a daily AI companion — logging meals via text or photo, tracking goals and body measurements, and running coach check-ins — while a behavioral-intelligence layer surfaces at-risk users and revenue opportunities. Developers embed Miri through a React Native Component SDK and a server-side, API-key-authenticated API with configurable webhooks for events such as meal logging, goal completion, profile updates, coach interactions, and push notifications. The developer program is currently in alpha.
image: https://cdn.prod.website-files.com/694f2f5f5d150634df22024d/69969307b5f2e9ea4dedb518_Group%209725.png
layout: provider
modified: '2026-07-20'
name: Miri
nav: Providers
network: true
overview: 'Miri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Digital Health, and Telehealth.


  The Miri catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Miri''s developer surface includes documentation, developer portal, support, authentication, and 16 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 32.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/miri/miri-2026-08-07T183724.png
security:
- kind: authentication
  name: Miri Authentication
  slug: miri-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Miri Domain Security
  slug: miri-domain-security
  summary_line: TLSv1.3 · HSTS
slug: miri
tags:
- Company
- Health
- Wellness
- Digital Health
- Telehealth
- Artificial Intelligence
- Patient Engagement
- Weight Loss
- SDK
- Webhook
website: https://www.miri.ai
---
