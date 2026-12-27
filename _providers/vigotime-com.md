---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: vigotime-com Agentic Access
  operation_count: 16
  slug: vigotime-com-agentic-access
  summary_line: 16 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vigotime.com
  baseurl_source: declared
  description: The Account API from vigotime-com — 3 operation(s) for account.
  name: vigotime-com Account API
  slug: vigotime-com-account-api
- baseURL: https://api.vigotime.com
  baseurl_source: declared
  description: The API Tokens API from vigotime-com — 2 operation(s) for api tokens.
  name: vigotime-com API Tokens API
  slug: vigotime-com-api-tokens-api
- baseURL: https://api.vigotime.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Health API from vigotime-com — 3 operation(s) for health.
  name: vigotime-com Health API
  slug: vigotime-com-health-api
- baseURL: https://api.vigotime.com
  baseurl_source: declared
  description: The Signup API from vigotime-com — 2 operation(s) for signup.
  name: vigotime-com Signup API
  slug: vigotime-com-signup-api
- baseURL: https://api.vigotime.com
  baseurl_source: declared
  description: The Stateless Solve API from vigotime-com — 4 operation(s) for stateless solve.
  name: vigotime-com Stateless Solve API
  slug: vigotime-com-stateless-solve-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/vigotime-com/capabilities/vigotime-com-capability-edges.yml
  title: vigotime-com Business Capability Map
  type: CapabilityMap
  url: capabilities/vigotime-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vigotime-com/agentic-access/vigotime-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vigotime-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vigotime-com/plans/vigotime-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vigotime-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vigotime-com/rules/vigotime-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vigotime-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vigotime-com/json-ld/vigotime-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vigotime-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vigotime-com/vocabulary/vigotime-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vigotime-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vigotime-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vigotime-com/data-model/vigotime-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vigotime-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vigotime-com/errors/vigotime-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vigotime-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vigotime-com/conformance/vigotime-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vigotime-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vigotime-com/llms/vigotime-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vigotime-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vigotime-com/mcp/vigotime-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vigotime-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vigotime-com/well-known/vigotime-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vigotime-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vigotime-com/hosts/vigotime-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vigotime-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vigotime.com/de/terms-condition
- group: operate
  title: ''
  type: Support
  url: https://vigotime.com/de/app/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vigotime.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vigotime.com/de/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://vigotime.com/de/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://vigotime.com/de/changelog
- group: company
  title: ''
  type: Blog
  url: https://vigotime.com/de/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vigotime.com/
- group: auth
  href: https://artifacts.apis.io/vigotime-com/security/vigotime-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vigotime-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vigotime.com/
- group: commercial
  href: https://artifacts.apis.io/vigotime-com/terms/vigotime-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vigotime-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vigotime-com/privacy/vigotime-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vigotime-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vigotime-com/eligibility/vigotime-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vigotime-com-eligibility.yml
created: '2026-10-30'
description: Vigotime provides an automated scheduling and time tracking platform for shift operations. It offers automatic planning, employee wish system, vacation management, sick leave handling, mobile apps, rule compliance, and shift swap marketplace, targeting industries such as hospitals, retail, and hospitality. The solution includes transparent pricing tiers and a demo request feature, aiming to streamline workforce management and improve operational efficiency.
image: https://vigotime.com/assets/images/metadata/og.png
json_schemas:
- name: BalanceResponse
  property_count: 1
  slug: vigotime-com-balance-response
- name: GenerationResultSchema
  property_count: 13
  slug: vigotime-com-generation-result-schema
- name: HealthResponse
  property_count: 8
  slug: vigotime-com-health-response
- name: PackagesResponse
  property_count: 1
  slug: vigotime-com-packages-response
- name: SandboxCredentialsResponse
  property_count: 5
  slug: vigotime-com-sandbox-credentials-response
- name: SignupRequest
  property_count: 2
  slug: vigotime-com-signup-request
- name: SignupResponse
  property_count: 2
  slug: vigotime-com-signup-response
- name: SolveRequest
  property_count: 38
  slug: vigotime-com-solve-request
- name: SolveStatusResponse
  property_count: 12
  slug: vigotime-com-solve-status-response
- name: SolveSubmitResponse
  property_count: 4
  slug: vigotime-com-solve-submit-response
- name: TokenListEntry
  property_count: 9
  slug: vigotime-com-token-list-entry
- name: UsageResponse
  property_count: 2
  slug: vigotime-com-usage-response
- name: VerifyRequest
  property_count: 2
  slug: vigotime-com-verify-request
jsonld:
- class_count: 34
  name: Vigotime Com Context
  property_count: 144
  slug: vigotime-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.vigotime.com.
  name: vigotime-com MCP Server
  slug: vigotime-com-mcp-yml
modified: '2026-10-30'
name: vigotime-com
nav: Providers
network: true
overview: 'vigotime-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, API Tokens API, Health API, and 2 more. Tagged areas include Company, Scheduling, Time Tracking, Workforce Management, and Automation.


  The vigotime-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  vigotime-com''s developer surface includes support, pricing, changelog, engineering blog, API reference, and 22 more developer resources.'
plans:
- name: vigotime-com Plans Pricing
  plan_count: 3
  slug: vigotime-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: vigotime-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: vigotime-com-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.5
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vigotime-com/vigotime-com-2026-11-03T145825.png
security:
- kind: domain-security
  name: vigotime-com Domain Security
  slug: vigotime-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: vigotime-com-stateless-solve
  slug: vigotime-com-stateless-solve
  url: https://artifacts.apis.io/vigotime-com/skills/vigotime-com-stateless-solve.md
slug: vigotime-com
tags:
- Company
- Scheduling
- Time Tracking
- Workforce Management
- Automation
website: https://vigotime.com/
---
