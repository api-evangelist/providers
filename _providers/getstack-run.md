---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for STACK platform, covering CLI reference and getting started guides.
  name: Stack API
  slug: stack-api
- baseURL: https://api.getstack.run
  baseurl_source: declared
  description: 'STACK API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: STACK API
  slug: getstack-run-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/getstack-run/capabilities/getstack-run-capability-edges.yml
  title: STACK Business Capability Map
  type: CapabilityMap
  url: capabilities/getstack-run-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/getstack-run/rate-limits/getstack-run-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getstack-run-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getstack-run/plans/getstack-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getstack-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getstack-run/rules/getstack-run-rules.yml
  title: ''
  type: Spectral
  url: rules/getstack-run-rules.yml
- group: design
  href: https://artifacts.apis.io/getstack-run/json-ld/getstack-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getstack-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/getstack-run/vocabulary/getstack-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getstack-run-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getstack-run/data-model/getstack-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getstack-run-data-model.yml
- group: build
  href: https://artifacts.apis.io/getstack-run/cli/getstack-run-cli.yml
  title: ''
  type: CLI
  url: cli/getstack-run-cli.yml
- group: design
  href: https://artifacts.apis.io/getstack-run/conventions/getstack-run-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getstack-run-conventions.yml
- group: design
  href: https://artifacts.apis.io/getstack-run/conventions/getstack-run-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getstack-run-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getstack-run/authentication/getstack-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getstack-run-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://getstack.run/docs/reference/versioning
- group: design
  href: https://artifacts.apis.io/getstack-run/lifecycle/getstack-run-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getstack-run-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getstack-run/conformance/getstack-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getstack-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getstack-run/llms/getstack-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getstack-run-llms.txt
- group: other
  href: https://artifacts.apis.io/getstack-run/a2a/getstack-run-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getstack-run-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getstack-run/well-known/getstack-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getstack-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/getstack-run/hosts/getstack-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getstack-run-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getstack.run/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getstack.run/privacy
- group: start
  title: ''
  type: Login
  url: https://getstack.run/login
- group: docs
  title: ''
  type: APIReference
  url: https://getstack.run/docs/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://getstack.run/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/getstack-run/security/getstack-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getstack-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getstack.run/
- group: docs
  title: ''
  type: Documentation
  url: https://getstack.run/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://getstack.run/pricing
- group: other
  title: ''
  type: Product
  url: https://getstack.run/product
- group: auth
  title: ''
  type: Security
  url: https://getstack.run/security
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://getstack.run/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: STACK provides security and accountability for AI agents. It issues scoped passports, injects credentials via a proxy, detects risky behavior, records signed evidence, and enforces revocation on the next verified call. The platform offers KMS‑encrypted identity claims, audit‑ready logs, and public MCP tools, helping developers protect AI workloads and comply with emerging regulations.
image: https://getstack.run/opengraph-image?bb160b7095b820bb
json_schemas:
- name: GetV1AuditResponse
  property_count: 2
  slug: getstack-run-get-v1-audit-response
- name: GetV1ProxyUsageResponse
  property_count: 5
  slug: getstack-run-get-v1-proxy-usage-response
- name: PostV1AgentsRegisterResponse
  property_count: 17
  slug: getstack-run-post-v1-agents-register-response
- name: PostV1ProxyOperationsGetResponse
  property_count: 4
  slug: getstack-run-post-v1-proxy-operations-get-response
- name: PostV1ScanResponse
  property_count: 6
  slug: getstack-run-post-v1-scan-response
- name: PostV1TeamMembersResponse
  property_count: 10
  slug: getstack-run-post-v1-team-members-response
jsonld:
- class_count: 19
  name: Getstack Run Context
  property_count: 66
  slug: getstack-run-context
layout: provider
modified: '2026-11-10'
name: STACK
nav: Providers
network: true
overview: 'STACK is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Identity, and Compliance.


  The STACK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  STACK''s developer surface includes CLI, authentication, API reference, getting-started guide, documentation, pricing, and 23 more developer resources.'
plans:
- name: STACK Plans Pricing
  plan_count: 5
  slug: getstack-run-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 9
  name: STACK Rate Limits
  slug: getstack-run-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: STACK API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: getstack-run-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 44.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.4
  coverage:
    artifact_dirs: 24
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 45.2
  previous_composite: 45.4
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getstack-run/getstack-run-2026-12-08T212222.png
security:
- kind: authentication
  name: STACK Authentication
  slug: getstack-run-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: STACK Domain Security
  slug: getstack-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getstack-run
tags:
- Company
- Artificial Intelligence
- Security
- Identity
- Compliance
website: https://getstack.run/
---
