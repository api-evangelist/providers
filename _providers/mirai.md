---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: uzu is Mirai's first-party, high-performance on-device inference engine. A single high-level API — shared across Python, Swift, TypeScript, and Rust — downloads and runs LLM, text-to-speech, and class
  name: Mirai uzu Inference SDK
  slug: mirai-uzu-inference-sdk
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/trymirai/uzu/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/trymirai/uzu/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/trymirai/uzu/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/mirai/security/mirai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trymirai.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.trymirai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trymirai.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trymirai.com/quick-start/chat
- group: start
  title: ''
  type: SignUp
  url: https://platform.trymirai.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trymirai
- group: company
  title: ''
  type: Blog
  url: https://trymirai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/trymirai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trymirai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trymirai.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/mirai/terms/mirai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mirai-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mirai/data-license/mirai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mirai-data-license.yml
created: '2026-07-17'
description: Mirai (trymirai.com) is an on-device AI infrastructure company building uzu, a high-performance, Rust-based inference engine that runs large language, text-to-speech, and classification models directly on consumer hardware — Apple Silicon, iOS, macOS, and beyond — with zero inference cost and full data privacy. The uzu SDK exposes a single high-level API across Python, Swift, TypeScript, and Rust, adding speculative decoding, structured output, and built-in performance metrics, plus an optional cloud path for hosted models. Founded by the co-creators of Reface and Prisma and backed by a $10M seed round led by Uncork Capital.
image: https://trymirai.com/images/og/default.jpg
layout: provider
modified: '2026-07-20'
name: Mirai
nav: Providers
network: true
overview: 'Mirai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, On-Device AI, Inference, and LLM.


  Mirai''s developer surface includes documentation, getting-started guide, signup flow, engineering blog, support, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 17.9
      score: 6.9
      weight: 0.15
    - against: base
      contribution: 0.44
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mirai/mirai-2026-08-07T183711.png
security:
- kind: domain-security
  name: Mirai Domain Security
  slug: mirai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mirai
tags:
- Company
- Artificial Intelligence
- On-Device AI
- Inference
- LLM
- SDK
- Machine Learning
- Edge AI
- Apple Silicon
- Text-to-Speech
website: https://trymirai.com
---
