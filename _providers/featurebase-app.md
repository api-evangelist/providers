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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 43.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://do.featurebase.app
  baseurl_source: declared
  description: 'REST API for a Featurebase organization: feedback posts, boards, comments and voters, help desk tickets and conversations, the AI agent, admins, teams, reports, events and webhooks. Date-versioned via'
  name: Featurebase API
  slug: featurebase-app-api
- description: Hosted remote MCP server (OAuth, scopes mcp:read and mcp:write) that connects AI tools such as Claude, ChatGPT and Cursor to a Featurebase workspace to search support conversations, review customer fe
  name: Featurebase MCP Server
  slug: featurebase-mcp-server
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/featurebase-app/integrations/featurebase-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/featurebase-app-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/featurebase-app/rate-limits/featurebase-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/featurebase-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/featurebase-app/plans/featurebase-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/featurebase-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/rules/featurebase-app-rules.yml
  title: ''
  type: Spectral
  url: rules/featurebase-app-rules.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/json-ld/featurebase-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/featurebase-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/featurebase-app/vocabulary/featurebase-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/featurebase-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/data-model/featurebase-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/featurebase-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/conventions/featurebase-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/featurebase-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/conventions/featurebase-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/featurebase-app-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.featurebase.app/
- group: auth
  href: https://artifacts.apis.io/featurebase-app/authentication/featurebase-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/featurebase-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/featurebase-app/scopes/featurebase-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/featurebase-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/lifecycle/featurebase-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/featurebase-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/errors/featurebase-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/featurebase-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/featurebase-app/conformance/featurebase-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/featurebase-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/featurebase-app/llms/featurebase-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/featurebase-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/featurebase-app/well-known/featurebase-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/featurebase-app-security.txt
- group: agent
  href: https://artifacts.apis.io/featurebase-app/well-known/featurebase-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/featurebase-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/featurebase-app/hosts/featurebase-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/featurebase-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/featurebase-app/vendors/featurebase-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/featurebase-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/featurebase-app/packages/featurebase-app-packages.yml
  title: ''
  type: SDKs
  url: packages/featurebase-app-packages.yml
- group: build
  href: https://artifacts.apis.io/featurebase-app/packages/featurebase-app-packages.yml
  title: ''
  type: Packages
  url: packages/featurebase-app-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.featurebase.app/security
- group: auth
  href: https://artifacts.apis.io/featurebase-app/security/featurebase-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/featurebase-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/featurebase-app/security/featurebase-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/featurebase-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/featurebase-app/security/featurebase-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/featurebase-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.featurebase.app
- group: docs
  title: ''
  type: Documentation
  url: https://help.featurebase.app
- group: docs
  title: ''
  type: APIReference
  url: https://help.featurebase.app/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.featurebase.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.featurebase.app/changelog
- group: start
  title: ''
  type: Login
  url: https://auth.featurebase.app/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.featurebase.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.featurebase.app/articles/4744036-privacy-policy
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.featurebase.app/roadmap/
- group: start
  title: ''
  type: SignUp
  url: https://auth.featurebase.app/register
- group: operate
  title: ''
  type: Support
  url: https://www.featurebase.app/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.featurebase.app/articles/5917992-terms-of-service
- group: start
  title: ''
  type: GettingStarted
  url: https://help.featurebase.app/articles/6403913-getting-started-with-the-featurebase-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FeaturebaseHQ
- group: operate
  title: ''
  type: StatusPage
  url: https://status.featurebase.app
created: '2026-12-18'
description: 'Featurebase is a customer feedback, support and changelog platform: live chat and an inbox with ticketing, an AI support agent (Fibi), a Help Center, feedback boards and public roadmaps, product Updates (changelog), surveys and journeys. It publishes a versioned REST API at do.featurebase.app with webhooks, and a hosted OAuth-protected MCP server at mcp.featurebase.app that lets AI tools search support conversations, review customer feedback and draft replies.'
image: https://www.featurebase.app/favicon.ico
json_schemas:
- name: GetV2AiAgentConversationsIdResponse
  property_count: 13
  slug: featurebase-app-get-v2-ai-agent-conversations-id-response
- name: PatchV2PostsIdResponse
  property_count: 32
  slug: featurebase-app-patch-v2-posts-id-response
- name: PostV2PostsMergeResponse
  property_count: 30
  slug: featurebase-app-post-v2-posts-merge-response
- name: PostV2PostsRequest
  property_count: 21
  slug: featurebase-app-post-v2-posts-request
- name: PostV2ReportsQueryRequest
  property_count: 18
  slug: featurebase-app-post-v2-reports-query-request
- name: PostV2TicketsResponse
  property_count: 22
  slug: featurebase-app-post-v2-tickets-response
jsonld:
- class_count: 55
  name: Featurebase App Context
  property_count: 166
  slug: featurebase-app-context
layout: provider
mcp_servers:
- description: Hosted remote MCP server that connects AI tools (Claude, ChatGPT, Cursor) to a Featurebase workspace to search support conversations, review customer feedback and draft replies, plus manage Help Cente
  name: Featurebase MCP server
  slug: featurebase-mcp-server
modified: '2026-12-18'
name: Featurebase
nav: Providers
network: true
overview: 'Featurebase is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Feedback, Customer Service, Help Desk, and Changelog.


  The Featurebase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Featurebase''s developer surface includes authentication, documentation, API reference, engineering blog, changelog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Featurebase Plans Pricing
  plan_count: 4
  slug: featurebase-app-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Featurebase Rate Limits
  slug: featurebase-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Featurebase API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 5
  slug: featurebase-app-rules
scopes:
- name: Featurebase Scopes
  scope_count: 2
  slug: featurebase-app-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    base: 52.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.91
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 26.5
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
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
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Featurebase Authentication
  slug: featurebase-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Featurebase Domain Security
  slug: featurebase-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Featurebase Vulnerability Disclosure
  slug: featurebase-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Featurebase Trust Center
  slug: featurebase-app-trust-center
  summary_line: SOC 2
slug: featurebase-app
tags:
- Company
- Customer Feedback
- Customer Service
- Help Desk
- Changelog
- Roadmaps
- MCP
- Webhook
- AI Agents
website: https://www.featurebase.app
---
