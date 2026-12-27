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
- description: 'The Wit.ai HTTP API extracts structured meaning (intents, entities, traits) from text and audio, transcribes speech (speech / dictation), synthesizes speech (text-to-speech), and manages an app''s NLP '
  name: Wit.ai HTTP API
  slug: witai-http-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://wit.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://www.wit.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wit.ai
- group: docs
  title: ''
  type: Documentation
  url: https://wit.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://wit.ai/docs/http/latest
- group: start
  title: ''
  type: GettingStarted
  url: https://wit.ai/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wit-ai
- group: start
  title: ''
  type: SignUp
  url: https://wit.ai/apps
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opensource.facebook.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opensource.facebook.com/legal/privacy
- group: build
  href: https://artifacts.apis.io/witai/packages/witai-packages.yml
  title: ''
  type: Packages
  url: packages/witai-packages.yml
- group: build
  href: https://artifacts.apis.io/witai/packages/witai-packages.yml
  title: ''
  type: SDKs
  url: packages/witai-packages.yml
- group: auth
  href: https://artifacts.apis.io/witai/authentication/witai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/witai-authentication.yml
- group: design
  href: https://artifacts.apis.io/witai/conventions/witai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/witai-conventions.yml
- group: design
  href: https://artifacts.apis.io/witai/lifecycle/witai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/witai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/witai/security/witai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/witai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/witai/mcp/witai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/witai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/witai/llms/witai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/witai-llms.txt
created: '2026-07-17'
description: Wit.ai is a natural language processing (NLP) platform from Meta that lets developers build applications and devices you can talk or text to. It turns spoken or written user input into structured, machine-readable data — extracting intents, entities, and traits — and provides speech recognition (speech-to-text), dictation, and speech synthesis (text-to-speech). Developers train an app with example utterances, then call the Wit HTTP API with a Bearer server access token to parse messages, transcribe audio, and manage an app's entities, intents, traits, and utterances. Wit.ai is free to use and ships official client SDKs for Node.js, Python, Ruby, Go, iOS, Unity, and Unreal. It was founded in 2013, backed by a16z, and acquired by Facebook (now Meta) in 2015.
image: https://avatars.githubusercontent.com/u/4723433?v=4
layout: provider
modified: '2026-10-06'
name: Wit.AI
nav: Providers
network: true
overview: 'Wit.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Natural Language Processing, Speech Recognition, Speech-to-Text, and Text-to-Speech.


  Wit.AI''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, authentication, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 22.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 22.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/witai/witai-2026-09-02T170841.png
security:
- kind: authentication
  name: Wit.AI Authentication
  slug: witai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wit.AI Domain Security
  slug: witai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: witai
tags:
- Company
- Natural Language Processing
- Speech Recognition
- Speech-to-Text
- Text-to-Speech
- Intents
- Entities
- Voice
- Conversational AI
- Machine Learning
- Meta
website: https://www.wit.ai/
---
