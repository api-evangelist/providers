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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for FOXIFY tools, documented at the Developers portal.
  name: FOXIFY API
  slug: foxify-api
- baseURL: https://x402.foxify.pro
  baseurl_source: declared
  description: 'FOXIFY API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FOXIFY API
  slug: foxify-pro-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/foxify-pro/rules/foxify-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/foxify-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/foxify-pro/json-ld/foxify-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foxify-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/foxify-pro/vocabulary/foxify-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foxify-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foxify-pro/data-model/foxify-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foxify-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/foxify-pro/conformance/foxify-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foxify-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foxify-pro/llms/foxify-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foxify-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/foxify-pro/mcp/foxify-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foxify-pro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/foxify-pro/well-known/foxify-pro-x402-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foxify-pro-x402-security.txt
- group: auth
  href: https://artifacts.apis.io/foxify-pro/well-known/foxify-pro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foxify-pro-security.txt
- group: auth
  href: https://artifacts.apis.io/foxify-pro/well-known/foxify-pro-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foxify-pro-security-security.txt
- group: agent
  href: https://artifacts.apis.io/foxify-pro/well-known/foxify-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foxify-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/foxify-pro/hosts/foxify-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foxify-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/foxify-pro/vendors/foxify-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foxify-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/foxify-pro/security/foxify-pro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foxify-pro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foxify-pro/security/foxify-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxify-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxify.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://foxify.pro/developers/
- group: other
  title: ''
  type: Identity
  url: https://foxify.pro/identity/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foxify.pro/privacy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://foxify.pro/security-policy/
coverage:
  checked: '2026-11-09'
  detail: Developers portal provides HTML docs but no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://foxify.pro/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FOXIFY builds precise, useful software tools for people and agents. Their platform offers utilities like Basket Repair, authority checks, and runtime preflight tools. The company focuses on research, engineering, and operations, providing accessible, agent-callable services with clear limits. FOXIFY aims to solve practical problems across disciplines with transparent, verifiable work.
image: https://foxify.pro/icon-512.png
json_schemas:
- name: PostActionPreflightRequest
  property_count: 8
  slug: foxify-pro-post-action-preflight-request
- name: PostApiBasketV1BasketSolveRequest
  property_count: 1
  slug: foxify-pro-post-api-basket-v1-basket-solve-request
- name: PostApiBasketV1BasketSolveResponse
  property_count: 1
  slug: foxify-pro-post-api-basket-v1-basket-solve-response
- name: PostApiBasketV1BasketVerifyRequest
  property_count: 2
  slug: foxify-pro-post-api-basket-v1-basket-verify-request
- name: PostApiBasketV1BasketVerifyResponse
  property_count: 3
  slug: foxify-pro-post-api-basket-v1-basket-verify-response
- name: PostV1BasketVerifyRequest
  property_count: 5
  slug: foxify-pro-post-v1-basket-verify-request
jsonld:
- class_count: 8
  name: Foxify Pro Context
  property_count: 16
  slug: foxify-pro-context
layout: provider
mcp_servers:
- description: Remote MCP server at foxify.pro.
  name: FOXIFY MCP Server
  slug: foxify-pro-mcp-yml
modified: '2026-11-08'
name: FOXIFY
nav: Providers
network: true
overview: 'FOXIFY is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tools, Agents, Automation, and Research.


  The FOXIFY catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FOXIFY''s developer surface includes documentation and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: FOXIFY API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: foxify-pro-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 9.3
    discoverability: 83.3
    operational_transparency: 9.5
  previous_composite: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foxify-pro/foxify-pro-2026-12-08T210629.png
security:
- kind: domain-security
  name: FOXIFY Domain Security
  slug: foxify-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FOXIFY Vulnerability Disclosure
  slug: foxify-pro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: foxify-pro
tags:
- Company
- Tools
- Agents
- Automation
- Research
- Engineering
website: https://foxify.pro/
---
