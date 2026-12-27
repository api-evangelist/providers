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
- description: Replica API v2 (OpenAPI 3.0.0) — REST API for AI text-to-speech, speech-to-speech, and voice-library operations. Historical; the service was sunset on 2025-06-30.
  name: Replica API
  slug: replica-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://replicastudios.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.replicastudios.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.replicastudios.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.replicastudios.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.replicastudios.com/
- group: operate
  title: ''
  type: Support
  url: https://help.replicastudios.com/
- group: auth
  href: https://artifacts.apis.io/replica-studios/authentication/replica-studios-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replica-studios-authentication.yml
- group: design
  href: https://artifacts.apis.io/replica-studios/conventions/replica-studios-conventions.yml
  title: ''
  type: Conventions
  url: conventions/replica-studios-conventions.yml
- group: auth
  href: https://artifacts.apis.io/replica-studios/security/replica-studios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replica-studios-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/replica-studios/llms/replica-studios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replica-studios-llms.txt
created: '2026-07-17'
description: Replica Studios (operated by Replica Media Pty Ltd) built AI voice, text-to-speech (TTS) and speech-to-speech (STS) technology for creators, game developers, and software teams. Its platform offered an AI Voice Library of 40+ expressive voices, Voice Lab for blending up to five voices into a custom character, and Voice Director for generating voice overs and dialogue. Developers integrated these capabilities through the Replica API v2 (OpenAPI 3.0.0) — a REST API supporting text-to-speech, speech-to-speech, and voice-listing operations, authenticated with API keys or Bearer JWTs minted at the /v2/auth endpoint. Replica Studios was a Techstars portfolio company. The company ceased operations on 2025-06-30; the marketing site now shows a farewell page and the api.replicastudios.com host no longer resolves, so this profile is a historical/discovery record captured from public documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/replica-studios.png
layout: provider
modified: '2026-07-20'
name: Replica Studios
nav: Providers
network: true
overview: 'Replica Studios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice, Text-to-Speech, Speech to Speech, and Artificial Intelligence.


  Replica Studios'' developer surface includes documentation, API reference, getting-started guide, support, authentication, and 5 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 17.9
      score: 5.2
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/replica-studios/replica-studios-2026-09-02T153503.png
security:
- kind: authentication
  name: Replica Studios Authentication
  slug: replica-studios-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Replica Studios Domain Security
  slug: replica-studios-domain-security
  summary_line: TLSv1.3
slug: replica-studios
tags:
- Company
- Voice
- Text-to-Speech
- Speech to Speech
- Artificial Intelligence
- Audio
- Voice AI
- Generative AI
website: https://replicastudios.com/
---
