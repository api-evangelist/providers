---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OceanToken AI provides LLM APIs as documented.
  name: OceanToken AI
  slug: oceantoken-ai
- baseURL: https://api.oceantoken.ai/v1
  baseurl_source: declared
  description: 'OceanToken AI API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: OceanToken AI API
  slug: oceantoken-ai-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/oceantoken-ai/capabilities/oceantoken-ai-capability-edges.yml
  title: OceanToken AI Business Capability Map
  type: CapabilityMap
  url: capabilities/oceantoken-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/oceantoken-ai/plans/oceantoken-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oceantoken-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oceantoken-ai/rules/oceantoken-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/oceantoken-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/oceantoken-ai/json-ld/oceantoken-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oceantoken-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/oceantoken-ai/vocabulary/oceantoken-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oceantoken-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oceantoken-ai/data-model/oceantoken-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oceantoken-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/security/oceantoken-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oceantoken-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/authentication/oceantoken-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oceantoken-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/oceantoken-ai/conformance/oceantoken-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oceantoken-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oceantoken-ai/llms/oceantoken-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oceantoken-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/well-known/oceantoken-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oceantoken-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/well-known/oceantoken-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oceantoken-ai-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/well-known/oceantoken-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oceantoken-ai-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/well-known/oceantoken-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oceantoken-ai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/well-known/oceantoken-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oceantoken-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/oceantoken-ai/well-known/oceantoken-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oceantoken-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/oceantoken-ai/hosts/oceantoken-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oceantoken-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/oceantoken-ai/vendors/oceantoken-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oceantoken-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.oceantoken.ai&quot;</span
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/security/oceantoken-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oceantoken-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oceantoken-ai/security/oceantoken-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oceantoken-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oceantoken.ai/
coverage:
  checked: '2026-11-19'
  detail: API reference page lists base URL but no OpenAPI/Swagger spec is available.
  evidence:
  - status: 200
    url: https://docs.oceantoken.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OceanToken AI provides a suite of large language model APIs, offering access to models such as Claude, GPT, Gemini, DeepSeek, and specialized models like Seedance. The platform emphasizes cost-effective pricing, with discounts up to 60% and a free $1 credit on sign‑up. Users can obtain API keys via the web portal, manage keys, and explore model documentation. The service targets developers needing flexible, affordable AI model access across text, image, video, and speech domains.
json_schemas:
- name: GetV1UsageRequestidResponse
  property_count: 11
  slug: oceantoken-ai-get-v1-usage-requestid-response
- name: PostV1RerankRequest
  property_count: 3
  slug: oceantoken-ai-post-v1-rerank-request
jsonld:
- class_count: 2
  name: Oceantoken Ai Context
  property_count: 14
  slug: oceantoken-ai-context
layout: provider
modified: '2026-11-19'
name: OceanToken AI
nav: Providers
network: true
overview: 'OceanToken AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM, Text Generation, Image Generation, and Video Generation.


  The OceanToken AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OceanToken AI''s developer surface includes authentication and 21 more developer resources.'
plans:
- name: OceanToken AI Plans Pricing
  plan_count: 4
  slug: oceantoken-ai-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: OceanToken AI API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: oceantoken-ai-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    base: 28.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.88
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 16.3
    discoverability: 80.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OceanToken AI Authentication
  slug: oceantoken-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OceanToken AI Domain Security
  slug: oceantoken-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OceanToken AI Vulnerability Disclosure
  slug: oceantoken-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oceantoken-ai
tags:
- Artificial Intelligence
- LLM
- Text Generation
- Image Generation
- Video Generation
website: https://oceantoken.ai/
---
