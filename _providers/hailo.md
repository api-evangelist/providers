---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HailoRT is Hailo's production runtime library for the Hailo-8, Hailo-10 and Hailo-15 device families. It is a host-side, user-space C/C++ library with a Python binding (pyHailoRT), a hailortcli comman
  name: HailoRT
  slug: hailo-hailort
- description: The Hailo Media Library is the C++ media and vision stack for the Hailo-15 AI vision processor. It exposes a real gRPC contract — service MediaLibraryService, 33 RPCs including five server-streaming s
  name: Hailo Media Library Service
  slug: hailo-media-library
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/hailo/security/hailo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hailo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hailo.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hailo.ai/developer-zone/
- group: docs
  title: ''
  type: Documentation
  url: https://hailo.ai/developer-zone/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://hailo.ai/developer-zone/documentation/hailort/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hailo-ai
- group: operate
  title: ''
  type: Support
  url: https://community.hailo.ai/
- group: company
  title: ''
  type: Blog
  url: https://hailo.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hailo.ai/terms-and-conditions/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hailo.ai/terms-and-conditions/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/hailo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/hailo/packages/hailo-packages.yml
  title: ''
  type: Packages
  url: packages/hailo-packages.yml
- group: build
  href: https://artifacts.apis.io/hailo/packages/hailo-packages.yml
  title: ''
  type: SDKs
  url: packages/hailo-packages.yml
- group: build
  href: https://artifacts.apis.io/hailo/cli/hailo-cli.yml
  title: ''
  type: CLI
  url: cli/hailo-cli.yml
- group: agent
  href: https://artifacts.apis.io/hailo/llms/hailo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hailo-llms.txt
- group: design
  href: https://artifacts.apis.io/hailo/conformance/hailo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hailo-conformance.yml
- group: design
  href: https://artifacts.apis.io/hailo/lifecycle/hailo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hailo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hailo/changelog/hailo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hailo-changelog.yml
- group: design
  href: https://artifacts.apis.io/hailo/conventions/hailo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hailo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hailo/authentication/hailo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hailo-authentication.yml
- group: design
  href: https://artifacts.apis.io/hailo/errors/hailo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hailo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hailo/data-model/hailo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hailo-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/hailo/plans/hailo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hailo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hailo/rate-limits/hailo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hailo-rate-limits.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hailo-ai/hailo15-agentic-coding
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hailo-ai/hailo_model_zoo
created: '2026-08-22'
description: 'Hailo Technologies Ltd. is an Israeli fabless semiconductor company, headquartered in Tel Aviv with offices in the United States, Germany, Japan, Taiwan, China and South Korea, that designs AI inference accelerators (the Hailo-8, Hailo-8L and Hailo-10 families) and AI vision processors (the Hailo-15 SoC family) for edge devices. Its developer surface is not a hosted web API: it is an on-device software stack published largely on GitHub under the hailo-ai organization — HailoRT, a C/C++/Python runtime library plus the hailortcli command line tool and a PCIe kernel driver; the Hailo Model Zoo of pre-compiled HEF models; TAPPAS and hailo-apps application pipelines; and the Hailo Media Library and Hailo Imaging stacks for the Hailo-15 vision processor. The machine-readable contracts Hailo publishes are Protocol Buffers — a 33-RPC gRPC MediaLibraryService, the HailoRT hRPC and GenAI message schemes, the HEF model-file format, and a WebSocket/ZMQ analytics metadata scheme. Hailo
  also publishes a first-party Agent Skills package (hailo15-agentic-coding) of twelve skills that drive board connection, pipeline editing, model swapping, cross-compilation and deployment on the Hailo-15 SBC.'
image: https://avatars.githubusercontent.com/u/83159046?v=4
layout: provider
modified: '2026-08-22'
name: Hailo
nav: Providers
network: true
overview: 'Hailo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Semiconductors, Edge Computing, and Computer Vision.


  Hailo''s developer surface includes documentation, API reference, support, engineering blog, CLI, changelog, authentication, and 19 more developer resources.'
plans:
- name: Hailo Plans Pricing
  plan_count: 0
  slug: hailo-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Hailo Rate Limits
  slug: hailo-rate-limits
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 17.9
      score: 20.5
      weight: 0.15
    base: 33.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 67.4
    discoverability: 64.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 33.9
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hailo Authentication
  slug: hailo-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Hailo Domain Security
  slug: hailo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 12
skills:
- name: add-overlay
  slug: hailo-add-overlay
  url: https://artifacts.apis.io/hailo/skills/hailo-add-overlay.md
- name: add-stream
  slug: hailo-add-stream
  url: https://artifacts.apis.io/hailo/skills/hailo-add-stream.md
- name: board-status
  slug: hailo-board-status
  url: https://artifacts.apis.io/hailo/skills/hailo-board-status.md
- name: connect
  slug: hailo-connect
  url: https://artifacts.apis.io/hailo/skills/hailo-connect.md
- name: cross-compile
  slug: hailo-cross-compile
  url: https://artifacts.apis.io/hailo/skills/hailo-cross-compile.md
- name: deploy
  slug: hailo-deploy
  url: https://artifacts.apis.io/hailo/skills/hailo-deploy.md
- name: edit-pipeline
  slug: hailo-edit-pipeline
  url: https://artifacts.apis.io/hailo/skills/hailo-edit-pipeline.md
- name: explain-pipeline
  slug: hailo-explain-pipeline
  url: https://artifacts.apis.io/hailo/skills/hailo-explain-pipeline.md
- name: get-model
  slug: hailo-get-model
  url: https://artifacts.apis.io/hailo/skills/hailo-get-model.md
- name: run-app
  slug: hailo-run-app
  url: https://artifacts.apis.io/hailo/skills/hailo-run-app.md
- name: swap-model
  slug: hailo-swap-model
  url: https://artifacts.apis.io/hailo/skills/hailo-swap-model.md
- name: update-h15-agentic-coding
  slug: hailo-update-h15-agentic-coding
  url: https://artifacts.apis.io/hailo/skills/hailo-update-h15-agentic-coding.md
slug: hailo
tags:
- Artificial Intelligence
- Machine Learning
- Semiconductors
- Edge Computing
- Computer Vision
- Inference
- Embedded Systems
- Video Analytics
- Hardware
- Generative AI
- Protocol Buffers
- gRPC
website: https://hailo.ai/
---
