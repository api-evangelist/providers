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
    openapi_examples: documented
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
  score: 1.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: http://synthesis.ai/blog/
- group: company
  title: ''
  type: Website
  url: http://synthesis.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Synthesis-AI-Dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synthesis-ai
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/synthesis-ai_stock/
- group: build
  href: https://artifacts.apis.io/synthesis-ai/packages/synthesis-ai-packages.yml
  title: ''
  type: Packages
  url: packages/synthesis-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/synthesis-ai/lifecycle/synthesis-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synthesis-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/synthesis-ai/security/synthesis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthesis-ai-domain-security.yml
- group: build
  href: https://artifacts.apis.io/synthesis-ai/examples/synthesis-ai-human-api-job-complex-example.json
  title: Human API job request (complex example, verbatim from the provider's GitHub)
  type: Examples
  url: examples/synthesis-ai-human-api-job-complex-example.json
coverage:
  checked: '2026-08-05'
  detail: Synthesis AI was dissolved during 2024-2025 — synthesis.ai now answers only over HTTP with a Gandi "parked by the owner" page (the identical 2332-byte body is returned for every path, including a control path, so every 200 is a soft-404), and the FaceAPI/HumanAPI documentation host docs.synthesis.ai has been removed from DNS entirely.
  evidence:
  - status: 200
    url: http://synthesis.ai/
  - status: 200
    url: http://synthesis.ai/openapi.json
  - status: 200
    url: http://synthesis.ai/this-path-does-not-exist-ae-control-12345
  - status: 0
    url: https://docs.synthesis.ai/
  reason: defunct
  state: none
created: '2026-08-05'
description: 'Synthesis AI was a San Francisco synthetic-data company, founded in 2019 by Yashar Behzadi, that generated photorealistic, pixel-perfectly labeled images of humans for training computer-vision models. It sold that capability as an API: FaceAPI for labeled facial imagery and, from November 2021, HumanAPI for whole-body 3D digital humans, plus an Identities API for selecting subjects. Jobs were described as JSON documents (identities, expressions, gaze, head turn, hair, accessories, bodies and clothing, gesture animations, camera and light rigs, HDRI environments) and submitted through a command-line client or web console, with rendered output downloaded by job ID. The company raised a $17M Series A in 2022 on more than $24M total funding and was dissolved during 2024-2025. Its API is gone: synthesis.ai is a parked Gandi holding page reachable only over HTTP, and docs.synthesis.ai and api.synthesis.ai no longer resolve. What survives publicly is the Synthesis-AI-Dev GitHub organization
  (17 public repositories, including the Human API input-JSON appendix and the client tooling) and the official synthesisai package on PyPI.'
examples:
- key_count: 2
  name: Synthesis AI Human Api Job Complex Example
  slug: synthesis-ai-human-api-job-complex-example
image: https://avatars.githubusercontent.com/u/55990723?v=4
layout: provider
modified: '2026-10-06'
name: Synthesis AI
nav: Providers
network: true
overview: 'Synthesis AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Data, Computer Vision, Machine Learning, and Artificial Intelligence.


  Synthesis AI''s developer surface includes engineering blog, code examples, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synthesis-ai/synthesis-ai-2026-09-02T161632.png
security:
- kind: domain-security
  name: Synthesis AI Domain Security
  slug: synthesis-ai-domain-security
  summary_line: no transport/DNS hardening detected
slug: synthesis-ai
tags:
- Company
- Synthetic Data
- Computer Vision
- Machine Learning
- Artificial Intelligence
- Digital Humans
- Training Data
- 3D
website: http://synthesis.ai/
---
