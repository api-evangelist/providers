---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: CreatorScore Agentic Access
  operation_count: 23
  slug: creatorscore-io-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- description: Remote Model Context Protocol connector that exposes CreatorScore scoring, vetting, reports, background checks and fair-rate tools to Claude, ChatGPT, Gemini, Cursor and other MCP clients over Streama
  name: CreatorScore MCP Connector
  slug: creatorscore-mcp
- description: API and JavaScript tracking pixel for attributing creator-driven traffic, conversions and revenue to individual creators, recording page view, add-to-cart, checkout and purchase events and serving tra
  name: CreatorScore Attribution API
  slug: attribution-api
- baseURL: https://creatorscore.io/api/v1
  baseurl_source: declared
  description: The Account API from CreatorScore, for account.
  name: CreatorScore Account API
  slug: creatorscore-io-account-api
- baseURL: https://creatorscore.io/api/v1
  baseurl_source: declared
  description: The Background Checks API from CreatorScore, for background checks.
  name: CreatorScore Background Checks API
  slug: creatorscore-io-background-checks-api
- baseURL: https://creatorscore.io/api/v1
  baseurl_source: declared
  description: The Creators API from CreatorScore, for creators.
  name: CreatorScore Creators API
  slug: creatorscore-io-creators-api
- baseURL: https://creatorscore.io/api/v1
  baseurl_source: declared
  description: The Jobs API from CreatorScore, for jobs.
  name: CreatorScore Jobs API
  slug: creatorscore-io-jobs-api
- baseURL: https://creatorscore.io/api/v1
  baseurl_source: declared
  description: The Rate Card API from CreatorScore, for rate card.
  name: CreatorScore Rate Card API
  slug: creatorscore-io-rate-card-api
- baseURL: https://creatorscore.io/api/v1
  baseurl_source: declared
  description: The Reports API from CreatorScore, for reports.
  name: CreatorScore Reports API
  slug: creatorscore-io-reports-api
artifact_total: 23
asyncapis:
- description: ''
  name: Creatorscore Io Webhooks
  slug: creatorscore-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/creatorscore-io/agentic-access/creatorscore-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creatorscore-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/creatorscore-io/rate-limits/creatorscore-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creatorscore-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creatorscore-io/plans/creatorscore-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creatorscore-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/rules/creatorscore-io-rules.yml
  title: ''
  type: Spectral
  url: rules/creatorscore-io-rules.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/json-ld/creatorscore-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creatorscore-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/creatorscore-io/vocabulary/creatorscore-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creatorscore-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creatorscore-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/asyncapi/creatorscore-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/creatorscore-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/data-model/creatorscore-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creatorscore-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/components/creatorscore-io-components.yml
  title: ''
  type: Components
  url: components/creatorscore-io-components.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/conventions/creatorscore-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/creatorscore-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/conventions/creatorscore-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creatorscore-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/creatorscore-io/sandbox/creatorscore-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/creatorscore-io-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://creatorscore.io/api-docs
- group: design
  href: https://artifacts.apis.io/creatorscore-io/lifecycle/creatorscore-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/creatorscore-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/errors/creatorscore-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creatorscore-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creatorscore-io/conformance/creatorscore-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creatorscore-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/creatorscore-io/overlays/creatorscore-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/creatorscore-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/creatorscore-io/llms/creatorscore-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creatorscore-io-llms.txt
- group: build
  href: https://artifacts.apis.io/creatorscore-io/mcp/creatorscore-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/creatorscore-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/creatorscore-io/mcp/creatorscore-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creatorscore-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creatorscore-io/well-known/creatorscore-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creatorscore-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/creatorscore-io/hosts/creatorscore-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/creatorscore-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/creatorscore-io/integrations/creatorscore-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/creatorscore-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/creatorscore-io/vendors/creatorscore-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/creatorscore-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/creatorscore-io/packages/creatorscore-io-packages.yml
  title: ''
  type: SDKs
  url: packages/creatorscore-io-packages.yml
- group: build
  href: https://artifacts.apis.io/creatorscore-io/packages/creatorscore-io-packages.yml
  title: ''
  type: Packages
  url: packages/creatorscore-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/creatorscore-io/authentication/creatorscore-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creatorscore-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/creatorscore-io/security/creatorscore-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creatorscore-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://creatorscore.io/privacy
- group: learn
  title: ''
  type: DecisionRecourse
  url: https://creatorscore.io/api-docs
- group: company
  title: ''
  type: Website
  url: https://creatorscore.io/
- group: docs
  title: ''
  type: Documentation
  url: https://creatorscore.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://creatorscore.io/api-docs
- group: start
  title: ''
  type: SignUp
  url: https://creatorscore.io/signup/developer
- group: start
  title: ''
  type: Login
  url: https://creatorscore.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://creatorscore.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://creatorscore.io/help
- group: company
  title: ''
  type: Blog
  url: https://creatorscore.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creatorscore.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creatorscore.io/privacy
- group: company
  title: ''
  type: About
  url: https://creatorscore.io/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/creatorscore-io
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/creatorscore
created: '2026-12-24'
description: CreatorScore is an influencer vetting and creator brand-safety platform. It reads every post, video frame, spoken word and comment across a creator's cross-platform footprint and produces a 1-100 trust score from seven AI agents (content risk, authenticity, brand safety, audience quality, sentiment, community trust and ROI prediction), plus social background checks, monitoring and fair-rate calculation. Brands and agencies reach it through the CreatorScore Score API, a remote MCP connector and a stdio MCP package, and track creator-driven revenue through the Attribution API and tracking pixel.
image: https://creatorscore.io/icon.png
json_schemas:
- name: CachedResponse
  property_count: 3
  slug: creatorscore-io-cached-response
- name: JobStatus
  property_count: 0
  slug: creatorscore-io-job-status
- name: QueuedResponse
  property_count: 6
  slug: creatorscore-io-queued-response
jsonld:
- class_count: 6
  name: Creatorscore Io Context
  property_count: 32
  slug: creatorscore-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at creatorscore.io over streamable HTTP requiring OAuth; 16 tools listed.
  name: CreatorScore
  slug: creatorscore
modified: '2026-12-24'
name: CreatorScore
nav: Providers
network: true
overview: 'CreatorScore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Background Checks API, Creators API, and 5 more. Tagged areas include Company, Influencer Marketing, Creators, Brand Safety, and Vetting.


  The CreatorScore catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CreatorScore''s developer surface includes sandbox, authentication, documentation, API reference, signup flow, pricing, support, and 37 more developer resources.'
plans:
- name: CreatorScore Plans Pricing
  plan_count: 9
  slug: creatorscore-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: CreatorScore Rate Limits
  slug: creatorscore-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: CreatorScore API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 6
  slug: creatorscore-io-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 81.7
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CreatorScore Authentication
  slug: creatorscore-io-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: CreatorScore Domain Security
  slug: creatorscore-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: background-check-with-recourse
  slug: creatorscore-io-background-check-with-recourse
  url: https://artifacts.apis.io/creatorscore-io/skills/creatorscore-io-background-check-with-recourse.md
- name: calculate-fair-rate
  slug: creatorscore-io-calculate-fair-rate
  url: https://artifacts.apis.io/creatorscore-io/skills/creatorscore-io-calculate-fair-rate.md
- name: vet-creator-footprint
  slug: creatorscore-io-vet-creator-footprint
  url: https://artifacts.apis.io/creatorscore-io/skills/creatorscore-io-vet-creator-footprint.md
slug: creatorscore-io
tags:
- Company
- Influencer Marketing
- Creators
- Brand Safety
- Vetting
- Background Checks
- Trust Scores
- Attribution
- MCP
website: https://creatorscore.io/
---
