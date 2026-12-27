---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Hyperbound Agentic Access
  operation_count: 35
  slug: hyperbound-agentic-access
  summary_line: 35 operations · 8 acting
api_count: 4
apis:
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Activity API from Hyperbound, for activity.
  name: Hyperbound Activity API
  slug: hyperbound-activity-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Calls API from Hyperbound, for calls.
  name: Hyperbound Calls API
  slug: hyperbound-calls-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Deals API from Hyperbound, for deals.
  name: Hyperbound Deals API
  slug: hyperbound-deals-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Learning Modules API from Hyperbound, for learning modules.
  name: Hyperbound Learning Modules API
  slug: hyperbound-learning-modules-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The LMS API from Hyperbound, for lms.
  name: Hyperbound LMS API
  slug: hyperbound-lms-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Organization API from Hyperbound, for organization.
  name: Hyperbound Organization API
  slug: hyperbound-organization-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Real Calls API from Hyperbound, for real calls.
  name: Hyperbound Real Calls API
  slug: hyperbound-real-calls-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Simulated calls API from Hyperbound, for simulated calls.
  name: Hyperbound Simulated calls API
  slug: hyperbound-simulated-calls-api
- baseURL: https://api.hyperbound.ai
  baseurl_source: declared
  description: The Users API from Hyperbound, for users.
  name: Hyperbound Users API
  slug: hyperbound-users-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/hyperbound/agentic-access/hyperbound-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperbound-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hyperbound/rate-limits/hyperbound-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperbound-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperbound/plans/hyperbound-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperbound-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hyperbound/rules/hyperbound-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperbound-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperbound/json-ld/hyperbound-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperbound-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperbound/vocabulary/hyperbound-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperbound-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hyperbound/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hyperbound/data-model/hyperbound-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperbound-data-model.yml
- group: design
  href: https://artifacts.apis.io/hyperbound/conventions/hyperbound-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hyperbound-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hyperbound/lifecycle/hyperbound-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hyperbound-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hyperbound/lifecycle/hyperbound-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyperbound-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hyperbound/errors/hyperbound-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperbound-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hyperbound/conformance/hyperbound-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperbound-conformance.yml
- group: other
  href: https://artifacts.apis.io/hyperbound/overlays/hyperbound-external-legacy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hyperbound-external-legacy-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hyperbound/llms/hyperbound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperbound-llms.txt
- group: agent
  href: https://artifacts.apis.io/hyperbound/mcp/hyperbound-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hyperbound-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hyperbound/well-known/hyperbound-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperbound-well-known.yml
- group: other
  href: https://artifacts.apis.io/hyperbound/hosts/hyperbound-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperbound-hosts.yml
- group: build
  href: https://artifacts.apis.io/hyperbound/integrations/hyperbound-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hyperbound-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hyperbound/vendors/hyperbound-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperbound-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.hyperbound.ai/webhooks/setup/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hyperbound
- group: auth
  href: https://artifacts.apis.io/hyperbound/scopes/hyperbound-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hyperbound-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hyperbound/authentication/hyperbound-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperbound-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hyperbound/security/hyperbound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperbound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperbound.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.hyperbound.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hyperbound.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.hyperbound.ai/reference/organization/getOrganization
- group: auth
  title: ''
  type: Authentication
  url: https://developers.hyperbound.ai/authentication/
- group: design
  title: ''
  type: Errors
  url: https://developers.hyperbound.ai/errors/
- group: design
  title: ''
  type: Pagination
  url: https://developers.hyperbound.ai/pagination/
- group: design
  title: ''
  type: Idempotency
  url: https://developers.hyperbound.ai/idempotency/
- group: design
  title: ''
  type: Webhooks
  url: https://developers.hyperbound.ai/webhooks/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.hyperbound.ai/
- group: operate
  title: ''
  type: Support
  url: https://support.hyperbound.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.hyperbound.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hyperbound.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://auth.hyperbound.ai/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hyperbound.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperbound.ai/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.hyperbound.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperbound-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HyperboundAI
- group: other
  title: ''
  type: X
  url: https://x.com/HyperboundAI
created: '2026-12-16'
description: Hyperbound (operated by IntelligentSystems Corp., per the copyright notice on hyperbound.ai) is a Y Combinator-backed Revenue Activation Platform for B2B sales teams. It scores real sales calls, lets reps practice with AI sales roleplays and coaching, and uses its Kota agents to follow up on deals. Its public Hyperbound API at https://api.hyperbound.ai exposes the simulated calls, real calls, learning modules, LMS users, users, deals and activity in a Hyperbound workspace as JSON resources, authenticated with bearer credentials, and it delivers webhooks such as real-call-scored events.
image: https://www.hyperbound.ai/assets/hyperbound-og-image.png
json_schemas:
- name: AttemptReportQueryDto
  property_count: 8
  slug: hyperbound-attempt-report-query-dto
- name: CreateMagicLinkDto
  property_count: 9
  slug: hyperbound-create-magic-link-dto
- name: ExternalCallDetailResponseSchemaDto
  property_count: 17
  slug: hyperbound-external-call-detail-response-schema-dto
- name: ExternalCallResponseSchemaDto
  property_count: 15
  slug: hyperbound-external-call-response-schema-dto
- name: ExternalNewRealCallDto
  property_count: 8
  slug: hyperbound-external-new-real-call-dto
- name: RealCallImportQueuedDto
  property_count: 15
  slug: hyperbound-real-call-import-queued-dto
jsonld:
- class_count: 97
  name: Hyperbound Context
  property_count: 260
  slug: hyperbound-context
layout: provider
mcp_servers:
- description: Hyperbound's official remote MCP server, documented in its support center (Kota collection). It connects Hyperbound to MCP clients such as Claude (custom connector) and ChatGPT (developer-mode app) so
  name: Hyperbound MCP
  slug: hyperbound-mcp
modified: '2026-12-16'
name: Hyperbound
nav: Providers
network: true
overview: 'Hyperbound publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activity API, Calls API, Deals API, and 6 more. Tagged areas include Company, Sales Enablement, Sales Coaching, Artificial Intelligence, and Conversational Intelligence.


  The Hyperbound catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hyperbound''s developer surface includes getting-started guide, authentication, documentation, API reference, support, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Hyperbound Plans Pricing
  plan_count: 3
  slug: hyperbound-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Hyperbound Rate Limits
  slug: hyperbound-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Hyperbound API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 3
  slug: hyperbound-rules
scopes:
- name: Hyperbound Scopes
  scope_count: 1
  slug: hyperbound-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 68.0
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Hyperbound Authentication
  slug: hyperbound-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Hyperbound Domain Security
  slug: hyperbound-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: hyperbound-import-a-real-call
  slug: hyperbound-import-a-real-call
  url: https://artifacts.apis.io/hyperbound/skills/hyperbound-import-a-real-call.md
- name: hyperbound-onboard-an-lms-learner
  slug: hyperbound-onboard-an-lms-learner
  url: https://artifacts.apis.io/hyperbound/skills/hyperbound-onboard-an-lms-learner.md
- name: hyperbound-review-roleplay-performance
  slug: hyperbound-review-roleplay-performance
  url: https://artifacts.apis.io/hyperbound/skills/hyperbound-review-roleplay-performance.md
- name: hyperbound-track-learning-module-progress
  slug: hyperbound-track-learning-module-progress
  url: https://artifacts.apis.io/hyperbound/skills/hyperbound-track-learning-module-progress.md
slug: hyperbound
tags:
- Company
- Sales Enablement
- Sales Coaching
- Artificial Intelligence
- Conversational Intelligence
- Roleplay
- Webhook
website: https://www.hyperbound.ai/
---
