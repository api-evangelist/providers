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
  - '{''url'': ''http://speechly.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.roblox.com:443/ — a different registrable domain (speechly.com -> roblox.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Speechly''s gRPC API surface: Identity (access tokens), SLU (streaming spoken language understanding), WLU (written language understanding), Batch audio processing, Config/Model management, Analytics, '
  name: Speechly API
  slug: speechly-api
artifact_total: 3
common:
- group: other
  title: Roblox
  type: ParentCompany
  url: https://apis.io/providers/roblox/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/speechly/api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/speechly/api/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/speechly/api/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: http://speechly.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/speechly
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/speechly/api
- group: build
  href: https://artifacts.apis.io/speechly/packages/speechly-packages.yml
  title: ''
  type: Packages
  url: packages/speechly-packages.yml
- group: build
  href: https://artifacts.apis.io/speechly/packages/speechly-packages.yml
  title: ''
  type: SDKs
  url: packages/speechly-packages.yml
- group: build
  href: https://artifacts.apis.io/speechly/cli/speechly-cli.yml
  title: ''
  type: CLI
  url: cli/speechly-cli.yml
- group: other
  href: https://artifacts.apis.io/speechly/grpc/_index.yml
  title: ''
  type: Protobuf
  url: grpc/_index.yml
- group: auth
  href: https://artifacts.apis.io/speechly/authentication/speechly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speechly-authentication.yml
- group: design
  href: https://artifacts.apis.io/speechly/conformance/speechly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speechly-conformance.yml
- group: design
  href: https://artifacts.apis.io/speechly/lifecycle/speechly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/speechly-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/speechly/security/speechly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speechly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/speechly/llms/speechly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speechly-llms.txt
- group: agent
  href: https://artifacts.apis.io/speechly/mcp/speechly-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/speechly-mcp.yml
- group: design
  href: https://artifacts.apis.io/speechly/data-model/speechly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/speechly-data-model.yml
- group: design
  href: https://artifacts.apis.io/speechly/conventions/speechly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/speechly-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/speechly/terms/speechly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/speechly-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/speechly/data-license/speechly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/speechly-data-license.yml
created: '2026-07-17'
description: Speechly was a real-time spoken language understanding (SLU) and streaming speech recognition platform from a Finnish startup, offering low-latency voice transcription, intent/entity parsing, written language understanding (WLU), batch audio processing, and audio/text moderation through a gRPC API with browser, React, iOS, Unity/.NET, Python and Go client SDKs and a command-line interface. Speechly was acquired by Roblox; the standalone product and hosted API have since been discontinued — speechly.com now redirects to roblox.com, the api.speechly.com and docs.speechly.com hosts no longer resolve, and the github.com/speechly organization was archived on 2025-01-07. Its open-source client SDKs and protobuf/gRPC API definitions remain publicly available and are cataloged here by the API Evangelist enrichment pipeline.
image: https://avatars.githubusercontent.com/u/25465412?v=4
layout: provider
modified: '2026-07-21'
name: Speechly
nav: Providers
network: true
overview: 'Speechly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Speech Recognition, Voice, Spoken Language Understanding, and Speech-to-Text.


  Speechly''s developer surface includes CLI, authentication, and 19 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/speechly/speechly-2026-09-02T160359.png
security:
- kind: authentication
  name: Speechly Authentication
  slug: speechly-authentication
  summary_line: oauth2-like/bearer · 1 scheme
- kind: domain-security
  name: Speechly Domain Security
  slug: speechly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: speechly
tags:
- Company
- Speech Recognition
- Voice
- Spoken Language Understanding
- Speech-to-Text
- Content Moderation
- Machine Learning
- gRPC
- Artificial Intelligence
website: http://speechly.com
---
