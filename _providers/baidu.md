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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 8.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenAI-compatible LLM / Model-as-a-Service API hosting the ERNIE family and select open models (DeepSeek, GLM, etc.) via chat completions and embeddings.
  name: Baidu AI Cloud Qianfan
  slug: baidu-ai-cloud-qianfan
- description: 'LBS web-service API: geocoding, reverse geocoding, place/POI search, route planning, weather, IP location, and real-time traffic. Ships an official MCP server.'
  name: Baidu Maps Open Platform
  slug: baidu-maps-open-platform
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.baidu.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ai.baidu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://intl.cloud.baidu.com/doc/qianfan/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://lbsyun.baidu.com/faq/api?title=webapi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/baidubce
- group: start
  title: ''
  type: SignUp
  url: https://console.bce.baidu.com/
- group: build
  href: https://artifacts.apis.io/baidu/packages/baidu-packages.yml
  title: ''
  type: Packages
  url: packages/baidu-packages.yml
- group: build
  href: https://artifacts.apis.io/baidu/packages/baidu-packages.yml
  title: ''
  type: SDKs
  url: packages/baidu-packages.yml
- group: agent
  href: https://artifacts.apis.io/baidu/mcp/baidu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baidu-mcp.yml
- group: auth
  href: https://artifacts.apis.io/baidu/authentication/baidu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baidu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/baidu/security/baidu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baidu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/baidu/llms/baidu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baidu-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/baidubce/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/baidubce/baiducloud-aiops-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/baidubce/FM-Agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/baidubce/aihc-plugins
created: '2026-07-17'
description: Baidu is a leading Chinese internet and artificial-intelligence company whose developer surface spans three main product lines. Baidu AI Cloud "Qianfan" is a Model-as-a-Service platform hosting the ERNIE model family behind an OpenAI-compatible REST API for chat, embeddings, and agent building (AppBuilder). The Baidu AI Open Platform exposes OCR, NLP, speech, face, image, and knowledge-graph APIs. The Baidu Maps Open Platform (LBS) provides geocoding, place search, route planning, weather, and real-time traffic to millions of registered developers, and ships an official Model Context Protocol (MCP) server with a hosted remote endpoint. This profile was surfaced as a portfolio company and enriched with real, first-party developer artifacts.
image: https://www.baidu.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.map.baidu.com; 10 tools listed.
  name: Baidu MCP Server
  slug: baidu-maps
modified: '2026-07-18'
name: Baidu
nav: Providers
network: true
overview: 'Baidu is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Artificial Intelligence, Machine Learning, and LLM.


  Baidu''s developer surface includes documentation, API reference, signup flow, authentication, and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 17.9
      score: 7.2
      weight: 0.15
    base: 20.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.74
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 18.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baidu/baidu-2026-07-25T202358.png
security:
- kind: authentication
  name: Baidu Authentication
  slug: baidu-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Baidu Domain Security
  slug: baidu-domain-security
  summary_line: TLSv1.2 · DMARC
slug: baidu
tags:
- Company
- Technology
- Artificial Intelligence
- Machine Learning
- LLM
- Maps
- Geolocation
- Cloud
- China
- Foundation Models
website: https://www.baidu.com
---
