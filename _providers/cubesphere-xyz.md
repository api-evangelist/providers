---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cubesphere Agentic Access
  operation_count: 4
  slug: cubesphere-xyz-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- description: MCP server for Cubesphere Data (docs name mcp.cubesphere.xyz) that lets AI agents query the same SEC insider-filing events directly. The host root returns 404, but the streamable-HTTP endpoint /mcp an
  name: Cubesphere Data MCP Server
  slug: cubesphere-data-mcp-server
- baseURL: https://api.cubesphere.xyz
  baseurl_source: declared
  description: 발행사 단위 통합 타임라인.
  name: Cubesphere Companies API
  slug: cubesphere-xyz-companies-api
- baseURL: https://api.cubesphere.xyz
  baseurl_source: declared
  description: 무료 티어 이벤트 피드.
  name: Cubesphere Events API
  slug: cubesphere-xyz-events-api
- baseURL: https://api.cubesphere.xyz
  baseurl_source: declared
  description: 기동 확인. 레이트리밋·usage 로깅 면제.
  name: Cubesphere Health API
  slug: cubesphere-xyz-health-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/cubesphere-xyz/capabilities/cubesphere-xyz-capability-edges.yml
  title: Cubesphere Business Capability Map
  type: CapabilityMap
  url: capabilities/cubesphere-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cubesphere-xyz/agentic-access/cubesphere-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cubesphere-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cubesphere-xyz/rate-limits/cubesphere-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cubesphere-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cubesphere-xyz/plans/cubesphere-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cubesphere-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/rules/cubesphere-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/cubesphere-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/json-ld/cubesphere-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cubesphere-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/vocabulary/cubesphere-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cubesphere-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cubesphere-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/data-model/cubesphere-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cubesphere-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/conventions/cubesphere-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cubesphere-xyz-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cubesphere-xyz/authentication/cubesphere-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cubesphere-xyz-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cubesphere-xyz/lifecycle/cubesphere-xyz-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cubesphere-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/lifecycle/cubesphere-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cubesphere-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/errors/cubesphere-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubesphere-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cubesphere-xyz/conformance/cubesphere-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cubesphere-xyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/cubesphere-xyz/overlays/cubesphere-xyz-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cubesphere-xyz-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cubesphere-xyz/mcp/cubesphere-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cubesphere-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cubesphere-xyz/mcp/cubesphere-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cubesphere-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/cubesphere-xyz/hosts/cubesphere-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cubesphere-xyz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cubesphere-xyz/security/cubesphere-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubesphere-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cubesphere.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cubesphere.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://api.cubesphere.xyz/docs
- group: operate
  title: ''
  type: Support
  url: https://cubesphere.xyz/contact/
- group: start
  title: ''
  type: SignUp
  url: https://cubesphere.xyz/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://cubesphere.xyz/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.cubesphere.xyz/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.cubesphere.xyz/privacy.html
- group: commercial
  href: https://artifacts.apis.io/cubesphere-xyz/terms/cubesphere-xyz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cubesphere-xyz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cubesphere-xyz/privacy/cubesphere-xyz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cubesphere-xyz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cubesphere-xyz/eligibility/cubesphere-xyz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cubesphere-xyz-eligibility.yml
created: '2026-11-04'
description: Cubesphere (cubesphere.xyz, branded CubeSphere) is a Korean-language crypto market intelligence platform that tracks about 270 coins, puts news, trending, exchange listings, on-chain and corporate treasury events on one timeline, and tags each event to coins and categories. It also runs Cubesphere Data (beta), which pulls SEC EDGAR Form 4, Form 144 and Schedule 13D/G insider filings and serves them as clean economic events through an HTTP API (api.cubesphere.xyz) and an MCP server (mcp.cubesphere.xyz) that AI agents can query. A free tier gives 24-hour-delayed data; basic and pro tiers use an X-API-Key.
image: https://cubesphere.xyz/static/og-default.png?v=2
json_schemas:
- name: EventsResponse
  property_count: 3
  slug: cubesphere-xyz-events-response
- name: HealthResponse
  property_count: 4
  slug: cubesphere-xyz-health-response
- name: InsiderFlowResponse
  property_count: 5
  slug: cubesphere-xyz-insider-flow-response
- name: TimelineResponse
  property_count: 4
  slug: cubesphere-xyz-timeline-response
jsonld:
- class_count: 9
  name: Cubesphere Xyz Context
  property_count: 49
  slug: cubesphere-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cubesphere.xyz over streamable HTTP; 4 tools listed.
  name: Cubesphere MCP Server
  slug: cubespherex-mcp
modified: '2026-11-04'
name: Cubesphere
nav: Providers
network: true
overview: 'Cubesphere publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Companies API, Events API, Health API, and 1 more. Tagged areas include Company, Financial Data, SEC Filings, Insider Trading, and Cryptocurrency.


  The Cubesphere catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cubesphere''s developer surface includes authentication, documentation, API reference, support, signup flow, and 26 more developer resources.'
plans:
- name: Cubesphere Plans Pricing
  plan_count: 3
  slug: cubesphere-xyz-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 6
  name: Cubesphere Rate Limits
  slug: cubesphere-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Cubesphere API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: cubesphere-xyz-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 20.6
      score: 21.9
      weight: 0.15
    base: 44.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.09
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 56.8
    developer_ergonomics: 29.7
    discoverability: 68.3
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Cubesphere Authentication
  slug: cubesphere-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cubesphere Domain Security
  slug: cubesphere-xyz-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: company-insider-profile
  slug: cubesphere-xyz-company-insider-profile
  url: https://artifacts.apis.io/cubesphere-xyz/skills/cubesphere-xyz-company-insider-profile.md
- name: insider-event-search
  slug: cubesphere-xyz-insider-event-search
  url: https://artifacts.apis.io/cubesphere-xyz/skills/cubesphere-xyz-insider-event-search.md
- name: research-company-insider-activity
  slug: cubesphere-xyz-research-company-insider-activity
  url: https://artifacts.apis.io/cubesphere-xyz/skills/cubesphere-xyz-research-company-insider-activity.md
- name: screen-insider-buys
  slug: cubesphere-xyz-screen-insider-buys
  url: https://artifacts.apis.io/cubesphere-xyz/skills/cubesphere-xyz-screen-insider-buys.md
slug: cubesphere-xyz
tags:
- Company
- Financial Data
- SEC Filings
- Insider Trading
- Cryptocurrency
- Market Intelligence
- MCP
website: https://cubesphere.xyz/
---
