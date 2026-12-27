---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: derived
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Launch Ready API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Launch Ready API
  slug: uselaunchready-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/uselaunchready-com/capabilities/uselaunchready-com-capability-edges.yml
  title: Launch Ready Business Capability Map
  type: CapabilityMap
  url: capabilities/uselaunchready-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/uselaunchready-com/rate-limits/uselaunchready-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uselaunchready-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uselaunchready-com/plans/uselaunchready-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uselaunchready-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uselaunchready-com/rules/uselaunchready-com-rules.yml
  title: ''
  type: Spectral
  url: rules/uselaunchready-com-rules.yml
- group: design
  href: https://artifacts.apis.io/uselaunchready-com/json-ld/uselaunchready-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uselaunchready-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/uselaunchready-com/vocabulary/uselaunchready-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uselaunchready-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uselaunchready-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uselaunchready-com/data-model/uselaunchready-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uselaunchready-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/uselaunchready-com/conventions/uselaunchready-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uselaunchready-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/uselaunchready-com/conventions/uselaunchready-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uselaunchready-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/uselaunchready-com/conformance/uselaunchready-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uselaunchready-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uselaunchready-com/llms/uselaunchready-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uselaunchready-com-llms.txt
- group: other
  href: https://artifacts.apis.io/uselaunchready-com/hosts/uselaunchready-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uselaunchready-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uselaunchready-com/vendors/uselaunchready-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uselaunchready-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://uselaunchready.com/status
- group: start
  title: ''
  type: Login
  url: https://uselaunchready.com/login
- group: auth
  href: https://artifacts.apis.io/uselaunchready-com/security/uselaunchready-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uselaunchready-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uselaunchready.com/
- group: docs
  title: ''
  type: Documentation
  url: https://uselaunchready.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://uselaunchready.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uselaunchready.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uselaunchready.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://uselaunchready.com/api/mcp
  - status: 200
    url: https://uselaunchready.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Launch Ready provides pre‑launch quality assurance for web agencies, offering automated scans that detect leftover no‑index tags, staging form posts, missing analytics, and other launch‑day issues. The service generates a prioritized fix list and readiness report without requiring an account for a single project, while paid plans add multi‑site support, instant scans, and detailed credits. Operated by Péter Kiss in Frigiliana, Spain, Launch Ready aims to help teams ship websites confidently and avoid post‑launch firefighting.
image: https://uselaunchready.com/og-image.png
json_schemas:
- name: GetApiV1ScansIdBlockersResponse
  property_count: 8
  slug: uselaunchready-com-get-api-v1-scans-id-blockers-response
- name: PostApiV1HooksScanResponse
  property_count: 3
  slug: uselaunchready-com-post-api-v1-hooks-scan-response
- name: PostApiV1ProjectsIdScansResponse
  property_count: 7
  slug: uselaunchready-com-post-api-v1-projects-id-scans-response
- name: PostApiV1ScansIdShareRequest
  property_count: 3
  slug: uselaunchready-com-post-api-v1-scans-id-share-request
- name: PostApiV1ScansRequest
  property_count: 3
  slug: uselaunchready-com-post-api-v1-scans-request
- name: PostApiV1ScansResponse
  property_count: 11
  slug: uselaunchready-com-post-api-v1-scans-response
jsonld:
- class_count: 12
  name: Uselaunchready Com Context
  property_count: 35
  slug: uselaunchready-com-context
layout: provider
modified: '2026-11-27'
name: Launch Ready
nav: Providers
network: true
overview: 'Launch Ready is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, QA, Web, Automation, and Pre-Launch.


  The Launch Ready catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Launch Ready''s developer surface includes documentation, pricing, and 20 more developer resources.'
plans:
- name: Launch Ready Plans Pricing
  plan_count: 3
  slug: uselaunchready-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Launch Ready Rate Limits
  slug: uselaunchready-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Launch Ready API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: uselaunchready-com-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 15.6
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Launch Ready Domain Security
  slug: uselaunchready-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uselaunchready-com
tags:
- Company
- QA
- Web
- Automation
- Pre-Launch
website: https://uselaunchready.com/
---
