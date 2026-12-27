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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted control plane the RunAnywhere SDKs talk to for model delivery, extraction, versioning, and configuration. Authenticated with an API key supplied at SDK initialization. No public OpenAPI is publ
  name: RunAnywhere Control Plane API
  slug: runanywhere-control-plane-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/runanywhere/security/runanywhere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runanywhere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runanywhere.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.runanywhere.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runanywhere.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runanywhere.ai/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RunanywhereAI
- group: company
  title: ''
  type: Blog
  url: https://www.runanywhere.ai/blog
- group: start
  title: ''
  type: Login
  url: https://runanywhere-frontend-production.up.railway.app/login
- group: operate
  title: ''
  type: Support
  url: mailto:san@runanywhere.ai
- group: build
  href: https://artifacts.apis.io/runanywhere/packages/runanywhere-packages.yml
  title: ''
  type: Packages
  url: packages/runanywhere-packages.yml
- group: build
  href: https://artifacts.apis.io/runanywhere/packages/runanywhere-packages.yml
  title: ''
  type: SDKs
  url: packages/runanywhere-packages.yml
- group: build
  href: https://artifacts.apis.io/runanywhere/cli/runanywhere-cli.yml
  title: ''
  type: CLI
  url: cli/runanywhere-cli.yml
- group: agent
  href: https://artifacts.apis.io/runanywhere/llms/runanywhere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runanywhere-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runanywhereai/runanywhere-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runanywhereai/runanywhere-sdks
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/runanywhereai/wally
created: '2026-07-17'
description: RunAnywhere is a Y Combinator (W2026) infrastructure company building the layer for deploying fast, private, multimodal AI on-device at scale. It ships one open-source C++ core runtime with native bindings for Swift, Kotlin, React Native, Flutter, and the browser, plus hand-written GPU/NPU inference engines (MetalRT for Apple GPUs, QHexRT for Qualcomm Hexagon NPUs) that run LLM, VLM, speech-to-text, text-to-speech, and embedding workloads locally. The SDKs handle model delivery, extraction, storage management, versioning, and observability, and support hybrid routing that tries on-device inference first before optionally falling back to the cloud. A hosted control plane (api.runanywhere.ai) manages model delivery and configuration via API key.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runanywhere.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.runanywhere.ai over HTTP; 3 tools listed.
  name: RunAnywhere MCP Server
  slug: runanywhere
modified: '2026-07-21'
name: RunAnywhere
nav: Providers
network: true
overview: 'RunAnywhere is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, On-Device AI, Inference, Machine Learning, and SDK.


  RunAnywhere''s developer surface includes documentation, getting-started guide, engineering blog, support, CLI, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 24.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 71.4
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 23.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runanywhere/runanywhere-2026-09-02T154240.png
security:
- kind: domain-security
  name: RunAnywhere Domain Security
  slug: runanywhere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runanywhere
tags:
- Company
- On-Device AI
- Inference
- Machine Learning
- SDK
- Mobile
- Edge AI
- LLM
- Speech
- Y Combinator
website: https://www.runanywhere.ai/
---
