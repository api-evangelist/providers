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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.riskstate.ai
  baseurl_source: declared
  description: 'RiskState API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: RiskState API
  slug: riskstate-ai-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/riskstate-ai/rules/riskstate-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/riskstate-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/riskstate-ai/json-ld/riskstate-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riskstate-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/riskstate-ai/vocabulary/riskstate-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riskstate-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/riskstate-ai/data-model/riskstate-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riskstate-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/riskstate-ai/conformance/riskstate-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riskstate-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riskstate-ai/llms/riskstate-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskstate-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/riskstate-ai/well-known/riskstate-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riskstate-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/riskstate-ai/well-known/riskstate-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riskstate-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/riskstate-ai/hosts/riskstate-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riskstate-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/riskstate-ai/vendors/riskstate-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riskstate-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://riskstate.ai/status
- group: auth
  title: ''
  type: Security
  url: https://riskstate.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Riskstate/
- group: auth
  href: https://artifacts.apis.io/riskstate-ai/security/riskstate-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riskstate-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/riskstate-ai/security/riskstate-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskstate-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riskstate.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://riskstate.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://riskstate.ai/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riskstate.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riskstate.ai/legal
- group: company
  title: ''
  type: Blog
  url: https://riskstate.ai/blog
coverage:
  checked: '2026-11-23'
  detail: API documentation pages are HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://riskstate.ai/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: RiskState provides decision and risk infrastructure for crypto capital, offering deterministic risk engines, market structure analysis, and trading playbooks. Their platform supports spot, perpetual futures, and DeFi assets, delivering audit trails, risk permissions, and integration via HTTP APIs and MCP servers. The service targets institutional pilots and beta users, emphasizing transparency and compliance.
image: https://riskstate.ai/opengraph-image.png
json_schemas:
- name: GetV2AuditDecisionsIdResponse
  property_count: 13
  slug: riskstate-ai-get-v2-audit-decisions-id-response
- name: GetV2AuditDecisionsResponse
  property_count: 6
  slug: riskstate-ai-get-v2-audit-decisions-response
- name: PostV1RiskStateRequest
  property_count: 1
  slug: riskstate-ai-post-v1-risk-state-request
- name: PostV2BacktestShadowRequest
  property_count: 3
  slug: riskstate-ai-post-v2-backtest-shadow-request
- name: PostV2RiskDistributionRequest
  property_count: 4
  slug: riskstate-ai-post-v2-risk-distribution-request
- name: PostV2RiskDistributionResponse
  property_count: 6
  slug: riskstate-ai-post-v2-risk-distribution-response
jsonld:
- class_count: 6
  name: Riskstate Ai Context
  property_count: 30
  slug: riskstate-ai-context
layout: provider
modified: '2026-11-23'
name: RiskState
nav: Providers
network: true
overview: 'RiskState is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Risk Management, and Infrastructure.


  The RiskState catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RiskState''s developer surface includes documentation, API reference, engineering blog, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: RiskState API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: riskstate-ai-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RiskState Domain Security
  slug: riskstate-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RiskState Vulnerability Disclosure
  slug: riskstate-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: riskstate-ai
tags:
- Company
- Cryptocurrency
- Risk Management
- Infrastructure
website: https://riskstate.ai/
---
