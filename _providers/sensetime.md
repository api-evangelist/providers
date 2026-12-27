---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
  score: 11.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The SenseNova LLM API service platform exposes SenseTime's large multimodal foundation models (chat completions, embeddings, image and video generation, and fine-tuning) over an HTTP API, authenticate
  name: SenseNova LLM API
  slug: sensenova-llm-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sensetime/plans/sensetime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sensetime-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sensetime.com/en/news
- group: auth
  href: https://artifacts.apis.io/sensetime/security/sensetime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensetime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sensetime.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.sensenova.cn/en
- group: docs
  title: ''
  type: Documentation
  url: https://platform.sensenova.cn/en/docs
- group: start
  title: ''
  type: Login
  url: https://platform.sensenova.cn/en/console
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sensenova.cn/en/token-plan
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenSenseNova
- group: agent
  href: https://artifacts.apis.io/sensetime/well-known/sensetime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sensetime-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sensetime/authentication/sensetime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sensetime-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sensetime/scopes/sensetime-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sensetime-scopes.yml
- group: build
  href: https://artifacts.apis.io/sensetime/packages/sensetime-packages.yml
  title: ''
  type: Packages
  url: packages/sensetime-packages.yml
- group: build
  href: https://artifacts.apis.io/sensetime/packages/sensetime-packages.yml
  title: ''
  type: SDKs
  url: packages/sensetime-packages.yml
- group: build
  href: https://artifacts.apis.io/sensetime/cli/sensetime-cli.yml
  title: ''
  type: CLI
  url: cli/sensetime-cli.yml
- group: design
  href: https://artifacts.apis.io/sensetime/conventions/sensetime-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sensetime-conventions.yml
- group: agent
  href: https://artifacts.apis.io/sensetime/llms/sensetime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensetime-llms.txt
created: '2026-07-17'
description: SenseTime (商汤科技) is a Shanghai-headquartered artificial-intelligence company building foundation models, AI compute infrastructure, and vision AI. Its developer-facing surface is the SenseNova LLM API service platform, which exposes large multimodal models (SenseNova U-series, SenseNova 6.x) for text, image, and video understanding, reasoning, and generation via an HTTP API. Developers authenticate with an Access Key ID / Secret Access Key pair (with OAuth2/OIDC available through SenseCore signin), call chat-completions, embeddings, and fine-tuning endpoints, and integrate with an official Python client library and CLI. SenseTime also operates SenseCore AI infrastructure, SenseFoundry vision AI, and native applications. This profile was surfaced as a Tiger Global portfolio company and enriched from public developer sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sensetime.png
layout: provider
modified: '2026-10-06'
name: SenseTime
nav: Providers
network: true
overview: 'SenseTime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Foundation Models, and LLM.


  SenseTime''s developer surface includes engineering blog, documentation, pricing, authentication, CLI, and 12 more developer resources.'
plans:
- name: SenseTime Plans Pricing
  plan_count: 2
  slug: sensetime-plans-pricing
random_paper: 13
scopes:
- name: SenseTime Scopes
  scope_count: 3
  slug: sensetime-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 17.9
      score: 15.9
      weight: 0.15
    base: 24.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 24.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensetime/sensetime-2026-09-02T154906.png
security:
- kind: authentication
  name: SenseTime Authentication
  slug: sensetime-authentication
  summary_line: apiKey/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: SenseTime Domain Security
  slug: sensetime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sensetime
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Foundation Models
- LLM
- Generative AI
- Computer Vision
- LLM API
website: https://www.sensetime.com
---
