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
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Run a ChatGPT web search from South Korea, Japan, or the United States and receive the answer and available source links. POST /v1/chat quotes 0.06 USDC on Solana mainnet per request via x402 v2.
  name: HumanShot GEO Probe API
  slug: humanshot-geo-probe-api
- baseURL: https://humanshot.dev
  baseurl_source: declared
  description: Capture answers and available sources from the ChatGPT website in a browser in the selected region. Use GEO Probe to compare what ChatGPT surfaces across regions. Answers and citations from the OpenAI
  name: Humanshot GEO Probe API API
  slug: humanshot-geo-probe-api-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/humanshot-dev/rules/humanshot-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/humanshot-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/humanshot-dev/json-ld/humanshot-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humanshot-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/humanshot-dev/vocabulary/humanshot-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humanshot-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/humanshot-dev/data-model/humanshot-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humanshot-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/humanshot-dev/errors/humanshot-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanshot-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humanshot-dev/conformance/humanshot-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanshot-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/humanshot-dev/llms/humanshot-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanshot-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/humanshot-dev/a2a/humanshot-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humanshot-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/humanshot-dev/well-known/humanshot-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanshot-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanshot-dev/hosts/humanshot-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanshot-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/humanshot-dev/security/humanshot-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanshot-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanshot.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://humanshot.dev/en/#api
- group: docs
  title: ''
  type: APIReference
  url: https://humanshot.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://humanshot.dev/docs/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://humanshot.dev/.well-known/agent-skills/index.json
created: '2026-12-02'
description: HumanShot GEO Probe API provides a geo‑targeted ChatGPT web search service that returns answers and source citations for specific regions. Users can submit queries in Korean, Japanese, or English and receive localized results, with a free trial offering three requests per day. The platform offers paid usage at 0.06 USDC per request, supporting USDC and Solana payments, and includes an API documented at /openapi.json and agent documentation at /llms.txt.
json_schemas:
- name: ChatRequest
  property_count: 4
  slug: humanshot-dev-chat-request
- name: ChatResult
  property_count: 9
  slug: humanshot-dev-chat-result
- name: Region
  property_count: 0
  slug: humanshot-dev-region
- name: SessionId
  property_count: 0
  slug: humanshot-dev-session-id
- name: Session
  property_count: 5
  slug: humanshot-dev-session
jsonld:
- class_count: 12
  name: Humanshot Dev Context
  property_count: 44
  slug: humanshot-dev-context
layout: provider
modified: '2026-12-02'
name: HumanShot GEO Probe API
nav: Providers
network: true
overview: 'HumanShot GEO Probe API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company.


  The HumanShot GEO Probe API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HumanShot GEO Probe API''s developer surface includes documentation, API reference, getting-started guide, and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: HumanShot GEO Probe API API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: humanshot-dev-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 34.2
    discoverability: 78.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/humanshot-dev/humanshot-dev-2026-12-08T215426.png
security:
- kind: domain-security
  name: HumanShot GEO Probe API Domain Security
  slug: humanshot-dev-domain-security
  summary_line: TLSv1.3
slug: humanshot-dev
tags:
- Company
website: https://humanshot.dev/
---
