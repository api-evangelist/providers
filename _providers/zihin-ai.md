---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API endpoints for Zihin AI services
  name: Zihin API
  slug: zihin-api
- baseURL: https://llm.zihin.ai
  baseurl_source: declared
  description: Zihin.ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zihin.ai API
  slug: zihin-ai-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/zihin-ai/capabilities/zihin-ai-capability-edges.yml
  title: Zihin.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/zihin-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zihin-ai/vendors/zihin-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zihin-ai-vendors.yml
- group: operate
  href: https://artifacts.apis.io/zihin-ai/rate-limits/zihin-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zihin-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zihin-ai/plans/zihin-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zihin-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zihin-ai/rules/zihin-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zihin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zihin-ai/json-ld/zihin-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zihin-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zihin-ai/vocabulary/zihin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zihin-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zihin-ai/data-model/zihin-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zihin-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zihin-ai/changelog/zihin-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zihin-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/zihin-ai/conventions/zihin-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zihin-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zihin-ai/authentication/zihin-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zihin-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/zihin-ai/errors/zihin-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zihin-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zihin-ai/conformance/zihin-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zihin-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zihin-ai/llms/zihin-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zihin-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zihin-ai/well-known/zihin-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zihin-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zihin-ai/hosts/zihin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zihin-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zihin.ai/en/terms
- group: auth
  title: ''
  type: Security
  url: https://www.zihin.ai/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zihin.ai/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zihin.ai/en/plans
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zihin.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.zihin.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.zihin.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zihin.ai/reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zihin.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zihin.ai/
- group: auth
  href: https://artifacts.apis.io/zihin-ai/security/zihin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zihin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zihin.ai/
coverage:
  checked: '2026-11-29'
  detail: API documentation is public but all endpoints require API keys or JWTs, with no unauthenticated access to any operation.
  evidence:
  - status: 200
    url: https://docs.zihin.ai/reference/api-overview
  reason: auth-required
  state: gated
created: '2026-11-29'
description: Zihin.ai is a Brazilian platform of AI agents that connects enterprise systems and executes processes with permissions, approvals, and monitoring. It enables businesses to automate workflows, integrate data sources, and leverage intelligent agents for operational efficiency and decision support.
image: https://www.zihin.ai/og-image.png
json_schemas:
- name: GetApiHealthResponse
  property_count: 17
  slug: zihin-ai-get-api-health-response
- name: GetApiHealthStatusResponse
  property_count: 19
  slug: zihin-ai-get-api-health-status-response
- name: GetApiLlmModelsResponse
  property_count: 10
  slug: zihin-ai-get-api-llm-models-response
- name: GetApiV1SessionsExecutionidLiveResponse
  property_count: 8
  slug: zihin-ai-get-api-v1-sessions-executionid-live-response
- name: GetV2ChannelsSendersResponse
  property_count: 6
  slug: zihin-ai-get-v2-channels-senders-response
- name: PostApiTriggersInboundEmailRequest
  property_count: 6
  slug: zihin-ai-post-api-triggers-inbound-email-request
jsonld:
- class_count: 80
  name: Zihin Ai Context
  property_count: 213
  slug: zihin-ai-context
layout: provider
modified: '2026-11-29'
name: Zihin.ai
nav: Providers
network: true
overview: 'Zihin.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Enterprise, and Platform.


  The Zihin.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zihin.ai''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Zihin.ai Plans Pricing
  plan_count: 4
  slug: zihin-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Zihin.ai Rate Limits
  slug: zihin-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Zihin.ai API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: zihin-ai-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 44.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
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
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zihin.ai Authentication
  slug: zihin-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zihin.ai Domain Security
  slug: zihin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zihin-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Enterprise
- Platform
website: https://zihin.ai/
---
