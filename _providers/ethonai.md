---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.ethon.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ethon.com/news
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ethon.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ethonai/
- group: auth
  href: https://artifacts.apis.io/ethonai/security/ethonai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethonai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ethonai/llms/ethonai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethonai-llms.txt
created: '2026-07-17'
description: 'EthonAI AG is an ETH Zurich spin-off (founded 2021, Zurich, Switzerland) that builds an Industrial AI Platform — the Manufacturing Analytics System (MAS). It applies Causal AI through a no-code platform so manufacturing engineers can move from reactive dashboards to prescriptive quality and process analytics, deploying models to production in hours. The platform ships as Analyst, Inspector, and Operator modules, is cloud-agnostic (AWS, GCP, Azure), and is API-first: data flows in and out via a REST API, MQTT streaming, and a Python SDK for notebooks and custom applications. EthonAI is used by manufacturers including Siemens, Bosch, Roche, and Lindt & Sprüngli, is part of the Siemens Xcelerator ecosystem, and is backed by Index Ventures, General Catalyst, Earlybird, and Founderful. It does not publish a public API reference or developer portal; its API and SDK are documented inside the authenticated product.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ethonai.png
layout: provider
modified: '2026-07-19'
name: Ethonai
nav: Providers
network: true
overview: 'Ethonai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial AI, Manufacturing, Manufacturing Analytics, and Quality Management.


  Ethonai''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ethonai/ethonai-2026-07-25T213651.png
security:
- kind: domain-security
  name: Ethonai Domain Security
  slug: ethonai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ethonai Trust Center
  slug: ethonai-trust-center
  summary_line: trust center published
slug: ethonai
tags:
- Company
- Industrial AI
- Manufacturing
- Manufacturing Analytics
- Quality Management
- Machine Learning
- Causal AI
- Industry 4.0
- IoT
website: https://www.ethon.com/
---
