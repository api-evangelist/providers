---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RoboParts Public API providing compatibility data for robotic parts.
  name: RoboParts Public API
  slug: roboparts-public-api
- baseURL: https://roboparts.cc
  baseurl_source: declared
  description: RoboParts 公开 API 契约。当前覆盖 5 个稳定端点，作为破坏性变更的 CI 拦截基线。
  name: RoboParts Public API API
  slug: roboparts-public-api-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/roboparts-cc/plans/roboparts-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roboparts-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roboparts-cc/rules/roboparts-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/roboparts-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/roboparts-cc/json-ld/roboparts-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roboparts-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/roboparts-cc/vocabulary/roboparts-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roboparts-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roboparts-cc/data-model/roboparts-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roboparts-cc-data-model.yml
- group: design
  href: https://artifacts.apis.io/roboparts-cc/errors/roboparts-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roboparts-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roboparts-cc/conformance/roboparts-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roboparts-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roboparts-cc/llms/roboparts-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roboparts-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/roboparts-cc/a2a/roboparts-cc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/roboparts-cc-a2a.yml
- group: other
  href: https://artifacts.apis.io/roboparts-cc/hosts/roboparts-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roboparts-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/roboparts-cc/vendors/roboparts-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roboparts-cc-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://roboparts.cc/pricing
- group: auth
  href: https://artifacts.apis.io/roboparts-cc/security/roboparts-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roboparts-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roboparts.cc/
created: '2026-11-23'
description: RoboParts provides an open‑source compatibility layer for robotic parts, offering a data‑driven engine that checks mechanical, electrical, protocol and ROS compatibility across components. It aggregates over 800 open‑source robot parts, 325 OSS components, and detailed standards such as ISO 9409‑1, delivering deterministic three‑state results (compatible, incompatible, unknown) without commercial bias. The platform is free, neutral, and does not sell or manufacture parts.
json_schemas:
- name: CompatibilityVerdict
  property_count: 7
  slug: roboparts-cc-compatibility-verdict
- name: DeploymentFingerprint
  property_count: 9
  slug: roboparts-cc-deployment-fingerprint
- name: FunnelResponse
  property_count: 6
  slug: roboparts-cc-funnel-response
- name: ROSRuntimeProfile
  property_count: 9
  slug: roboparts-cc-rosruntime-profile
- name: RuntimeProfileContract
  property_count: 3
  slug: roboparts-cc-runtime-profile-contract
- name: SearchResponse
  property_count: 3
  slug: roboparts-cc-search-response
jsonld:
- class_count: 10
  name: Roboparts Cc Context
  property_count: 44
  slug: roboparts-cc-context
layout: provider
modified: '2026-11-23'
name: RoboParts
nav: Providers
network: true
overview: 'RoboParts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API API, and 1 more. Tagged areas include Component Compatibility.


  The RoboParts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RoboParts'' developer surface includes pricing and 13 more developer resources.'
plans:
- name: RoboParts Plans Pricing
  plan_count: 4
  slug: roboparts-cc-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: RoboParts API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: roboparts-cc-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 29.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 55.1
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: RoboParts Domain Security
  slug: roboparts-cc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: roboparts-cc
tags:
- Component Compatibility
website: https://roboparts.cc/
---
