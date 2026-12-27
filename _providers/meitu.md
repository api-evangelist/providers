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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Web API (OpenAPI) exposing 100+ Meitu AI vision capabilities — image generation/editing, portrait beautification, face/body analysis, cutout, virtual try-on, and image/text-to-video — via an async sub
  name: Meitu AI Open Platform
  slug: meitu-ai-open-platform
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://meitu.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ai.meitu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ai.meitu.com/doc/?id=92&type=api
- group: docs
  title: ''
  type: APIReference
  url: https://api.meitu.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meitu
- group: build
  href: https://artifacts.apis.io/meitu/packages/meitu-packages.yml
  title: ''
  type: Packages
  url: packages/meitu-packages.yml
- group: build
  href: https://artifacts.apis.io/meitu/packages/meitu-packages.yml
  title: ''
  type: SDKs
  url: packages/meitu-packages.yml
- group: build
  href: https://artifacts.apis.io/meitu/cli/meitu-cli.yml
  title: ''
  type: CLI
  url: cli/meitu-cli.yml
- group: auth
  href: https://artifacts.apis.io/meitu/authentication/meitu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meitu-authentication.yml
- group: design
  href: https://artifacts.apis.io/meitu/conventions/meitu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meitu-conventions.yml
- group: design
  href: https://artifacts.apis.io/meitu/lifecycle/meitu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meitu-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/meitu/mcp/meitu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/meitu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meitu/llms/meitu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meitu-llms.txt
- group: auth
  href: https://artifacts.apis.io/meitu/security/meitu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meitu-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meitu/meitu-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meitu/designkit-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meitu/designkit-ecommerce-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meitu/kaipai-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meitu/vmake-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meitu/kaipai-skill
created: '2026-07-17'
description: Meitu (美图) is a Chinese visual-technology company best known for its photo- and video-editing apps (Meitu, BeautyCam, Meitu Xiuxiu). It operates the Meitu AI Open Platform, which exposes 100+ image and video AI capabilities as a Web API (OpenAPI) plus native/mobile SDKs — image generation and editing, portrait beautification, face and body analysis, cutout and segmentation, virtual try-on, and image/text-to-video. Access uses a per-application access key and secret key signature; an official Node.js CLI (meitu-cli) wraps the OpenAPI. Surfaced as a portfolio company of Qiming and enriched by the API Evangelist pipeline.
image: https://ai.meitu.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Meitu
nav: Providers
network: true
overview: 'Meitu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Processing, Computer Vision, and Video.


  Meitu''s developer surface includes documentation, API reference, CLI, authentication, and 16 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 17.9
      score: 6.2
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.59
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 47.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meitu/meitu-2026-08-07T172444.png
security:
- kind: authentication
  name: Meitu Authentication
  slug: meitu-authentication
  summary_line: apiKey/custom-signature · 2 schemes
- kind: domain-security
  name: Meitu Domain Security
  slug: meitu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meitu
tags:
- Company
- Artificial Intelligence
- Image Processing
- Computer Vision
- Video
- Generative AI
- Photo Editing
website: https://meitu.com
---
